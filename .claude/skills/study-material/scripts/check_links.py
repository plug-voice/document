# 使い方: python scripts/check_links.py <フォルダ名>
# docs/ の Markdown に書かれたすべての URL を開き、結果を出力する
#   OK        開ける
#   REDIRECT  別の URL に転送される（転送先を出力する）
#   NG        開けない
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit("使い方: python scripts/check_links.py <フォルダ名>")

# コードブロックの中の URL は、例として書かれたものであるため、対象外にする
urls = {}
for path in sorted(Path(sys.argv[1], "docs").rglob("*.md")):
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    for url in re.findall(r"https?://[^\s<>\"`*\]、。「」（）]+", text):
        # URL の直後に続く日本語の文を除く
        url = re.match(r"[\x21-\x7e]+", url).group().rstrip(".,")
        # Markdown のリンクの閉じ括弧を除く。URL の中の括弧は残す
        while url.endswith(")") and url.count(")") > url.count("("):
            url = url[:-1].rstrip(".,")
        urls.setdefault(url, path.name)


def check(item):
    url, name = item
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            final = response.geturl()
        if final.split("#")[0].rstrip("/") == url.split("#")[0].rstrip("/"):
            return True, f"OK        {name}  {url}"
        return False, f"REDIRECT  {name}  {url}\n          -> {final}"
    except (urllib.error.URLError, TimeoutError, ValueError, OSError) as error:
        return False, f"NG        {name}  {url}\n          {error}"


# NG か REDIRECT が1つでもある場合は、終了コードを 1 にする
with ThreadPoolExecutor(8) as ex:
    results = list(ex.map(check, urls.items()))
for _, line in results:
    print(line)
sys.exit(0 if all(ok for ok, _ in results) else 1)
