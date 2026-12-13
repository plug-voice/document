# 6. 応用編

パケット解析のようにツールや資料を使う作業では、SKILL.md 以外のファイルを役割ごとのフォルダに置く[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/folder-tree-narrow.png 2x">
  <img src="img/folder-tree.png" alt="packet-analysis スキルのフォルダツリー。SKILL.md は手順。scripts/ の summarize.py は tshark を実行するスクリプト。references/ の protocol.md は通信仕様。assets/ の report-template.md は報告のひな形">
</picture>

## 6.1 SKILL.md

SKILL.md の手順では、各ファイルをスキルのフォルダからの相対パスで参照する[^1]。

```markdown title="packet-analysis/SKILL.md"
---
name: packet-analysis
description: キャプチャファイル（.pcap、.pcapng）に記録された制御装置との通信を、通信仕様に照らして解析する。パケットの解析や、制御装置との通信不具合の調査を依頼されたときに使う。
---

# パケット解析

1. `python scripts/summarize.py <キャプチャファイル>` を実行し、コマンドと応答の組ごとに、応答時間を取得する
2. 各組を[通信仕様](references/protocol.md)に照らし、応答の内容と応答時間を確認する
3. 結果を、[報告のひな形](assets/report-template.md)の形式で出力する
```

## 6.2 scripts/

tshark[^2] でコマンドと応答の組を取り出すには、オプションの指定と出力の加工が必要になる。これを動作確認済みのスクリプトにしておくと、Copilot は毎回同じ方法で取り出せる[^3]。

```python title="packet-analysis/scripts/summarize.py"
# 使い方: python scripts/summarize.py <キャプチャファイル>
# コマンドと応答の組ごとの応答時間を出力する
import subprocess
import sys

tshark = [
    "tshark", "-r", sys.argv[1],
    "-o", "data.show_as_text:TRUE",
    "-Y", "tcp.port == 5000 && tcp.len > 0",
    "-T", "fields",
    "-e", "frame.number", "-e", "frame.time_relative",
    "-e", "tcp.dstport", "-e", "data.text",
]
result = subprocess.run(
    tshark, capture_output=True, text=True, check=True
)

print(f"{'FRAME':<6} {'COMMAND':<11} {'RESPONSE':<13} TIME_MS")
for line in result.stdout.splitlines():
    frame, time, port, text = line.split("\t")
    text = text.removesuffix("\\n")
    if port == "5000":
        cmd_frame, cmd, sent = frame, text, float(time)
    else:
        ms = (float(time) - sent) * 1000
        print(f"{cmd_frame:<6} {cmd:<11} {text:<13} {ms:.0f}")
```

出力は、判断に必要な項目だけに絞る。tshark の出力は長く、そのまま Copilot に渡すと、途中で切り捨てられることがある[^4]。

```text title="summarize.py の出力" hl_lines="3"
FRAME  COMMAND     RESPONSE      TIME_MS
4      GET_STATUS  STATUS READY  20
8      GET_TEMP    TEMP 42       250
12     RESET       OK            100
16     GET_STATUS  STATUS READY  20
```

## 6.3 references/

通信仕様のように、判断の基準になる資料は references/ に置く。references/ の資料は、手順でその資料を使うときだけ読み込まれる[^5]。

```markdown title="packet-analysis/references/protocol.md"
# 制御装置の通信仕様

制御装置は、TCP のポート 5000 でコマンドを受け付け、1行の文字列で応答する。

| コマンド | 応答 | 応答時間の上限 |
| --- | --- | --- |
| GET_STATUS | STATUS <状態> | 100 ms |
| GET_TEMP | TEMP <温度> | 100 ms |
| RESET | OK | 500 ms |
```

6.2 の出力で強調した GET_TEMP は、応答時間 250 ms が仕様の上限 100 ms を超えている。

## 6.4 assets/

報告のひな形のように、出力に使うファイルは assets/ に置く[^1]。ひな形を SKILL.md から分けると、報告を作成するときだけ読み込まれる[^3]。

```markdown title="packet-analysis/assets/report-template.md"
# パケット解析の結果

- 対象：<キャプチャファイル名>
- 結果：異常あり／異常なし

## 異常

| フレーム | コマンド | 仕様との違い | 通信仕様 |
| --- | --- | --- | --- |
| <フレーム番号> | <コマンド> | <仕様と違う点> | <仕様の該当箇所> |
```

<div class="key-message" markdown>

スクリプトや資料は、手順で使うときだけ読み込まれる。**作業に必要なファイルをスキルにまとめても、コンテキストを圧迫しない。**

</div>

[^1]: [Specification（Agent Skills）](https://agentskills.io/specification)
[^2]: [tshark(1)（Wireshark）](https://www.wireshark.org/docs/man-pages/tshark.html)
[^3]: [Best practices for skill creators（Agent Skills）](https://agentskills.io/skill-creation/best-practices)
[^4]: [Using scripts in skills（Agent Skills）](https://agentskills.io/skill-creation/using-scripts)
[^5]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
