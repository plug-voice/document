# 7. AI エージェント設定ファイル

プロジェクトの決まりは、リポジトリに置いたファイルで AI に伝え、行わせてはならない操作は、ツールの設定で技術的に制限する。

## 7.1 設定ファイル

AI コーディングエージェントは、リポジトリに置いた AGENTS.md などの設定ファイルを、作業の開始時に読み込み、プロジェクト固有のルールを踏まえて作業する。ガイドブックは、このファイルを AI エージェント設定ファイルと呼び、AI の挙動を組織の方針に沿わせる最初の統制点としている[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/config-load-narrow.png 2x">
  <img src="img/config-load.png" alt="リポジトリに、ソースコードやドキュメントと一緒に、AGENTS.md を置く。AI コーディングエージェントは、作業の開始時に AGENTS.md を読み込み、プロジェクト固有のルールを踏まえて作業する">
</picture>

## 7.2 書く内容

ガイドブックは、設定ファイルに最低限含める内容を、AGENTS.md のテンプレートとして示しており、2章と5章で説明した決まりも、ここに書く[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/agents-md-narrow.png 2x">
  <img src="img/agents-md.png" alt="AGENTS.md の例。見出しは、概要（リポジトリの目的、関連文書の場所）、構成・コマンド（テストと静的解析のコマンド）、テスト・品質（先にテストを書き、失敗を確かめてから実装する）、セキュリティ（認証情報をコード、ログ、出力に含めない）、してはならないこと（人が期待結果を確定したテストを変更する、承認なく依存関係を追加する）、作業を止める条件（同じ失敗を繰り返した場合、仕様が曖昧な場合）、プルリクエスト（変更の目的、AI を利用した範囲、実施したテスト）。テスト・品質と、確定したテストを変更しないことは、5.2 の検証基準に当たる。作業を止める条件は、2.3 の作業の進め方に当たる">
</picture>

## 7.3 正本

指示の正本は1つにし、複数のツールを使うときは、ツール共通の形式である AGENTS.md を正本として、ツール固有のファイルからは読み込みの機能で参照する[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/single-source-narrow.png 2x">
  <img src="img/single-source.png" alt="AGENTS.md を指示の正本とし、CLAUDE.md や GEMINI.md などのツール固有のファイルからは、読み込みの機能で参照する。同じ内容を、複数のファイルに書き写さない">
</picture>

| ツール | 指示のファイル | AGENTS.md の扱い |
| --- | --- | --- |
| 共通 | `AGENTS.md` | 指示の正本 |
| Claude Code | `CLAUDE.md` | `CLAUDE.md` に `@AGENTS.md` と書いて読み込む |
| Gemini CLI | `GEMINI.md` | 設定で読み込める。`GEMINI.md` に `@AGENTS.md` と書いて読み込むこともできる |
| Codex CLI | `AGENTS.md` | 標準で読み込む |

ファイル名、場所、読み込みの方法は、ツールの版によって変わるので、公式ドキュメントで確認する[^4]。

## 7.4 書き方と管理

設定ファイルは、短く具体的に書き、リポジトリで管理する[^3]。

| 原則 | 内容 |
| --- | --- |
| 200行未満を目安に絞る | 長くなると、AI が個々の指示を守らなくなる。「この記載を削除したら AI が誤るか」を確認し、誤らないなら削除する |
| 具体的に書く | 問題が起きたときは、「注意すること」のような抽象的な記載ではなく、具体的な手順と禁止事項として追記する |
| 重要なロジックの確認手順を書く | 認証やアクセス権限などの重要なロジックは、変更前の確認手順を明記する |
| リポジトリで管理する | 変更は、プルリクエストによるレビューを経て反映する。チームの決まりを、個人用の設定に置かない |
| 外部の設定は確認する | 外部から取得したリポジトリの設定ファイルには、悪意ある指示が含まれている可能性があるので、内容を確認してから使う |

## 7.5 指示と強制

設定ファイルは AI への指示であり、AI が必ず従うことを保証するものではないので、行わせてはならない操作は、ツールが強制する設定で技術的に制限する[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/instruct-enforce-narrow.png 2x">
  <img src="img/instruct-enforce.png" alt="指示と強制。設定ファイルは AI への指示で、AI が読んで従うが、必ず従う保証はない。権限ルール、サンドボックス、フックは、ツールが強制する。権限ルールは、ファイルの読み書きやコマンドの実行などの、ツールの呼び出しごとに、拒否、確認、許可を定める。サンドボックスは、AI が実行するコマンドのファイルアクセスと通信を、限られた範囲に閉じ込める。フックは、ツールの実行の前後に確認の処理を実行し、条件に合わない操作を止める">
</picture>

守られない指示に強調の語を加えても効果は小さいので、記載を短くするか、フックや権限ルールで担保する[^3]。

## 7.6 許可する操作

AI に自律的に実行させる操作は、範囲を限定して許可し、確認と制限をすべて省略する設定は使用しない[^6]。

<div class="fit-narrow" markdown>

| 許可レベル | 内容 | 条件 |
| --- | --- | --- |
| 読み込みのみ | 情報収集、調査、提案の生成 | なし |
| 読み込みとファイルの書き込み | コードの生成と修正 | 書き込みの範囲を、プロジェクトのディレクトリ内に限定する |
| コマンドの実行 | ビルド、テストの実行など | テスト環境だけで実行する。本番環境での直接の実行は禁止する |
| 判定の仕組みによる承認 | 操作の可否を、人に代わって、分類器などの判定の仕組みが判断する | サンドボックス、権限ルールと組み合わせて使う。利用を認めるかどうかは、組織が判断する |
| 全権限 | 確認と制限をすべて省略する | 使用しない |

</div>

個々の操作を拒否、確認、許可のどれにするかは、その操作を取り消せるかどうかで分ける[^7]。

<picture>
  <source media="(max-width: 600px)" srcset="img/deny-ask-allow-narrow.png 2x">
  <img src="img/deny-ask-allow.png" alt="拒否、確認、許可の分け方。拒否は、取り消せない操作と、外部に情報が出る操作。例は、強制的な push、変更履歴の破棄、認証情報の読み取り。確認は、影響は大きいが元に戻せる操作。例は、ライブラリの追加。許可は、読み取るだけの操作と、手元で完結する操作。例は、差分の表示、テスト、静的解析">
</picture>

<div class="key-message" markdown>

決まりは、**AGENTS.md を正本**として短く具体的に書き、リポジトリで管理する。設定ファイルは指示であり、従う保証はないので、行わせてはならない操作は、権限ルール、サンドボックス、フックで**技術的に制限**する。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.1「なぜ設定ファイルが重要か」
[^2]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.3「ツール別の設定ファイル」①「最低限含めるべき内容」
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.2「運用上の原則」
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.3「ツール別の設定ファイル」
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.1「なぜ設定ファイルが重要か」、2.3.2「権限・サンドボックスの設定（Claude Code の例）」
[^6]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.3.1「AI コーディングエージェント（自律実行モード）のリスクと制約」
[^7]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.3.2「権限・サンドボックスの設定（Claude Code の例）」④「設定の考え方（共通）」
