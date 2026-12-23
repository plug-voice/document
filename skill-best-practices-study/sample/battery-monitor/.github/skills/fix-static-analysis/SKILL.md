---
name: fix-static-analysis
description: C のソースコードを cppcheck で静的解析し、指摘を修正する。修正しない指摘は逸脱として記録する。静的解析や cppcheck の指摘の修正、警告の解消、逸脱の記録を依頼されたときに使う。
---

# 静的解析の指摘の修正

`scripts/analyze.py` の出力が「指摘 0 件」になるまで、`src/` の指摘を修正するか、逸脱として記録する。ファイルを指定されたときは、`python scripts/analyze.py src/battery_log.c` のように、どのスクリプトにも対象のファイルを渡す。

コマンドは、プロジェクトのルートで実行する。`scripts/` は、プロジェクトのルートではなく、このスキルのフォルダにある。cppcheck と Python 3 を使う。

## 手順

1. `python scripts/analyze.py` を実行し、指摘の一覧を取得する
2. 指摘ごとに、修正するか逸脱にするかを決め、`plan.json` に書く

    ```json
    [
      {"file": "src/sample.c", "line": 12, "id": "unreadVariable", "action": "fix"},
      {"file": "src/sample.c", "line": 40, "id": "constParameterPointer", "action": "deviate", "reason": "共用のヘッダーの宣言を変更できない"}
    ]
    ```

3. `python scripts/check_plan.py plan.json` を実行する。エラーが出たら `plan.json` を直し、「計画に問題なし」になるまで繰り返す
4. `plan.json` のとおりに進める
    - `fix`：対象のファイルの資料を読んでから、コードを修正する
        - `src/battery.c`：[ADC の制約](references/battery-adc.md)
        - `src/battery_log.c`：[ログの制約](references/battery-log.md)
    - `deviate`：[逸脱の記録](references/deviation.md)の手順で記録する
5. `python scripts/analyze.py` を再実行する。指摘が残っていれば 2 に戻る。3回繰り返しても残る指摘は、修正をやめて人に報告する
6. `plan.json` を削除し、修正した指摘、逸脱にした指摘、残った指摘を表で報告する

## 間違えやすい点

- `src/` のヘッダーにある関数の宣言は変更しない。ほかの製品のプロジェクトも、同じヘッダーを使っているためである。宣言の変更が必要な指摘は、逸脱にする
