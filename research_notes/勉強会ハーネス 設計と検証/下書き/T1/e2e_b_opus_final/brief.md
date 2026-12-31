依頼：このリポジトリの、GitHub スペックキットの勉強開始料について、すべてのテンプレートを説明する章を追加してください。

読む人：GitHub Copilot を VS Code と Copilot CLI で使う、組み込み機器のソフトウェア開発部門の開発者。開発の経験は長いが、Spec Kit は使ったことがなく、英語を読むのには時間がかかる。
資料の目的：読む人が、20〜30分で読んで本質をつかみ、最初の一歩を踏み出すための入り口です。詳しいことは、リンク先の一次情報に任せます。日本語で読んで、すぐにわかることが何より大事です。読む人は、この章から読み始めることもあります。

書き方：
- 話題を絞る。1つの節で言うことは1つにし、読む人の判断に要らない細かい条件、例外、内訳は載せない。残した話題は、理由と例を省かずに説明する
- 章の最初に、この章を読むと何がわかるかを書き、章の最後は、読む人がすることで終える

書く場所：`spec-kit-study/docs/13-templates.md` を新しく作り、13章「テンプレート」を書く。`spec-kit-study/mkdocs.yml` の nav と、`spec-kit-study/docs/index.md` の目次の最後に、13章を足す。1章から12章までは変えない。
材料：
- `spec-kit-study/sample/meter-gateway/.specify/templates/`：Spec Kit 1.5.1 の5つのテンプレートの実物（constitution、spec、plan、tasks、checklist）
- `spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/` と `.specify/memory/constitution.md`：そのテンプレートから実際に作成された文書
- `spec-kit-study/sample/meter-gateway/.github/skills/`：テンプレートを使うコマンドの定義
- `inputs/11_followup_templates.md`：どのコマンドがどのテンプレートを使うか、差し替え方と、試した結果
- `inputs/customization.md`：テンプレートの差し替えの公式ドキュメント（https://github.github.io/spec-kit/how-to/customization.html）
- テンプレートの公開場所は https://github.com/github/spec-kit/tree/main/templates
