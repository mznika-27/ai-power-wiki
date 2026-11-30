"""把 wiki/ 轉成靜態網站 site/wiki/（GitHub Pages 用）。

用法：python tools/build.py
- [^n] 註腳變成上標，滑鼠移上去顯示原句，點了跳到頁尾出處
- [[topics/xxx]] 變成頁面連結，顯示該頁標題
- 每頁左側是依頁型分組的目錄
"""
import html
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
OUT = ROOT / "site" / "wiki"
GROUPS = [("topics", "主題"), ("metrics", "數字"), ("companies", "公司"), ("disputes", "爭議"), ("sources", "來源")]
DEF = re.compile(r'^\[\^(\d+)\]:\s*([a-z0-9-]+)\|p(\d+)\|"(.+)"\s*$', re.M)
LINK = re.compile(r"\[\[((?:sources|topics|metrics|companies|disputes)/[a-z0-9-]+)\]\]")

CSS = """
:root{--ink:#1c2430;--soft:#5b6575;--line:#e5e8ee;--bg:#fbfbfa;--accent:#1f5fbf;--warm:#b4541a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
font-family:'Noto Sans TC',system-ui,sans-serif;line-height:1.85;font-size:16px}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.top{border-bottom:1px solid var(--line);background:#fff;padding:14px 24px;display:flex;gap:18px;align-items:baseline}
.top b{font-size:18px;letter-spacing:.5px}.top span{color:var(--soft);font-size:13px}.top a.r{margin-left:auto;font-size:14px}
.wrap{display:grid;grid-template-columns:240px 1fr;max-width:1120px;margin:0 auto;gap:36px;padding:28px 24px 80px}
nav{font-size:14px;position:sticky;top:20px;align-self:start}nav h4{margin:18px 0 4px;color:var(--soft);font-size:12px;letter-spacing:1px}
nav a{display:block;color:var(--ink);padding:3px 0}nav a.on{color:var(--accent);font-weight:700}
main{min-width:0;background:#fff;border:1px solid var(--line);border-radius:14px;padding:30px 40px}
main h1{font-size:30px;margin:0 0 6px;font-weight:900}.type{display:inline-block;font-size:12px;color:#fff;background:var(--accent);
border-radius:999px;padding:0 10px;margin-bottom:6px}main h2{font-size:19px;margin:28px 0 8px;padding-top:10px;border-top:1px solid var(--line)}
blockquote{margin:14px 0 18px;padding:12px 18px;background:#f3f6fb;border-left:4px solid var(--accent);border-radius:8px;font-weight:500}
blockquote p{margin:0}li{margin:6px 0}table{border-collapse:collapse;width:100%;font-size:15px}
th,td{border-bottom:1px solid var(--line);padding:7px 8px;text-align:left}th{color:var(--soft);font-weight:500;font-size:13px}
sup.fn a{font-size:11px;padding:0 3px;border-radius:4px;background:#eef3fb;margin-left:1px}
.judge{background:#fff8f1;border:1px solid #f3dcc6;border-radius:10px;padding:4px 18px}.judge h2{border:0;color:var(--warm);margin-top:8px}
ol.fns{font-size:13px;color:var(--soft)}ol.fns q{color:var(--ink)}.meta{color:var(--soft);font-size:13px}
@media(max-width:760px){.wrap{grid-template-columns:1fr}nav{position:static}main{padding:22px 18px}}
"""


def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        text = text[m.end():]
    return meta, text


def render(name, text, titles, depth):
    meta, body = front(text)
    fns = {m.group(1): (m.group(2), m.group(3), m.group(4)) for m in DEF.finditer(body)}
    body = DEF.sub("", body)
    body = re.sub(r"^## 出處\s*$", "", body, flags=re.M)
    up = "../" * depth

    def fn(m):
        n = m.group(1)
        src, pg, q = fns.get(n, ("?", "?", ""))
        tip = html.escape(f"{src} p.{pg}：{q}", quote=True)
        return f'<sup class="fn"><a href="#fn{n}" title="{tip}">{n}</a></sup>'

    body = re.sub(r"\[\^(\d+)\]", fn, body)
    body = LINK.sub(lambda m: f'<a href="{up}{m.group(1)}.html">{titles.get(m.group(1), m.group(1))}</a>', body)
    out = markdown.markdown(body, extensions=["tables"])
    out = re.sub(r"(<h2>研究判斷</h2>.*?)(?=<h2>|$)", r'<div class="judge">\1</div>', out, flags=re.S)
    if fns:
        items = "".join(f'<li id="fn{n}"><b>{s}</b> p.{p}：<q>{html.escape(q)}</q></li>'
                        for n, (s, p, q) in sorted(fns.items(), key=lambda x: int(x[0])))
        out += f'<h2>出處</h2><ol class="fns">{items}</ol>'
    return meta, out


def page(title, nav, main, depth):
    up = "../" * depth
    return f"""<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}｜AI 資料中心電力 Wiki</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="top"><b>AI 資料中心電力 Wiki</b><span>研究資料庫・每個事實附原句出處</span>
<a class="r" href="{up}../index.html">← 回首頁</a></div>
<div class="wrap"><nav>{nav}</nav><main>{main}</main></div></body></html>"""


def main():
    pages = {p.relative_to(WIKI).with_suffix("").as_posix(): p.read_text(encoding="utf-8")
             for p in sorted(WIKI.rglob("*.md")) if p.parent != WIKI}
    titles = {k: front(v)[0].get("title", k) for k, v in pages.items()}
    type_label = dict(GROUPS)
    for name, text in pages.items():
        depth = name.count("/")
        up = "../" * depth
        nav = f'<a href="{up}index.html">目錄</a><a href="{up}lint-report.html">lint 報告</a><a href="{up}log.html">ingest 紀錄</a>'
        for key, label in GROUPS:
            items = [k for k in pages if k.startswith(key + "/")]
            if items:
                nav += f"<h4>{label}</h4>" + "".join(
                    f'<a href="{up}{k}.html"{" class=on" if k == name else ""}>{titles[k]}</a>' for k in items)
        meta, body = render(name, text, titles, depth)
        head = f'<span class="type">{type_label.get(name.split("/")[0], "")}</span>'
        info = f'<p class="meta">更新：{meta.get("updated", "")}'
        if meta.get("url"):
            info += f'・原始資料：<a href="{meta["url"]}">{meta["url"]}</a>'
        info += "</p>"
        body = body.replace("</h1>", f"</h1>{info}", 1)
        dest = OUT / f"{name}.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page(titles[name], nav, head + body, depth), encoding="utf-8")
    for special, title in [("index", "目錄"), ("lint-report", "lint 報告"), ("log", "ingest 紀錄")]:
        src = WIKI / f"{special}.md"
        if src.exists():
            text = LINK.sub(lambda m: f'<a href="{m.group(1)}.html">{titles.get(m.group(1), m.group(1))}</a>',
                            src.read_text(encoding="utf-8"))
            nav = '<a href="index.html">目錄</a><a href="lint-report.html">lint 報告</a><a href="log.html">ingest 紀錄</a>'
            (OUT / f"{special}.html").write_text(page(title, nav, markdown.markdown(text, extensions=["tables"]), 0),
                                                 encoding="utf-8")
    print(f"built {len(pages)} pages -> {OUT}")


if __name__ == "__main__":
    main()
