"""Wiki lint：AGENTS.md 第 7 節的檢查。全過才可以 commit。

用法：python tools/lint.py
結果印在終端機，也寫進 wiki/lint-report.md（公開，當作檢查紀錄）。

引用格式（2026-11-27 改成註腳）：
  正文：句子後面接 [^1]
  頁尾 ## 出處：[^1]: 來源id|p頁碼|"原句"
raw/ 不在 git 裡；沒有 raw 的環境第 2 項會標「略過」，不算失敗。
"""
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
RAW = ROOT / "raw"

MARK = re.compile(r"\[\^(\d+)\](?!:)")
DEF = re.compile(r'^\[\^(\d+)\]:\s*([a-z0-9-]+)\|p(\d+)\|"(.+)"\s*$')
LINK = re.compile(r"\[\[((?:sources|topics|metrics|companies|disputes)/[a-z0-9-]+)\]\]")
NUM = re.compile(r"(?<![A-Za-z\^\[])\d[\d,\.]*")
NUM_ZH = re.compile(r"[一二三四五六七八九十兩半百千萬億]+(?:到[一二三四五六七八九十兩半百千萬億]+)?(?:年|倍|成|座|台|顆|個月|小時|萬|億|瓦)")
WORDS = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7",
         "eight": "8", "nine": "9", "ten": "10", "half": "50%"}
BANNED = ["凱基", "富邦", "元大", "國票", "野村", "Nomura", "JPM", "J.P. Morgan", "摩根", "Goldman", "高盛",
          "大摩", "小摩", "Morgan Stanley", "GFHK", "廣發", "巴克萊", "Barclays", "瑞銀", "UBS", "花旗", "Citi", "美銀", "BofA", "高臨", "專家表示", "專家會議", "據了解",
          "業界人士", "消息人士", "目標價", "買進", "賣出", "加碼", "減碼"]
# AI 腔句型（我的寫作習慣不接受）：先否定再改口、分裂句、格言式收尾、粗體標語
AI_PATTERNS = [r"不是[^，。；]{0,20}[，,]\s*而是", r"並非", r"而非", r"不只是", r"換句話說", r"的本質是", r"值得注意的是",
               r"關鍵在於", r"說到底", r"\*\*"]
FACT_SECTIONS = ("重點", "這份在講什麼", "機制", "最新值", "時間序", "角色", "各家說法", "相關數字", "可信度與口徑")
NO_CHECK_SECTIONS = ("研究判斷", "出處", "被哪些頁引用")


def norm(s):
    s = s.replace("­", "").replace("ﬁ", "fi").replace("ﬂ", "fl")
    s = re.sub(r"[‘’]", "'", s)
    s = re.sub(r"[“”]", '"', s)
    s = re.sub(r"\s+", "", s)
    return re.sub(r"[-‐‑–—]", "", s).lower()  # PDF 斷行會把連字號拆開，比對時一律忽略


def nums_in(text):
    """抽出數字並正規化：1,200 / 1 200 → 1200；去掉年份以外的格式差異。"""
    t = re.sub(r"(?<=\d)[ ,](?=\d{3}\b)", "", text)
    t = re.sub(r"(?<=\d) (?=\d)", "", t)
    out = set()
    for n in NUM.findall(t):
        n = n.rstrip(".,")
        if n:
            out.add(n.rstrip("0").rstrip(".") if "." in n else n)
    return out


def quote_nums(quote):
    q = quote
    for w, d in WORDS.items():
        q = re.sub(rf"\b{w}\b", d, q, flags=re.I)
    return nums_in(q)


_cache = {}


def raw_pages(src_id):
    if src_id not in _cache:
        path = RAW / f"{src_id}.txt"
        pages = None
        if path.exists():
            parts = re.split(r"=== page (\d+) ===\n", path.read_text(encoding="utf-8"))
            pages = {int(parts[i]): norm(parts[i + 1]) for i in range(1, len(parts), 2)}
        _cache[src_id] = pages
    return _cache[src_id]


def front(text):
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"')
    return meta


def body_lines(text):
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    sec = ""
    for line in text.splitlines():
        if line.startswith("## "):
            sec = line[3:].strip()
            continue
        yield sec, line.strip()


def main():
    pages = {p.relative_to(WIKI).with_suffix("").as_posix(): p.read_text(encoding="utf-8")
             for p in WIKI.rglob("*.md") if p.parent != WIKI}
    errors = {i: [] for i in range(1, 8)}
    notes = []
    checked = ok = 0
    metrics = {k: front(v) for k, v in pages.items() if k.startswith("metrics/")}

    for name, text in pages.items():
        if front(text).get("type") not in {"source", "topic", "metric", "company", "dispute"}:
            errors[1].append(f"{name}: front matter 缺 type 或 type 不對")
        defs, used = {}, set()
        for sec, body in body_lines(text):
            m = DEF.match(body)
            if m:
                defs[m.group(1)] = (m.group(2), int(m.group(3)), m.group(4))
            elif body.startswith("[^") and "]:" in body:
                errors[1].append(f"{name}: 出處格式不對：{body[:80]}")
        for sec, body in body_lines(text):
            if not body or body.startswith("#") or sec in ("出處",) or body.startswith("|---") or body.startswith("| 年份"):
                continue
            marks = MARK.findall(body)
            used.update(marks)
            plain = LINK.sub("", MARK.sub("", body))
            has_num = bool(NUM.search(plain))
            # 1. 事實要有註腳
            if sec not in NO_CHECK_SECTIONS:
                is_fact = sec in FACT_SECTIONS and (body.startswith("- ") or body.startswith("|"))
                pure_link = bool(LINK.search(body)) and not has_num  # 只是指路到別頁、不含數字
                if (is_fact or has_num) and not marks and not pure_link:
                    errors[1].append(f"{name}: 事實沒有出處註腳：{body[:70]}")
                for mk in marks:
                    if mk not in defs:
                        errors[1].append(f"{name}: 註腳 [^{mk}] 沒有在出處定義")
                # 2b. 句子裡的數字要在它引用的原句裡找得到
                if marks and has_num:
                    qn = set()
                    for mk in marks:
                        if mk in defs:
                            qn |= quote_nums(defs[mk][2])
                    missing = sorted(n for n in nums_in(plain) if n not in qn)
                    if missing:
                        errors[2].append(f"{name}: 數字 {missing} 在引用的原句裡找不到：{body[:60]}")
            # 5. 研究判斷不准有數字
            if sec == "研究判斷" and (has_num or NUM_ZH.search(body)):
                errors[5].append(f"{name}: 研究判斷裡有數字：{body[:70]}")
            # 6. 私有資料痕跡
            for w in BANNED:
                if re.search(rf"(?<![A-Za-z]){re.escape(w)}(?![A-Za-z])", body):
                    errors[6].append(f"{name}: 出現禁用字「{w}」：{body[:60]}")
            for pat in AI_PATTERNS:
                if sec != "出處" and re.search(pat, body):
                    errors[6].append(f"{name}: AI 腔句型「{pat}」：{body[:60]}")
            # 4. 連結存在
            for target in LINK.findall(body):
                if target not in pages:
                    errors[4].append(f"{name}: 連結 [[{target}]] 不存在")
            # 3 / 7. 指標數字一致
            for target in LINK.findall(body):
                if target in metrics and has_num and name != target:
                    kv = metrics[target].get("key_value", "")
                    ns = nums_in(plain)
                    if kv and nums_in(kv) and not (nums_in(kv) & ns):
                        if name.startswith("sources/"):
                            if not (ns & nums_in(pages[target])):
                                errors[7].append(f"{name}: 對 [[{target}]] 給了 {sorted(ns)}，數字頁時間序沒收，要我決定")
                        else:
                            errors[3].append(f"{name}: 提到 [[{target}]] 的數字 {sorted(ns)} 跟最新值 {kv} 不一致")
        # 2. 原句比對
        for mk, (src_id, pg, quote) in defs.items():
            if mk not in used:
                errors[1].append(f"{name}: 註腳 [^{mk}] 定義了但沒用到")
            rp = raw_pages(src_id)
            if rp is None:
                if not (RAW / f"{src_id}.txt").exists() and RAW.exists() and any(RAW.glob("*.txt")):
                    errors[2].append(f"{name}: 找不到來源 raw/{src_id}.txt")
                continue
            checked += 1
            q = norm(quote)
            if len(q) < 6:
                errors[2].append(f"{name}: [^{mk}] 原句太短")
            elif q in rp.get(pg, ""):
                ok += 1
            else:
                hit = [n for n, t in rp.items() if q in t]
                where = f"，原句其實在 p{hit[0]}" if hit else "，raw 裡找不到這句"
                errors[2].append(f"{name}: [^{mk}] {src_id} p{pg} 原句對不上{where}：「{quote[:50]}」")

    index = (WIKI / "index.md").read_text(encoding="utf-8")
    log = (WIKI / "log.md").read_text(encoding="utf-8")
    for name in pages:
        if f"[[{name}]]" not in index:
            errors[4].append(f"index.md 沒有列 [[{name}]]")
        if name.startswith("sources/") and name.split("/")[1] not in log:
            errors[4].append(f"log.md 沒有 {name} 的 ingest 紀錄")
    if not (RAW.exists() and any(RAW.glob("*.txt"))):
        notes.append("沒有 raw/（公開 repo 不含原文），第 2 項的原句比對略過")

    titles = {1: "每個事實都有出處註腳、格式正確", 2: "原句真的出現在 raw 原文該頁，句中數字在原句裡找得到",
              3: "數字頁最新值與其他頁一致", 4: "連結存在、index 和 log 有更新", 5: "研究判斷區塊沒有數字",
              6: "沒有私有資料痕跡、禁用字與 AI 腔句型", 7: "同指標不同數字：交給我決定"}
    total = sum(len(v) for v in errors.values())
    out = [f"# lint 報告 {date.today().isoformat()}", "",
           f"頁數 {len(pages)}；原句比對 {ok}/{checked} 通過；問題 {total} 個", ""]
    for i in range(1, 8):
        out.append(f"## {i}. {titles[i]}：{'通過' if not errors[i] else f'{len(errors[i])} 個問題'}")
        out += [f"- {e}" for e in errors[i]] + [""]
    out += [f"> {n}" for n in notes]
    report = "\n".join(out) + "\n"
    (WIKI / "lint-report.md").write_text(report, encoding="utf-8")
    print(report)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
