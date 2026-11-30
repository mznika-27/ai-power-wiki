"""簡報 graph 的檢查關卡。用法：
  python tools/deck_check.py coverage decks/ai-power-shortage
  python tools/deck_check.py cards    decks/ai-power-shortage
  python tools/deck_check.py drafts   decks/ai-power-shortage
  python tools/deck_check.py render   decks/ai-power-shortage   （需要 playwright + Edge）
  python tools/deck_check.py all      decks/ai-power-shortage
每一關的結果也會 append 到 <deck>/checks.log，最後整理進 report.md。
"""
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from lint import DEF, nums_in, quote_nums, NUM_ZH  # noqa: E402

CARD = re.compile(r"^(C\d+)｜(.+?)｜((?:topics|metrics|companies|disputes|sources)/[a-z0-9-]+)｜((?:\^\d+)+)\s*$")
REF = re.compile(r"\{(C\d+)\}")
MAX_CHARS = {"cards": 480, "bars": 420, "bullets": 380, "stat": 260, "flow": 420, "table": 420, "judge": 340, "cover": 120}


def wiki_footnotes(page):
    path = ROOT / "wiki" / f"{page}.md"
    if not path.exists():
        return None
    # DEF 是單行 pattern（^…$），要逐行比對；整份丟進 finditer 會一個都抓不到（2026-11-30 第一次跑 cards 關卡時發現）
    return {m.group(1): m.group(4) for m in map(DEF.match, path.read_text(encoding="utf-8").splitlines()) if m}


def load_cards(deck):
    cards, errors = {}, []
    for f in sorted((deck / "cards").glob("*.md")):
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.startswith("C") and "｜" in line:
                m = CARD.match(line.strip())
                if not m:
                    errors.append(f"{f.name}: 卡片格式不對：{line[:60]}")
                    continue
                cid, text, page, fn = m.groups()
                fn = re.findall(r"\d+", fn)  # 一張卡可指向多個註腳：^2^11
                if cid in cards:
                    errors.append(f"{f.name}: 卡片編號 {cid} 重複")
                cards[cid] = (text, page, fn, f.name)
    return cards, errors


def check_coverage(deck):
    errors = []
    text = (deck / "sources.md").read_text(encoding="utf-8")
    for sec in re.split(r"^## ", text, flags=re.M)[1:]:
        title = sec.splitlines()[0].strip()
        pages = re.findall(r"\[\[((?:topics|metrics|companies|disputes|sources)/[a-z0-9-]+)\]\]", sec)
        missing = [p for p in pages if not (ROOT / "wiki" / f"{p}.md").exists()]
        if missing:
            errors.append(f"「{title}」引用的頁不存在：{missing}")
        if len(set(pages) - set(missing)) < 2:
            errors.append(f"「{title}」相關 Wiki 頁少於 2 頁，覆蓋率不足，先回去補 ingest")
    return errors


def check_cards(deck):
    cards, errors = load_cards(deck)
    for cid, (text, page, fn, fname) in cards.items():
        fns = wiki_footnotes(page)
        if fns is None:
            errors.append(f"{cid}: Wiki 頁 {page} 不存在")
        elif any(f not in fns for f in fn):
            errors.append(f"{cid}: {page} 沒有註腳 {['^' + f for f in fn if f not in fns]}")
        else:
            pool = set().union(*(quote_nums(fns[f]) for f in fn))
            missing = sorted(nums_in(text) - pool)
            if missing:
                errors.append(f"{cid}: 數字 {missing} 不在 {page} {'^' + '^'.join(fn)} 的原句裡：{text[:50]}")
    return errors, len(cards)


def parse_draft(path):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", raw, re.S)
    meta = dict(l.split(":", 1) for l in m.group(1).splitlines() if ":" in l) if m else {}
    meta = {k.strip(): v.strip() for k, v in meta.items()}
    body = raw[m.end():] if m else raw
    return meta, body


def check_drafts(deck):
    cards, _ = load_cards(deck)
    errors, slides = [], sorted((deck / "drafts").glob("slide-*.md"))
    if not 13 <= len(slides) <= 15:
        errors.append(f"頁數 {len(slides)}，規定 13–15 頁")
    for p in slides:
        meta, body = parse_draft(p)
        layout = meta.get("layout", "bullets")
        content = re.sub(r"^note:.*$", "", body, flags=re.M)
        visible = REF.sub("", content)
        if layout == "judge":
            if re.search(r"\d", visible) or NUM_ZH.search(visible):
                errors.append(f"{p.name}: 研究判斷頁不准有數字")
            continue
        if layout != "cover" and not REF.search(content):
            errors.append(f"{p.name}: 沒有引用任何卡片")
        for cid in REF.findall(content):
            if cid not in cards:
                errors.append(f"{p.name}: 引用的卡片 {cid} 不存在")
        n_chars = len(re.sub(r"\s|[#\-\|*>]", "", visible))
        limit = MAX_CHARS.get(layout, 230)
        if n_chars > limit:
            errors.append(f"{p.name}: 字數 {n_chars} 超過 {layout} 版型上限 {limit}，要縮短")
        for line in content.splitlines():
            if line.startswith("→ "):
                if re.search(r"\d", line) or NUM_ZH.search(line):
                    errors.append(f"{p.name}: 研究判斷框不准有數字：{line[:40]}")
                continue
            refs = REF.findall(line)
            # flow 版型的步驟編號「1. 」是排版用，不算事實數字
            nums = nums_in(re.sub(r"^\s*\d+\.\s", "", REF.sub("", line)))
            if nums and layout != "cover":
                pool = set()
                for cid in refs:
                    if cid in cards:
                        pool |= nums_in(cards[cid][0])
                miss = sorted(nums - pool)
                if miss:
                    errors.append(f"{p.name}: 數字 {miss} 不在這一行引用的卡片裡：{line.strip()[:50]}")
    return errors, len(slides)


def check_render(deck):
    from playwright.sync_api import sync_playwright
    errors = []
    html = deck / "deck.html"
    shots = deck / "shots"
    shots.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(channel="msedge", headless=True)
        pg = b.new_page(viewport={"width": 1280, "height": 720})
        pg.goto(html.resolve().as_uri())
        pg.wait_for_timeout(1500)
        n = pg.evaluate("document.querySelectorAll('section.slide').length")
        if not 13 <= n <= 15:
            errors.append(f"渲染後 {n} 頁，規定 13–15 頁")
        for i in range(n):
            info = pg.evaluate(f"""(() => {{
                const s = document.querySelectorAll('section.slide')[{i}];
                document.querySelectorAll('section.slide').forEach((x, j) => x.classList.toggle('on', j === {i}));
                const body = s.querySelector('.body');
                const src = s.querySelector('.src');
                return {{over: body ? body.scrollHeight - body.clientHeight : 0,
                         wide: s.scrollWidth - s.clientWidth,
                         src: src ? src.innerText.trim().length : 0,
                         cover: s.classList.contains('cover')}};
            }})()""")
            pg.wait_for_timeout(150)
            pg.screenshot(path=str(shots / f"slide-{i + 1:02d}.png"))
            if info["over"] > 2 or info["wide"] > 2:
                errors.append(f"第 {i + 1} 頁內容溢出（高 {info['over']}px、寬 {info['wide']}px），退回逐頁稿縮短")
            if not info["cover"] and info["src"] == 0:
                errors.append(f"第 {i + 1} 頁沒有出處列")
        b.close()
    return errors, n


def log(deck, stage, errors, extra=""):
    line = f"[{datetime.now():%Y-%m-%d %H:%M}] {stage}: {'通過' if not errors else f'{len(errors)} 個問題'} {extra}\n"
    line += "".join(f"    - {e}\n" for e in errors)
    with open(deck / "checks.log", "a", encoding="utf-8") as f:
        f.write(line)
    print(line, end="")


def main():
    stage, deck = sys.argv[1], ROOT / sys.argv[2]
    stages = ["coverage", "cards", "drafts", "render"] if stage == "all" else [stage]
    bad = 0
    for s in stages:
        if s == "coverage":
            e = check_coverage(deck); log(deck, s, e)
        elif s == "cards":
            e, n = check_cards(deck); log(deck, s, e, f"（{n} 張卡）")
        elif s == "drafts":
            e, n = check_drafts(deck); log(deck, s, e, f"（{n} 頁）")
        else:
            e, n = check_render(deck); log(deck, s, e, f"（{n} 頁）")
        bad += len(e)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
