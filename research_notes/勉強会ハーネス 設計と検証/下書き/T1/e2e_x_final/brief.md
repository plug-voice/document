依頼：このリポジトリの、GitHub スペックキットの勉強開始料について、すべてのテンプレートを説明する章を追加してください。

読む人：GitHub Copilot を VS Code と Copilot CLI で使う、組み込み機器のソフトウェア開発部門の開発者。開発の経験は長いが、Spec Kit は使ったことがない。この資料の1章から12章までを読んだところで、英語を読むのには時間がかかる。
資料の目的：読む人が、20〜30分で読んで本質をつかみ、最初の一歩を踏み出すための入り口です。詳しいことは、リンク先の一次情報に任せます。日本語で読んで、すぐにわかることが何より大事です。

書き方：
- 話題を絞る。1つの節で言うことは1つにし、読む人の判断に要らない細かい条件、例外、内訳は載せない。残した話題は、理由と例を省かずに説明する
- 章の最初に、この章を読むと何がわかるかを書き、章の最後は、読む人がすることで終える

書く場所：`spec-kit-study/docs/13-templates.md` に、13章「テンプレート」を新しく書く。`spec-kit-study/mkdocs.yml` の nav と、`spec-kit-study/docs/index.md` の目次に、13章を足す。1章から12章は変えない。
材料：
- `spec-kit-study/sample/meter-gateway/.specify/templates/`：Spec Kit 1.5.1 の初期化で追加された、テンプレートの実物。constitution、spec、plan、tasks、checklist の5つで、これがすべて
- `spec-kit-study/sample/meter-gateway/.specify/memory/constitution.md` と `spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/`：5つのテンプレートから実際に作成された文書（constitution.md、spec.md、plan.md、tasks.md、checklists/communication-errors.md）
- `spec-kit-study/sample/meter-gateway/.github/skills/` と `spec-kit-study/sample/meter-gateway/.specify/scripts/bash/`：各コマンドが、テンプレートをどう読み込み、どう埋めるか
- `inputs/official-templates/` と `inputs/official-commands/`：公式リポジトリ（github/spec-kit）の v1.5.1 のテンプレートと、コマンドの定義の原文。公開されている場所は https://github.com/github/spec-kit/tree/main/templates
- `inputs/official-docs/customization.md`：公式ドキュメントの、テンプレートの差し替え方の原文。公開されている場所は https://github.github.io/spec-kit/how-to/customization.html
- `spec-kit-study/docs/`：1章から12章。同じ例、同じ言葉、同じ体裁に合わせる
決まっていること：5つのテンプレートを、すべて説明する。
