# 11. もとにした実例

2章から9章の書き方は、公開されているツール、ガイドライン、各社の事例をもとにしている。章ごとに、決めたことと、もとにした実例を示す。

## 11.1 実例の一覧

もとにしたのは、次のツール、ガイドライン、事例である。

<div class="wrap-first" markdown>

| 名前 | 内容 |
| --- | --- |
| GitHub Spec Kit | 仕様を先に文書にしてから AI に実装させるためのツール。要件、設計、実装タスクのテンプレートがある |
| Kiro | 要件、設計、実装タスクの文書を作成してから実装する、AWS の AI 開発ツール |
| OpenAI の報告 | コードをすべて AI エージェントに書かせた、製品開発の報告 |
| DS-930 | デジタル庁の「AI 駆動開発実践ガイドブック」 |
| IPA のハンドブック | 情報処理推進機構の「AI 時代の要求管理ハンドブック」 |
| エブリー、アジアクエスト、JCB、シンプレクス | 設計書を Markdown で書き、AI に読ませたり作成させたりした事例を、技術ブログで公開している |
| フューチャー | Markdown の設計書の規約を公開している |
| ROS 2、Zephyr | ロボット向けのソフトウェア基盤と、RTOS。メッセージの定義の正本の例として挙げる |

</div>

## 11.2 文書の種類と置き場所

2章で決めたことと、もとにした実例である。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 要件、設計、実装タスクを別のファイルに分ける | Spec Kit は `spec.md`、`plan.md`、`tasks.md` に、Kiro は `requirements.md`、`design.md`、`tasks.md` に分ける[^speckit][^kiro-specs] |
| 機能ごとのフォルダに置く | Spec Kit は `specs/` の下に、Kiro は `.kiro/specs/` の下に、機能ごとのフォルダを作成する。Kiro は、コードベース全体を1つの仕様にまとめないよう勧めている[^kiro-best] |
| 指示ファイルを目次にする | OpenAI は、`AGENTS.md` を約100行の目次にし、詳しい内容を `docs/` の文書に分けた[^openai] |

</div>

## 11.3 文書の型

3章で決めたことと、もとにした実例である。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 要件の見出しを固定する | Spec Kit は、要件のテンプレートで見出しを固定し、必須の見出しに `(mandatory)` の印を付けている[^speckit-spec] |
| 決定記録の見出しを固定する | DS-930 は、決定記録のテンプレートを示している[^ds-adr]。サンプルの決定記録は、その見出しを使っている |
| 目的を先頭に書く | DS-930 は、ファイルの先頭に文書の目的と役割を1〜2文で書くとしている[^ds-173] |
| 対象外と未確定箇所の見出しを用意する | エブリーは、設計書の冒頭に「スコープ外」を書き、確定していないことを「未確定事項」の節に書いている[^every] |
| 前提の見出しを用意する | Spec Kit のテンプレートには、前提を書く見出し `## Assumptions` がある[^speckit-spec] |
| 書くことのない見出しに「なし」と書く | アジアクエストは、見出しを残して「なし」と書く[^aq] |

</div>

## 11.4 識別情報

4章で決めたことと、もとにした実例である。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 記号と連番の番号を付ける | Spec Kit は、機能要件に `FR-001`、実装タスクに `T001` のような番号を付ける[^speckit-tasks]。Kiro の公式リポジトリの文書は、要件に `Requirement 1`、受け入れ基準に `1.1` と付けている[^kiro-repo] |
| 番号を変えない | Spec Kit は、実装タスクの番号を振り直さず、使い回しもしない[^speckit-converge] |
| 実装タスクに要件の番号を書く | Kiro の公式リポジトリの実装タスクは、`_Requirements: 6.1, 6.2` のように、対応する受け入れ基準の番号を書いている[^kiro-repo] |
| テストの名前に番号を入れる | DS-930 の `AGENTS.md` の例は、テストの名前かコミットに要件の番号を書くよう、AI に指示している[^ds-agents]。サンプルでは、受け入れ基準の番号をテストの名前に入れている |
| 文書 ID と版は、規定で求められるときだけ書く | Spec Kit の要件のテンプレートには、文書 ID も版もない[^speckit-tasks]。IPA は、文書 ID や版を書くと決めた社内規則の例を示している[^ipa-14] |

</div>

## 11.5 記法

5章で決めたことと、もとにした実例である。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 条件、主語、動作を1文に書く | Kiro は、`WHEN 条件 THE SYSTEM SHALL 動作` の形で、条件と動作を1文に書く[^kiro-feature] |
| 主語に用語集の語を使う | Kiro の公式リポジトリの要件は、用語集で定義した語を主語にしている[^kiro-req] |
| 受け入れ基準を、確認できる条件として書く | Spec Kit は、前提、操作、結果を、`Given`、`When`、`Then` の順に書く[^speckit-spec]。DS-930 は、「〜の場合、〜となる」の形式で書くとしている[^ds-ac] |
| 曖昧な語を書き直す | IPA は、文脈によって解釈が変わる表現として、「速やかに」「必要に応じて」「適切に」を挙げている[^ipa-46] |
| 図を Mermaid で書く | JCB は、AI が draw.io の図のつながりを正しく読み取れないことがあったので、設計の図を Mermaid に移した[^jcb] |
| 決まっていないことに印を付ける | Spec Kit は、要件の文の中に `[NEEDS CLARIFICATION: 質問]` と書く[^speckit-spec]。アジアクエストは、不明な情報には `（要確認）` と書き、推測で補わないよう、AI に指示している[^aq] |

</div>

## 11.6 機能横断の文書

6章で決めたことと、もとにした実例である。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 共通の文書を、機能のフォルダの外に置く | Spec Kit、Kiro、OpenAI は、共通の決まりを、機能のフォルダとは別の場所に置く[^speckit][^kiro-steering][^openai]。DS-930 は、設計標準などを正本として管理し、指示ファイルから参照させるとしている[^ds-163] |
| 内容を書き写さずに参照する | Kiro には、文書の中からほかのファイルを参照する書き方がある[^kiro-steering]。DS-930 は、同じ内容を複数の文書に手作業で書かないよう求めている[^ds-173] |
| 読み込む条件を付ける | Kiro は、毎回読み込むのか、特定のファイルを扱うときだけ読み込むのかを、文書ごとに指定する[^kiro-steering]。GitHub Copilot も、対象のファイルのパターンを指定できる[^copilot] |
| メッセージの定義の正本を1つに決める | ROS 2 は、専用の `.msg` ファイルを正本にする[^ros2]。Zephyr は、C のマクロを正本にする[^zephyr]。フューチャーの規約は、API の定義ファイルを正本にする[^future] |

</div>

<div class="supplement" markdown>

文書、コード、定義ファイルのどれを正本にするのがよいかを比べた資料は、見つかっていない。サンプルでは、仕様のレビューを通すことを優先して、Markdown の表を選んだ。

</div>

## 11.7 開発プロセスの文書

7章で決めたことと、もとにした実例である。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 毎回守る決まりを、指示ファイルに短く書く | DS-930 は、`AGENTS.md` の例に、テストのコマンド、テストを先に書くこと、AI にさせないことを書いている[^ds-agents]。長さの目安は、200行未満としている[^ds-212] |
| テスト駆動開発の決まりを書く | VS Code のドキュメントは、失敗を確認してから実装することなどを、指示ファイルに書く決まりの例として示している[^vscode-tdd] |
| 特定の作業の手順を、スキルに分ける | DS-930 は、複数の手順からなる作業を、必要なときだけ読み込まれる手順書に分けるとしている[^ds-212] |
| 例外なく守らせる決まりを、機械で判定する | DS-930 は、機械で判定できることを、フックや CI などで自動で強制するとしている[^ds-163] |

</div>

## 11.8 検査

8章で決めたことと、もとにした実例である。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 形式を機械で検査する | OpenAI は、文書が最新であること、相互に参照されていること、構造が正しいことを、専用の lint と CI で検査している[^openai] |
| 内容を AI に検査させる | Spec Kit と Kiro には、文書を読んで矛盾、曖昧さ、不足を報告するコマンドがある[^speckit-analyze][^kiro-analyze] |

</div>

## 11.9 人による閲覧

9章で決めたことと、もとにした実例である。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| Markdown から Web サイトを生成する | シンプレクスは、Excel の仕様書を Markdown に移し、静的サイトとして公開した[^simplex] |
| 人が読む範囲を決める | エブリーは、人が細かく読む設計書と、主に AI が読む実装計画を分けた[^every] |

</div>

[^speckit]: [Spec Kit のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)。2026年12月の v1.5.1
[^speckit-spec]: [spec-template.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)。2026年12月の v1.5.1
[^speckit-tasks]: [spec-template.md](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)、[tasks-template.md](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)（github/spec-kit）。2026年12月の v1.5.1
[^speckit-converge]: [converge.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/converge.md)。実装タスクを追加する手順に「Never reuse or renumber existing IDs.」とある
[^speckit-analyze]: [analyze.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md)。2026年12月の v1.5.1
[^kiro-specs]: [Specs（Kiro Docs）](https://kiro.dev/docs/specs/)
[^kiro-best]: [Best practices（Kiro Docs）](https://kiro.dev/docs/specs/best-practices/)
[^kiro-steering]: [Steering（Kiro Docs）](https://kiro.dev/docs/steering/)
[^kiro-feature]: [Feature Specs（Kiro Docs）](https://kiro.dev/docs/specs/feature-specs/)。この記法は EARS（Easy Approach to Requirements Syntax）と呼ばれる
[^kiro-analyze]: [Analyze Requirements（Kiro Docs）](https://kiro.dev/docs/specs/analyze-requirements/)
[^kiro-repo]: [kirodotdev/Kiro の .kiro/specs/github-issue-automation（GitHub）](https://github.com/kirodotdev/Kiro/tree/main/.kiro/specs/github-issue-automation)。Kiro の公式ドキュメントが、この書き方を定めているわけではない
[^kiro-req]: [kirodotdev/Kiro の .kiro/specs/github-issue-automation/requirements.md（GitHub）](https://github.com/kirodotdev/Kiro/blob/main/.kiro/specs/github-issue-automation/requirements.md)
[^openai]: [Harness engineering: leveraging Codex in an agent-first world（OpenAI）](https://openai.com/index/harness-engineering/)。2026年2月。1つの製品の開発での報告
[^ds-adr]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.4「チェックリスト」の D の「ADR テンプレート」
[^ds-173]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.3「成果物が AI-Ready（AI 可読）であること」
[^ds-agents]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.3「ツール別の設定ファイル」の AGENTS.md の例
[^ds-ac]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.2.3「要件定義フェーズ」の「受入基準の作成」のプロンプト例
[^ds-163]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」。DS-930 は、指示ファイルを「AI エージェント設定ファイル」と呼んでいる
[^ds-212]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.2「運用上の原則」
[^ipa-14]: [AI 時代の要求管理ハンドブック（IPA）](https://www.ipa.go.jp/digital/kaihatsu/rqr7mi000000f5up-att/req-mgmt-hb.pdf) 14.2「Markdown による軽量な構造化」
[^ipa-46]: [AI 時代の要求管理ハンドブック（IPA）](https://www.ipa.go.jp/digital/kaihatsu/rqr7mi000000f5up-att/req-mgmt-hb.pdf) 4.6「言語の違いを吸収する要求定義」。2026年12月の Version 1.0.1
[^every]: [Claude Code ぶん回して仕様駆動開発を実践してみた 〜 設計書3.6万行と6つの落とし穴 〜（every Tech Blog）](https://tech.every.tv/entry/2026/10/14/120000)。2026年10月
[^aq]: [脱Excel！生成AI(Github Copilot)を活用した詳細設計の効率化術（アジアクエスト Tech Blog）](https://techblog.asia-quest.jp/202605/excel-to-markdown-detailed-design-with-githubcopilot)。2026年6月。AI に詳細設計書を作成させるフォーマットの「作成ルール」
[^jcb]: [AI駆動開発に向けた作図ツールの見直し〜draw.ioからMermaidへの移行検証と実践〜（JCB Tech Blog）](https://tech.jcblab.jp/entry/2026/12/11/090000)。2026年12月。全体のアーキテクチャ図だけは、人が draw.io で管理している
[^simplex]: [AIエージェントでExcel仕様書をMarkdown化するために工夫したこと（シンプレクス）](https://note.com/simplex_engineer/n/n83b3801a7ece)。2026年6月
[^future]: [Markdown設計ドキュメント規約（フューチャー株式会社）](https://future-architect.github.io/arch-guidelines/documents/forMarkdown/markdown_design_document.html)
[^ros2]: [Interface specifications（ROS 2 Documentation）](https://docs.ros.org/en/lyrical/ROS-Framework/interfaces/Working-with-interfaces/Interface-specifications.html)
[^zephyr]: [Zephyr bus (zbus)（Zephyr Project Documentation）](https://docs.zephyrproject.org/latest/services/zbus/index.html)
[^copilot]: [GitHub Copilot用のリポジトリカスタム命令の追加（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)
[^vscode-tdd]: [Practice test-driven development with AI（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide)
