#!/usr/bin/env python3
"""公開前に依頼者に見せる、1ページのプレビューを作成する。

使い方:
    python preview.py <資料のフォルダ> [章のファイル名 ...]

- 章を指定した場合は、その章だけを掲載する。指定しない場合は、すべての章を目次の順に掲載する
- 作成されるのは `<資料のフォルダ>/.preview/preview.html` の1ファイルである。公開されるページと同じ見た目で、
  スタイルと画像を含むため、このファイルだけで表示できる
- 依頼者に見せる方法：非公開のページを配置する手段（claude-artifacts の publish_files など）があれば、
  このファイルを index.html として配置し、リンクを伝える。なければ、.preview/ の画面の画像を送信する
"""
import base64
import html
import mimetypes
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def nav_pages(folder):
    """mkdocs.yml の nav に書かれた順に並べた、Markdown のファイル名。"""
    text = (folder / "mkdocs.yml").read_text(encoding="utf-8")
    m = re.search(r"^nav:\n((?:[ \t]+.*\n?|\n)+)", text, flags=re.M)
    names = re.findall(r"([\w./-]+\.md)\s*$", m.group(1), flags=re.M) if m else []
    return names or sorted(p.name for p in (folder / "docs").glob("*.md"))


def data_uri(path):
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def article(site, page, n, included):
    """1ページの本文を取り出し、ほかのページの本文と1ページに並べられるように、id とリンクを変更する。"""
    text = (site / page).read_text(encoding="utf-8")
    m = re.search(r'<article class="md-content__inner md-typeset">(.*?)</article>', text, flags=re.S)
    body = m.group(1)
    pre = f"p{n}-"
    body = re.sub(r'\bid="([^"]+)"', lambda g: f'id="{pre}{g.group(1)}"', body)
    body = re.sub(r'\bfor="([^"]+)"', lambda g: f'for="{pre}{g.group(1)}"', body)
    body = re.sub(r'\bname="(__[^"]+)"', lambda g: f'name="{pre}{g.group(1)}"', body)

    def link(g):
        href = html.unescape(g.group(1))
        if href.startswith("#"):
            return f'href="#{pre}{href[1:]}"'
        if re.match(r"[a-z]+:", href):
            return g.group(0)
        target, _, frag = href.partition("#")
        name = os.path.normpath(target)
        if name in included:
            k = included.index(name) + 1
            return f'href="#p{k}-{frag}"' if frag else f'href="#p{k}-top"'
        return f'data-href="{html.escape(href)}" class="not-in-preview"'
    body = re.sub(r'\bhref="([^"]*)"', link, body)

    def src(g):
        ref = html.unescape(g.group(2)).split(" ")[0]
        if re.match(r"(data:|https?:)", ref):
            return g.group(0)
        path = (site / page).parent / ref
        return f'{g.group(1)}="{data_uri(path)}"' if path.is_file() else g.group(0)
    body = re.sub(r'\b(src|srcset)="([^"]+)"', src, body)
    return f'<article class="md-content__inner md-typeset" id="{pre}top">{body}</article>', text


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    folder = Path(args[0])
    site = Path(tempfile.mkdtemp(prefix="site_"))
    r = subprocess.run(["mkdocs", "build", "-q", "-f", str(folder / "mkdocs.yml"), "-d", str(site)],
                       capture_output=True, text=True, env={**os.environ, "NO_MKDOCS_2_WARNING": "1"})
    if r.returncode != 0:
        sys.exit("ビルドできない：\n" + r.stderr[-1500:])
    names = args[1:] or nav_pages(folder)
    pages = [n[:-3] + ".html" for n in names if (site / (n[:-3] + ".html")).is_file()]
    if not pages:
        sys.exit("掲載するページがない")
    parts, first = [], None
    for i, page in enumerate(pages, 1):
        body, full = article(site, page, i, pages)
        parts.append(body)
        first = first or full
    site_name = html.unescape(re.search(r"<title>(.*?)</title>", first, flags=re.S).group(1)).split(" - ")[-1].strip()
    body_tag = re.search(r"<body[^>]*>", first).group(0)
    css = []
    for href in re.findall(r'<link rel="stylesheet" href="([^"]+)"', first):
        if href.startswith("http"):
            css.append(f'<link rel="stylesheet" href="{href}">')
        elif (site / href).is_file():
            css.append("<style>" + (site / href).read_text(encoding="utf-8").replace("</style", "<\\/style") + "</style>")
    js = []
    figjs = site / "javascripts/fig.js"
    if figjs.is_file():
        js.append("<script>" + figjs.read_text(encoding="utf-8") + "</script>")
    if any('class="mermaid"' in p for p in parts):
        js.append('<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>'
                  "<script>document.querySelectorAll('pre.mermaid').forEach(p=>{const d=document.createElement('div');"
                  "d.className='mermaid';d.textContent=p.textContent;p.replaceWith(d)});"
                  "mermaid.initialize({startOnLoad:false});mermaid.run()</script>")
    scope = "全体" if len(args) == 1 else "、".join(names)
    toc = ""
    if len(pages) > 1:
        titles = [re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", p, flags=re.S).group(1)).strip() if "<h1" in p else n
                  for p, n in zip(parts, pages)]
        toc = "<nav class=\"preview-toc\">" + "".join(f'<a href="#p{i}-top">{html.escape(t)}</a>' for i, t in enumerate(titles, 1)) + "</nav>"
    out = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(site_name)}（公開前の下書き）</title>
<meta name="claude:search" content="勉強会の資料「{html.escape(site_name)}」の、公開前の下書き。公開されるページと同じ見た目で、本文を1ページに並べている。公開してよいかを確認するためのページである。">
{''.join(css)}
<style>
.md-main__inner {{ margin-top: 0; }}
.md-content {{ max-width: 46rem; margin: 0 auto; }}
.md-content__inner {{ padding-top: .6rem; }}
.md-content__inner + .md-content__inner {{ margin-top: 2.4rem; padding-top: 2rem; border-top: .2rem solid var(--md-default-fg-color--lightest); }}
.preview-bar {{ padding: .5rem .8rem; font-size: .7rem; color: var(--md-default-fg-color--light); background: var(--md-code-bg-color); }}
.preview-toc {{ display: flex; flex-wrap: wrap; gap: .3rem .9rem; padding: .6rem .8rem 0; font-size: .7rem; }}
a.not-in-preview {{ color: inherit; text-decoration: underline dotted; cursor: default; }}
.md-typeset .headerlink {{ display: none; }}
</style>
</head>
{body_tag}
<div class="preview-bar">公開前の下書き（{html.escape(scope)}）。点線の下線が付いたリンクは、この下書きに含まれていないページへのリンク</div>
{toc}
<div class="md-container"><main class="md-main"><div class="md-main__inner md-grid"><div class="md-content">
{''.join(parts)}
</div></div></main></div>
{''.join(js)}
</body>
</html>
"""
    dest = folder / ".preview"
    dest.mkdir(exist_ok=True)
    (dest / "preview.html").write_text(out, encoding="utf-8")
    size = len(out.encode()) / 1e6
    print(f"{dest / 'preview.html'}（{size:.1f} MB、{len(pages)} ページ）")
    if size > 14:
        print("16 MB を超えると、ページとして配置できない。章を分けて作成する")


if __name__ == "__main__":
    main()
