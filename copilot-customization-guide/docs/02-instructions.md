# 2. カスタム指示

作業を問わず守る決まりは、カスタム指示に書く。カスタム指示は、人が指定しなくても、自動で読み込まれる[^1]。

カスタム指示を書くファイルは、決まりの対象と、読み込む AI ツールで選ぶ。

| ファイル | 書く内容 | 読み込む AI ツール |
| --- | --- | --- |
| `copilot-instructions.md` | プロジェクト全体の決まり[^1] | Copilot[^2] |
| `AGENTS.md` | プロジェクト全体の決まり[^1] | Copilot と、ほかの AI ツール[^2] |
| `*.instructions.md` | 特定のファイルだけの決まり[^1] | Copilot[^2] |

## 2.1 copilot-instructions.md

`copilot-instructions.md` には、プロジェクトの概要、使うツール、プロジェクトの決まりを書く[^1]。

```markdown title=".github/copilot-instructions.md"
# motor-control

モーター制御のファームウェア。マイコン上で動作し、OS は使わない。

## ビルドとテスト

- ビルド：`make`
- 単体テスト：`make test`（PC 上で実行する）

## 決まり

- 回答とコミットメッセージは、日本語で書く
- 動的メモリ確保（`malloc`、`free`）を使わない
- レジスタには、`hal/` の関数を通してアクセスする
```

依頼のたびに読み込まれるので、短い文で書く[^1]。

## 2.2 AGENTS.md

`AGENTS.md` は、AI ツールに共通の形式で、Copilot のほか、Codex や Cursor なども読み込む[^3]。書き方は `copilot-instructions.md` と同じである。

Copilot だけに向けた決まりは `copilot-instructions.md` に、ほかの AI ツールとも共有する決まりは `AGENTS.md` に書く[^2]。

両方を置くと、Copilot は両方を読み込む。優先順位は決まっていないので、矛盾する内容を書かない[^4]。

## 2.3 \*.instructions.md

`*.instructions.md` は、先頭の `applyTo` に、対象のファイルをパターンで指定する[^4]。

```markdown title=".github/instructions/tests.instructions.md"
---
applyTo: "tests/**/*.c"
---

- テストは、テストフレームワークの Unity で書く
- テスト関数の名前は、`test_<対象の関数>_<条件>` にする
- ハードウェアに依存する関数は、`tests/mocks/` のモックに置き換える
```

この決まりは、Copilot が `tests/` の下の `.c` ファイルを扱うときだけ読み込まれる[^4]。

<div class="key-message" markdown>

常に読み込まれるファイルには、**ほとんどの依頼に当てはまる決まり**だけを書く。対象のファイルが決まっている決まりは、`*.instructions.md` に分ける。

</div>

[^1]: [GitHub Copilotのカスタム手順（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/custom-instructions)
[^2]: [GitHub Copilot コード レビュー（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review)の「カスタム命令、AGENTS.md、スキルの選択」
[^3]: [AGENTS.md](https://agents.md/)
[^4]: [カスタム指示の追加 GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
