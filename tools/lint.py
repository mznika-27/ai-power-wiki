"""Wiki lint：AGENTS.md 第 7 節的七項檢查。全過才可以 commit。

用法：python tools/lint.py
結果印在終端機，也寫進 wiki/lint-report.md（公開，當作檢查紀錄）。
raw/ 不在 git 裡；在沒有 raw 的環境（例如別人 clone）第 2 項會標「略過」，不算失敗。
"""
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
RAW = ROOT / "raw"

CITE_ANY = re.compile(r"\[\[src:")
CITE = re.compile(r'\[\[src:([a-z0-9-]+)\|p(\d+)\|"(.+?)"\]\]')
LINK = re.compile(r"\[\[((?:sources|topics|metrics|companies|disputes)/[a-z0-9-]+)\]\]")
NUM = re.compile(r"(?<![A-Za-z])\d[\d,\.]*")
# 中文數字＋單位（研究判斷用）：「五年」「兩倍」「三成」這類也算數字
NUM_ZH = re.compile(r"[一二三四五六七八九十兩半百千萬億]+(?:到[一二三四五六七八九十兩半百千萬億]+)?(?:年|倍|成|座|台|顆|個月|小時|萬|億|瓦)")
BANNED = ["凱基", "富邦", "元大", "國票", "野村", "Nomura", "JPM", "J.P. Morgan", "摩根", "Goldman", "高盛",
          "大摩", "小摩", "Morgan Stanley", "GFHK", "廣發", "高臨", "專家表示", "專家會議", "據了解",
          "業界人士", "消息人士", "目標價", "買進", "賣出", "加碼", "減碼"]
FACT_SECTIONS = ("重點", "這份在講什麼", "機制", "最新值", "時間序", "角色", "各家說法", "相關數字")
SKIP_LINE = re.compile(r"^\s*(#|---|\|\s*-+|\|\s*年份|type:|title:|updated:|key_value:|metric:|url:|published:|ingested:)")


def norm(s):
    s = s.replace("­", "").replace("ﬁ", "fi").replace("ﬂ", "fl")
    s = re.sub(r"[‘’]", "'", s)
    s = re.sub(r"[“”]", '"', s)
    s = re.sub(r"-\s*\n\s*", "", s)
    return re.sub(r"\s+", "", s).lower()


def raw_pages(src_id, cache={}):
    if src_id in cache:
        return cache[src_id]
    path = RAW / f"{src_id}.txt"
    pages = None
    if path.exists():
        pages = {}
        parts = re.split(r"=== page (\d+) ===\n", path.read_text(encoding="utf-8"))
        for i in range(1, len(parts), 2):
            pages[int(parts[i])] = norm(parts[i + 1])
    cache[src_id] = pages
    return pages


def front(text):
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"')
    return meta


def sections(text):
    cur = ""
    for line in text.splitlines():
        if line.startswith("## "):
            cur = line[3:].strip()
        yield cur, line


def main():
    pages = {p.relative_to(WIKI).with_suffix("").as_posix(): p.read_text(encoding="utf-8")
             for p in WIKI.rglob("*.md") if p.parent != WIKI}
    errors = {i: [] for i in range(1, 8)}
    notes = []
    cites_checked = cites_ok = 0
    metrics = {k: front(v) for k, v in pages.items() if k.startswith("metrics/")}

    for name, text in pages.items():
        meta = front(text)
        if meta.get("type") not in {"source", "topic", "metric", "company", "dispute"}:
            errors[1].append(f"{name}: front matter 缺 type 或 type 不對")
        for sec, line in sections(text):
            body = line.strip()
            if not body or SKIP_LINE.match(body):
                continue
            # 1. 引用格式
            if CITE_ANY.search(body) and len(CITE.findall(body)) != body.count("[[src:"):
                errors[1].append(f"{name}: 引用格式不對：{body[:80]}")
            is_fact_line = (sec in FACT_SECTIONS and (body.startswith("- ") or body.startswith("|")))
            has_num = bool(NUM.search(LINK.sub("", CITE.sub("", body))))
            if sec != "研究判斷" and (is_fact_line or has_num) and not CITE.search(body) \
                    and not (sec in ("時間序",) and body.startswith("|") and "[[src:" in body):
                if not (body.startswith("- [[") and not has_num):  # 純連結清單不用引用
                    errors[1].append(f"{name}: 事實沒有引用：{body[:80]}")
            # 2. 原句比對
            for src_id, pg, quote in CITE.findall(body):
                rp = raw_pages(src_id)
                if rp is None:
                    continue
                cites_checked += 1
                q = norm(quote)
                if len(q) < 6:
                    errors[2].append(f"{name}: 原句太短（{src_id} p{pg}）")
                elif q in rp.get(int(pg), ""):
                    cites_ok += 1
                else:
                    hit = [n for n, t in rp.items() if q in t]
                    where = f"，原句其實在 p{hit[0]}" if hit else "，raw 裡找不到這句"
                    errors[2].append(f"{name}: {src_id} p{pg} 原句對不上{where}：「{quote[:60]}」")
            # 5. 研究判斷不准有數字
            if sec == "研究判斷" and (NUM.search(LINK.sub("", body)) or NUM_ZH.search(body)):
                errors[5].append(f"{name}: 研究判斷裡有數字：{body[:80]}")
            # 6. 私有資料痕跡
            for w in BANNED:
                if re.search(rf"(?<![A-Za-z]){re.escape(w)}(?![A-Za-z])", body):
                    errors[6].append(f"{name}: 出現禁用字「{w}」：{body[:60]}")
            # 4. 連結存在
            for target in LINK.findall(body):
                if target not in pages:
                    errors[4].append(f"{name}: 連結 [[{target}]] 不存在")
            # 3 / 7. 指標數字一致
            for target in LINK.findall(body):
                if target in metrics and NUM.search(CITE.sub("", body)):
                    kv = metrics[target].get("key_value", "")
                    nums = NUM.findall(CITE.sub("", LINK.sub("", body)))
                    if kv and kv.split()[0] not in nums:
                        if name.startswith("sources/"):
                            table = pages[target]
                            if not any(n in table for n in nums):
                                errors[7].append(f"{name}: 對 [[{target}]] 給了 {nums}，數字頁的時間序沒收，要我決定")
                        elif name != target:
                            errors[3].append(f"{name}: 引用 [[{target}]] 的數字 {nums} 跟最新值 {kv} 不一致")

    # 4. index / log
    index = (WIKI / "index.md").read_text(encoding="utf-8")
    log = (WIKI / "log.md").read_text(encoding="utf-8")
    for name in pages:
        if f"[[{name}]]" not in index:
            errors[4].append(f"index.md 沒有列 [[{name}]]")
    for name in pages:
        if name.startswith("sources/") and name.split("/")[1] not in log:
            errors[4].append(f"log.md 沒有 {name} 的 ingest 紀錄")
    if not (RAW.exists() and any(RAW.glob("*.txt"))):
        notes.append("沒有 raw/（公開 repo 不含原文），第 2 項略過")

    titles = {1: "每個事實都有引用、格式正確", 2: "原句真的出現在 raw 原文該頁", 3: "數字頁最新值與其他頁一致",
              4: "連結存在、index 和 log 有更新", 5: "研究判斷區塊沒有數字", 6: "沒有私有資料痕跡與禁用字",
              7: "同指標不同數字：交給我決定"}
    total = sum(len(v) for v in errors.values())
    lines = [f"# lint 報告 {date.today().isoformat()}", "",
             f"頁數 {len(pages)}；原句比對 {cites_ok}/{cites_checked} 通過；問題 {total} 個", ""]
    for i in range(1, 8):
        status = "通過" if not errors[i] else f"{len(errors[i])} 個問題"
        lines.append(f"## {i}. {titles[i]}：{status}")
        lines += [f"- {e}" for e in errors[i]]
        lines.append("")
    lines += [f"> {n}" for n in notes]
    report = "\n".join(lines) + "\n"
    (WIKI / "lint-report.md").write_text(report, encoding="utf-8")
    print(report)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
