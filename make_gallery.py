#!/usr/bin/env python3
"""카드뉴스 갤러리 보드 생성기.

폴더(덱) 안의 카드 이미지를 한 장의 HTML 갤러리로 띄운다.
- 폴더 구조: <root>/<deck1>/*.png, <root>/<deck2>/*.png  또는  <root>/*.png
- 카드마다 순번 배지 + 파일명 → "3번 카드 고쳐줘" 로 지목 가능
- 브라우저에서 열면 전체를 한눈에 보고, 클릭하면 원본 크기로 열린다.

사용법:
    python3 make_gallery.py <카드폴더> [--out 경로/index.html] [--title 제목] [--open]
"""
import argparse
import html
import os
import re
import webbrowser
from pathlib import Path

EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif"}


def natural_key(p: Path):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]


def collect(root: Path):
    """[(덱이름, [이미지경로...]), ...] — 하위 폴더가 있으면 폴더별 덱, 없으면 root 하나."""
    subs = sorted([d for d in root.iterdir() if d.is_dir() and not d.name.startswith(".")], key=natural_key)
    decks = []
    for d in subs:
        imgs = sorted([f for f in d.iterdir() if f.is_file() and f.suffix.lower() in EXTS], key=natural_key)
        if imgs:
            decks.append((d.name, imgs))
    if not decks:
        imgs = sorted([f for f in root.iterdir() if f.is_file() and f.suffix.lower() in EXTS], key=natural_key)
        if imgs:
            decks.append((root.name, imgs))
    return decks


CSS = """
:root{color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:#0e0f12;color:#e8e8ea;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Apple SD Gothic Neo","Malgun Gothic",sans-serif}
header{position:sticky;top:0;z-index:5;padding:14px 20px;background:#0e0f12ee;border-bottom:1px solid #24262c;backdrop-filter:blur(6px)}
h1{margin:0;font-size:16px;font-weight:700;letter-spacing:-.2px}
.sub{margin-top:4px;font-size:12px;color:#8b8f98}
.deck{padding:22px 20px 6px}
.deck h2{margin:0 0 12px;font-size:13px;font-weight:700;color:#c9ccd4;text-transform:none}
.deck h2 span{color:#6f7480;font-weight:500}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:14px}
.card{position:relative;display:block;background:#15171c;border:1px solid #24262c;border-radius:10px;overflow:hidden;text-decoration:none;color:inherit}
.card img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;background:#0b0c0f}
.num{position:absolute;top:8px;left:8px;min-width:24px;height:24px;padding:0 6px;border-radius:12px;background:#ff2d55;color:#fff;font-size:12px;font-weight:800;display:flex;align-items:center;justify-content:center}
.name{padding:8px 10px;font-size:11px;color:#9599a3;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card:hover{border-color:#3a3e47}
footer{padding:20px;color:#5f636c;font-size:11px}
"""


def render(decks, title: str, root: Path) -> str:
    total = sum(len(i) for _, i in decks)
    parts = [
        "<!doctype html><html lang=ko><head><meta charset=utf-8>",
        "<meta name=viewport content='width=device-width,initial-scale=1'>",
        f"<title>{html.escape(title)}</title><style>{CSS}</style></head><body>",
        f"<header><h1>{html.escape(title)}</h1>",
        f"<div class=sub>{len(decks)}덱 · 카드 {total}장 · {html.escape(str(root))}</div></header>",
    ]
    for name, imgs in decks:
        parts.append(f"<section class=deck><h2>{html.escape(name)} <span>({len(imgs)})</span></h2><div class=grid>")
        for i, p in enumerate(imgs, 1):
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            parts.append(
                f"<a class=card href='{html.escape(rel)}' target=_blank title='{html.escape(p.name)}'>"
                f"<span class=num>{i}</span>"
                f"<img loading=lazy src='{html.escape(rel)}' alt='{html.escape(p.name)}'>"
                f"<div class=name>{i}. {html.escape(p.name)}</div></a>"
            )
        parts.append("</div></section>")
    if not decks:
        parts.append("<p style='padding:40px'>이미지를 찾지 못했습니다. 폴더 경로를 확인하세요.</p>")
    parts.append("<footer>갤러리 보드 · 카드 번호로 수정 지시 (예: \"3번 카드 고쳐줘\")</footer></body></html>")
    return "".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--out", default=None)
    ap.add_argument("--title", default=None)
    ap.add_argument("--open", action="store_true")
    a = ap.parse_args()

    root = Path(a.folder).expanduser().resolve()
    if not root.is_dir():
        raise SystemExit(f"폴더가 없습니다: {root}")
    decks = collect(root)
    title = a.title or f"{root.name} 카드 갤러리"
    out = Path(a.out) if a.out else root / "index-gallery.html"
    out.write_text(render(decks, title, root), encoding="utf-8")
    print(f"{out}  ({len(decks)}덱, {sum(len(i) for _, i in decks)}장)")
    if a.open:
        webbrowser.open(out.as_uri())


if __name__ == "__main__":
    main()
