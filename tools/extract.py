"""把 raw/ 的原始檔抽成逐頁文字，給 ingest 和 lint 比對原句用。

用法：python tools/extract.py raw/來源id.pdf   （或 .html）
輸出：raw/來源id.txt，每頁開頭一行 "=== page N ==="；HTML 沒有頁碼，整份算 page 0。
"""
import html as htmlmod
import re
import sys
from pathlib import Path


def pdf_pages(path):
    import pypdf
    reader = pypdf.PdfReader(str(path))
    for i, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
        except Exception as exc:  # 個別頁面壞掉不要中斷整份
            text = f"[抽取失敗：{type(exc).__name__}]"
        yield i, text


def html_text(path):
    raw = Path(path).read_text(encoding="utf-8", errors="ignore")
    raw = re.sub(r"(?is)<(script|style|nav|header|footer)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</h\d>|</tr>", "\n", raw)
    text = htmlmod.unescape(re.sub(r"<[^>]+>", " ", raw))
    return "\n".join(line.strip() for line in text.splitlines() if line.strip())


def main():
    for arg in sys.argv[1:]:
        src = Path(arg)
        out = src.with_suffix(".txt")
        if src.suffix.lower() == ".pdf":
            parts = [f"=== page {n} ===\n{t}" for n, t in pdf_pages(src)]
        else:
            parts = [f"=== page 0 ===\n{html_text(src)}"]
        out.write_text("\n".join(parts), encoding="utf-8")
        print(f"{src.name} -> {out.name}（{len(parts)} 頁）")


if __name__ == "__main__":
    main()
