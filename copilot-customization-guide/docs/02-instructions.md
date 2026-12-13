# 2. カスタム指示

作業を問わず守る決まりは、カスタム指示に書く。カスタム指示は、人が指定しなくても、自動で読み込まれる[^1]。

カスタム指示を書くファイルは3つあり、決まりの対象と、読み込む AI ツールが違う。

| ファイル | 書く内容 | 読み込む AI ツール |
| --- | --- | --- |
| `AGENTS.md` | プロジェクト全体、またはフォルダごとの決まり[^3] | Copilot と、ほかの AI ツール[^2] |
| `copilot-instructions.md` | プロジェクト全体の決まり[^1] | Copilot[^2] |
| `*.instructions.md` | 特定のファイルだけの決まり[^1] | Copilot[^2] |

## 2.1 AGENTS.md

`AGENTS.md` には、プロジェクトの概要、ビルドとテストの方法、プロジェクトの決まりを書く[^4]。

```markdown title="AGENTS.md"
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

`AGENTS.md` は AI ツールに共通の形式で、Copilot のほかの AI ツールも読み込む[^2][^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/shared-instructions-narrow.png 2x">
  <img src="img/shared-instructions.png" alt="プロジェクトのフォルダに置いた2つのファイルと、読み込む AI ツールの関係。Copilot に向けた決まりを書いた copilot-instructions.md は、GitHub Copilot が読み込む。AI ツールで共有する決まりを書いた AGENTS.md は、GitHub Copilot、Codex、Cursor が読み込む">
</picture>

`AGENTS.md` は、サブフォルダにも置ける。サブフォルダの `AGENTS.md` は、Copilot がそのフォルダのファイルを扱うときに読み込まれる[^3][^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/nested-agents-narrow.png 2x">
  <img src="img/nested-agents.png" alt="プロジェクトのフォルダ motor-control/ のフォルダツリー。ルートに、プロジェクト全体の決まりを書いた AGENTS.md がある。hal/ に、hal/ の決まりを書いた AGENTS.md がある。hal/gpio.c を扱うときは、ルートの AGENTS.md と hal/AGENTS.md が読み込まれる。src/pwm.c を扱うときは、ルートの AGENTS.md だけが読み込まれる">
</picture>

## 2.2 copilot-instructions.md

`copilot-instructions.md` は、Copilot に向けたファイルである[^2]。書き方は `AGENTS.md` と同じである。`AGENTS.md` と両方を置いたときの優先順位は決まっていないので、矛盾する内容を書かない[^3]。

## 2.3 \*.instructions.md

`*.instructions.md` は、先頭の `applyTo` のパターンに合うファイルを Copilot が扱うときだけ読み込まれる[^3]。

```markdown title=".github/instructions/tests.instructions.md"
---
applyTo: "**/test_*.c"
---

- テストは、テストフレームワークの Unity で書く
- テスト関数の名前は、`test_<対象の関数>_<条件>` にする
- ハードウェアに依存する関数は、`tests/mocks/` のモックに置き換える
```

<picture>
  <source media="(max-width: 600px)" srcset="img/apply-to-narrow.png 2x">
  <img src="img/apply-to.png" alt="扱うファイルによる、コンテキストウィンドウの違い。tests/test_pwm.c を扱うときは、プロジェクト全体の決まりを書いた AGENTS.md と、applyTo に **/test_*.c を指定した tests.instructions.md が読み込まれる。src/pwm.c を扱うときは、AGENTS.md だけが読み込まれ、tests.instructions.md は読み込まれない">
</picture>

## 2.4 選び方

できることは、`copilot-instructions.md` より `AGENTS.md` のほうが多い。

<div class="compare-table" markdown>

| ファイル | ツール間<wbr>共有[^2] | フォルダ<wbr>単位[^2][^3] | パターン<wbr>単位[^3] |
| --- | :---: | :---: | :---: |
| `AGENTS.md` | ○ | ○ | × |
| `copilot-instructions.md` | × | × | × |
| `*.instructions.md` | × | ○ | ○ |

</div>

`*.instructions.md` は、決まりの対象をファイル名のパターンで絞るときにだけ使う。

<div class="key-message" markdown>

作業を問わず守る決まりは、基本的に **`AGENTS.md`** に書く。

</div>

[^1]: [GitHub Copilotのカスタム手順（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/custom-instructions)
[^2]: [GitHub Copilot コード レビュー（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review)の「カスタム命令、AGENTS.md、スキルの選択」
[^3]: [カスタム指示の追加 GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
[^4]: [AGENTS.md](https://agents.md/)
[^5]: [Custom instructions reference（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
