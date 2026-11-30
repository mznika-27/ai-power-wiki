"""渲染節點：把 decks/<主題>/drafts/slide-*.md 排成 deck.html。只排版，不改任何一個字。

用法：python tools/render_deck.py decks/ai-power-shortage
- {C12} 卡片引用會被拿掉，頁尾出處列改成「原始來源 + 頁碼」（卡片 → Wiki 註腳 → raw 原句）
- 版型：cover／bullets／stat／flow／table／judge
- 左右鍵或點擊換頁
"""
import html
import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from deck_check import load_cards, parse_draft, REF  # noqa: E402

SRC_NAMES = {
    "iea-energy-ai-2025": "IEA, Energy and AI (2025)",
    "iea-key-questions-2026": "IEA, Key Questions on Energy and AI (2026)",
    "epri-powering-intelligence-2026": "EPRI, Powering Intelligence 2026",
    "lbnl-queued-up-2026": "LBNL, Queued Up 2026",
    "nvidia-800vdc-wp": "NVIDIA, 800 VDC white paper",
    "nvidia-dgx-gb200-hw": "NVIDIA, DGX GB200 hardware guide",
    "vertiv-colo-ai-wp": "Vertiv, AI colocation white paper",
    "delta-ocp-orv3-psu-shelf": "台達電 OCP 簡報（ORv3）",
    "delta-ocp-sst": "台達電 OCP 簡報（SST）",
    "delta-3q25-ir": "台達電 3Q25 法說簡報",
    "delta-gtc-2026-pr": "台達電 GTC 2026 新聞稿",
    "liteon-gtc-2026-pr": "光寶科 GTC 2026 新聞稿",
    "technews-800vdc-ir-2026": "科技新報 2026/10/27",
    "tvbs-avc-2026": "TVBS World Taiwan 2026/06/12",
}

CSS = """
:root{--ink:#1b2330;--soft:#667085;--line:#e6e8ec;--accent:#1d5fd1;--warm:#c0601c;--bg:#f3f4f6}
*{box-sizing:border-box}html,body{margin:0;height:100%;background:var(--bg);font-family:'Noto Sans TC',system-ui,sans-serif;color:var(--ink)}
.stage{position:fixed;inset:0;display:flex;align-items:center;justify-content:center}
.deck{width:1280px;height:720px;position:relative;transform-origin:center}
section.slide{position:absolute;inset:0;background:#fff;border-radius:6px;box-shadow:0 10px 40px rgba(20,30,50,.12);
 padding:56px 72px 64px;display:none;flex-direction:column}
section.slide.on{display:flex}
.kicker{font-size:15px;color:var(--accent);font-weight:700;letter-spacing:2px;margin-bottom:6px}
h2.t{font-size:36px;line-height:1.35;margin:0 0 22px;font-weight:900;letter-spacing:.5px}
.body{flex:1;overflow:hidden;font-size:24px;line-height:1.7}
.body ul{margin:0;padding-left:28px}.body li{margin:0 0 14px}.body li::marker{color:var(--accent)}
.body strong{color:var(--accent)}
.body table{border-collapse:collapse;width:100%;font-size:21px;margin-bottom:16px}.body th,.body td{border-bottom:1px solid var(--line);padding:10px 12px;text-align:left}
.body th{color:var(--soft);font-weight:500;font-size:17px}
.stat{font-size:96px;font-weight:900;color:var(--accent);line-height:1.1;margin:6px 0 14px;letter-spacing:-1px}
.flow{display:flex;gap:14px;align-items:stretch;margin:12px 0 20px}.flow div{flex:1;border:2px solid var(--line);border-radius:12px;padding:16px 16px;font-size:20px;line-height:1.5;position:relative}
.flow div b{display:block;color:var(--accent);font-size:17px;margin-bottom:4px}
.flow div:not(:last-child)::after{content:'→';position:absolute;right:-16px;top:40%;color:var(--soft);font-weight:700}
.judge .tag{display:inline-block;background:#fff3e8;color:var(--warm);border:1px solid #f2d2b6;border-radius:999px;padding:2px 14px;font-size:16px;font-weight:700;margin-bottom:10px}
.judge h2.t{color:var(--warm)}
.src{position:absolute;left:72px;right:140px;bottom:22px;font-size:13px;color:var(--soft);border-top:1px solid var(--line);padding-top:8px}
.no{position:absolute;right:72px;bottom:22px;font-size:13px;color:var(--soft)}
.cover{justify-content:center;background:linear-gradient(135deg,#ffffff 0%,#ffffff 60%,#eef3fc 100%)}
.cover h2.t{font-size:54px;margin-bottom:12px}.cover .body{flex:none;font-size:24px;color:var(--soft)}
.cover::after{content:'';position:absolute;right:72px;top:72px;width:160px;height:6px;background:var(--accent)}
.bar{position:fixed;left:0;bottom:0;height:4px;background:var(--accent);transition:width .2s}
.hint{position:fixed;right:16px;bottom:12px;font-size:12px;color:#98a2b3}
.take{margin-top:14px;background:#fff6ee;border-left:5px solid var(--warm);border-radius:6px;padding:10px 16px;font-size:18px;line-height:1.6}.take{padding:8px 16px!important;font-size:15.5px!important;line-height:1.5!important}.take .th{font-weight:800;color:var(--warm);font-size:14px;margin-bottom:2px}.take .tr{display:flex;gap:10px;margin:2px 0}.take .tr b{flex:0 0 44px;color:var(--warm)}
.body{font-size:20px!important}.body li{margin:0 0 7px}h2.t{font-size:34px!important;margin-bottom:14px}.card{padding:12px 18px!important;min-height:0!important}.card .big{font-size:30px!important;margin-bottom:4px}.card .txt{font-size:16.5px!important;line-height:1.5}.grid{gap:12px!important}.intro{font-size:19px!important;margin-bottom:12px!important}.hbar{margin:7px 0!important}.hbar .trk{height:30px!important}.hbar .val{font-size:17px!important;top:3px!important}.hbar .lab{font-size:17px!important;flex-basis:270px!important}.flow{margin:6px 0 12px!important}.flow div{font-size:17px!important;padding:10px 12px!important}.body table{font-size:18px!important}.body th,.body td{padding:7px 10px!important}
.body{font-size:25px}
h2.t{font-size:40px}
.intro{font-size:22px;color:var(--soft);margin:0 0 18px}
.grid{display:grid;gap:22px}.g2{grid-template-columns:1fr 1fr}.g3{grid-template-columns:1fr 1fr 1fr}
.card{background:#f6f8fc;border-radius:14px;padding:22px 26px;min-height:150px;border-top:5px solid var(--accent)}
.card .big{font-size:44px;font-weight:900;color:var(--accent);line-height:1.15;margin-bottom:8px}
.card .txt{font-size:21px;line-height:1.55;color:var(--ink)}
.card.warm{border-top-color:var(--warm)}.card.warm .big{color:var(--warm)}
.bars{margin:6px 0 22px}.hbar{display:flex;align-items:center;gap:16px;margin:14px 0}
.hbar .lab{flex:0 0 300px;font-size:20px;text-align:right;color:var(--ink)}
.hbar .trk{flex:1;background:#eef1f6;border-radius:8px;height:40px;position:relative}
.hbar .fill{height:100%;border-radius:8px;background:linear-gradient(90deg,#5b8def,#1d5fd1)}
.hbar .val{position:absolute;left:12px;top:5px;font-size:21px;font-weight:800;color:#fff;white-space:nowrap}
.hbar .val.out{color:var(--ink)}
.cover{background:linear-gradient(135deg,#0f1f3d 0%,#173a7a 100%)!important}
.cover h2.t{color:#fff;font-size:60px}.cover .body{color:#c9d6f2!important}.cover .no{color:#8fa3c9}
.cover::after{background:#5b8def}

"""

JS = """
const S=[...document.querySelectorAll('section.slide')];let i=0;
function go(n){i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,j)=>s.classList.toggle('on',j===i));
document.querySelector('.bar').style.width=((i+1)/S.length*100)+'%';location.hash=i+1;}
document.addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' '].includes(e.key))go(i+1);if(['ArrowLeft','PageUp'].includes(e.key))go(i-1);});
document.addEventListener('click',e=>{if(e.target.closest('a'))return;go(e.clientX>innerWidth/2?i+1:i-1);});
function fit(){const d=document.querySelector('.deck');const k=Math.min(innerWidth/1320,innerHeight/760);d.style.transform=`scale(${k})`;}
addEventListener('resize',fit);fit();go((parseInt(location.hash.slice(1))||1)-1);
"""


def sources_line(content, cards):
    seen = []
    for cid in REF.findall(content):
        if cid not in cards:
            continue
        _, page, fns, _ = cards[cid]
        text = (ROOT / "wiki" / f"{page}.md").read_text(encoding="utf-8")
        for fn in fns:
            m = re.search(rf'^\[\^{fn}\]:\s*([a-z0-9-]+)\|p(\d+)\|', text, re.M)
            if m:
                label = SRC_NAMES.get(m.group(1), m.group(1)) + (f" p.{m.group(2)}" if m.group(2) != "0" else "")
                if label not in seen:
                    seen.append(label)
    return "資料：" + "；".join(seen) if seen else ""


ITEM = re.compile(r"^-\s*(.+?)｜(.+)$")


def to_value(s):
    m = re.search(r"(\d[\d,\.]*)\s*(MW|kW|TWh|GW|個月|%)?", s)
    if not m:
        return 0
    v = float(m.group(1).replace(",", ""))
    return v * 1000 if m.group(2) == "MW" else v


def render_items(layout, clean):
    items, rest = [], []
    for line in clean.splitlines():
        m = ITEM.match(line.strip())
        (items.append(m.groups()) if m else rest.append(line))
    head = markdown.markdown("\n".join(l for l in rest if l.strip() and not l.startswith("note:")))
    if layout == "bars":
        mx = max(to_value(v) for _, v in items) or 1
        rows = ""
        for lab, val in items:
            w = max(6, to_value(val) / mx * 100)
            cls = "val out" if w < 25 else "val"
            rows += (f'<div class="hbar"><div class="lab">{html.escape(lab)}</div><div class="trk">'
                     f'<div class="fill" style="width:{w:.0f}%"></div><div class="{cls}" style="left:{"calc(%d%% + 12px)" % w if w < 25 else "12px"}">{html.escape(val)}</div></div></div>')
        return f'<div class="bars">{rows}</div>' + head
    n = len(items)
    g = "g2" if n in (2, 4) else "g3"
    cards = "".join(f'<div class="card{" warm" if i % 2 else ""}"><div class="big">{html.escape(a)}</div><div class="txt">{html.escape(b)}</div></div>'
                    for i, (a, b) in enumerate(items))
    pre = [l for l in rest if l.strip()]
    intro = f'<div class="intro">{html.escape(pre[0].lstrip("- "))}</div>' if pre else ""
    tail = markdown.markdown("\n".join(pre[1:])) if len(pre) > 1 else ""
    return intro + f'<div class="grid {g}">{cards}</div>' + (f'<div style="margin-top:16px">{tail}</div>' if tail else "")


def render_body(layout, body):
    body = re.sub(r"^note:.*$", "", body, flags=re.M)
    clean = re.sub(r"[ 	]*\{C\d+\}", "", body).strip()  # 連同前面的空白一起拿掉，避免「Rack ；」
    if layout in ("cards", "bars"):
        return render_items(layout, clean)
    if layout == "stat":
        lines = clean.splitlines()
        big = lines[0].lstrip("# ").strip()
        return f'<div class="stat">{html.escape(big)}</div>' + markdown.markdown("\n".join(lines[1:]))
    if layout == "flow":
        steps = [l for l in clean.splitlines() if re.match(r"^\d+\.", l)]
        rest = [l for l in clean.splitlines() if not re.match(r"^\d+\.", l)]
        boxes = ""
        for s in steps:
            head, _, tail = re.sub(r"^\d+\.\s*", "", s).partition("：")
            boxes += f"<div><b>{html.escape(head)}</b>{html.escape(tail)}</div>"
        return f'<div class="flow">{boxes}</div>' + markdown.markdown("\n".join(rest))
    return markdown.markdown(clean, extensions=["tables"])


def render_body_with_take(layout, body):
    takes = [l[2:].strip() for l in body.splitlines() if l.startswith("→ ")]
    rest = "\n".join(l for l in body.splitlines() if not l.startswith("→ "))
    out = render_body(layout, rest)
    if takes:
        rows = ""
        for tk in takes:
            lab, _, txt = tk.partition("｜")
            rows += f'<div class="tr"><b>{html.escape(lab)}</b><span>{html.escape(txt)}</span></div>'
        out += f'<div class="take"><div class="th">研究判斷</div>{rows}</div>'
    return out


def main():
    deck = ROOT / sys.argv[1]
    cards, _ = load_cards(deck)
    slides = sorted((deck / "drafts").glob("slide-*.md"))
    out = []
    for n, p in enumerate(slides, 1):
        meta, body = parse_draft(p)
        layout = meta.get("layout", "bullets")
        cls = "slide " + ("cover" if layout == "cover" else "judge" if layout == "judge" else "")
        kicker = f'<div class="kicker">{html.escape(meta.get("kicker", ""))}</div>' if meta.get("kicker") else ""
        tag = '<div><span class="tag">研究判斷</span></div>' if layout == "judge" else ""
        src = "" if layout == "cover" else sources_line(body, cards)
        src_html = f'<div class="src">{html.escape(src) if src else "研究判斷：綜合本簡報各頁事實的推論，未放數字"}</div>' if layout != "cover" else ""
        out.append(f'<section class="{cls.strip()}">{tag}{kicker}<h2 class="t">{html.escape(meta.get("title", ""))}</h2>'
                   f'<div class="body">{render_body_with_take(layout, body)}</div>{src_html}<div class="no">{n} / {len(slides)}</div></section>')
    title = parse_draft(slides[0])[0].get("title", "deck") if slides else "deck"
    page = f"""<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="stage"><div class="deck">{''.join(out)}</div></div><div class="bar"></div>
<div class="hint">← → 換頁</div><script>{JS}</script></body></html>"""
    (deck / "deck.html").write_text(page, encoding="utf-8")
    print(f"rendered {len(slides)} slides -> {deck / 'deck.html'}")


if __name__ == "__main__":
    main()
