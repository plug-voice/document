# 使い方: python scripts/count_ratio.py <フォルダ名>
# 章ごとに、本文の字数、図の枚数、図1枚あたりの字数を出力する
# 本文の字数には、コード、表、脚注、見出し、HTML のタグを含めない
import re
import sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit("使い方: python scripts/count_ratio.py <フォルダ名>")


def count(path):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"````.*?````", "", text, flags=re.S)     # 記法の例（図に数えない）
    figures = len(re.findall(r"^```mermaid", text, flags=re.M))
    text = re.sub(r"```.*?```", "", text, flags=re.S)       # コード
    figures += len(re.findall(r"<img |!\[", text))
    text = re.sub(r"^(\||#|\[\^).*$", "", text, flags=re.M)  # 表、見出し、脚注
    text = re.sub(r"<[^>]+>", "", text)                      # HTML のタグ
    text = re.sub(r"\[\^[^\]]+\]", "", text)                 # 脚注の番号
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)     # リンクの URL
    return len(re.sub(r"\s", "", text)), figures


print(f"{'字数':>5} {'図':>3} {'図1枚あたり':>6}  ファイル")
total_chars = total_figures = 0
for path in sorted(Path(sys.argv[1], "docs").glob("*.md")):
    if path.name == "index.md":
        continue
    chars, figures = count(path)
    total_chars += chars
    total_figures += figures
    ratio = f"{chars / figures:.0f}" if figures else "-"
    print(f"{chars:>7} {figures:>4} {ratio:>11}  {path.name}")
ratio = f"{total_chars / total_figures:.0f}" if total_figures else "-"
print(f"{total_chars:>7} {total_figures:>4} {ratio:>11}  合計")
