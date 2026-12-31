依頼：このリポジトリの、GitHub スペックキットの勉強会資料について、すべてのテンプレートを説明する章を追加してください。

読む人：GitHub Copilot を VS Code と Copilot CLI で使う、組み込み機器のソフトウェア開発部門の開発者。開発の経験は長いが、Spec Kit は使ったことがなく、英語を読むのには時間がかかる。
資料の目的：読む人が、20〜30分で読んで本質をつかみ、最初の一歩を踏み出すための入り口です。詳しいことは、リンク先の一次情報に任せます。日本語で読んで、すぐにわかることが何より大事です。読む人は、この章から読み始めることもあります。

書き方：
- 話題を絞る。1つの節で言うことは1つにし、読む人の判断に要らない細かい条件、例外、内訳は載せない。残した話題は、理由と例を省かずに説明する
- 章の最初に、この章を読むと何がわかるかを書き、章の最後は、読む人がすることで終える

書く場所：`spec-kit-study/docs/13-templates.md` に、13章「テンプレート」を新しく書く。`spec-kit-study/mkdocs.yml` の nav の最後と、`spec-kit-study/docs/index.md` の目次の最後に、13章を足す。1章から12章までの本文は変えない。説明するテンプレートは、初期化で `.specify/templates/` に追加される文書のテンプレート5つ（constitution-template.md、spec-template.md、plan-template.md、tasks-template.md、checklist-template.md）のすべて。
材料：
- `spec-kit-study/sample/meter-gateway/.specify/templates/`：Spec Kit 1.5.1 で初期化した例のプロジェクトに追加された、テンプレート5つの実物
- `spec-kit-study/sample/meter-gateway/.specify/memory/constitution.md` と `spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/`：そのテンプレートから、例の機能追加で実際に作成された文書
- `spec-kit-study/sample/meter-gateway/.github/skills/`：例のプロジェクトに追加されたコマンド（スキル）の実物
- `inputs/spec-kit-upstream/`：github/spec-kit の原文（テンプレート、コマンドの定義、テンプレートの差し替えの公式ドキュメント）。中の `README.md` に、何が入っているかと、公開 URL が書いてある
- `spec-kit-study/premises.md`：この資料の前提と、これまでに依頼者と決めたこと
