"""src/ を cppcheck で解析し、指摘を1行に1件ずつ出力する。

使い方: python scripts/analyze.py [ファイル ...]（プロジェクトのルートで実行する）
        例: python scripts/analyze.py src/battery_log.c
        ファイルを指定すると、そのファイルの指摘だけを出力する
終了コード: 0 = 指摘なし、1 = 指摘あり、2 = 解析できない
"""
import subprocess
import sys

# 解析の条件（プロジェクトで決めたもの）
OPTIONS = [
    "--quiet",
    "--enable=warning,style,performance,portability",
    "--inline-suppr",  # コード中の cppcheck-suppress を有効にする
    "--suppress=missingIncludeSystem",
    "-Isrc", "-Ivendor",
    "--template={file}:{line} [{severity}] {id}: {message}",
]

# 1回に出力する件数。1件が約30トークンなので、50件で約1,500トークンになる
MAX_ITEMS = 50


def findings(files=()):
    try:
        result = subprocess.run(
            ["cppcheck", *OPTIONS, "src"], capture_output=True, text=True
        )
    except FileNotFoundError:
        print("エラー: cppcheck が見つからない。"
              "インストールしてから、もう一度実行する", file=sys.stderr)
        sys.exit(2)
    if result.returncode != 0:
        print(f"エラー: cppcheck が失敗した。プロジェクトのルートで"
              f"実行しているかを確認する\n{result.stdout}", file=sys.stderr)
        sys.exit(2)
    lines = sorted(set(x for x in result.stderr.splitlines() if " [" in x))
    if files:
        lines = [x for x in lines if x.split(":")[0] in files]
    return lines


if __name__ == "__main__":
    items = findings(sys.argv[1:])
    for line in items[:MAX_ITEMS]:
        print(line)
    if len(items) > MAX_ITEMS:
        print(f"（残り {len(items) - MAX_ITEMS} 件は省略した。上の指摘から修正する）")
    print(f"指摘 {len(items)} 件")
    sys.exit(1 if items else 0)
