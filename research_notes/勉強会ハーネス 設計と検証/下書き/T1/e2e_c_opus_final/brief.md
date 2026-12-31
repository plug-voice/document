依頼：このリポジトリの、GitHub スペックキットの勉強開始料について、すべてのテンプレートを説明する章を追加してください。（「勉強開始料」は「勉強会資料」の誤変換です）

読む人：GitHub Copilot を VS Code と Copilot CLI で使う、組み込み機器のソフトウェア開発部門の開発者。開発の経験は長いが、Spec Kit は使ったことがなく、英語を読むのには時間がかかる
資料の目的：読む人が、20〜30分で読んで本質をつかみ、最初の一歩を踏み出すための入り口です。詳しいことは、リンク先の一次情報に任せます。日本語で読んで、すぐにわかることが何より大事です。読む人は、この章から読み始めることもあります。

書き方：
- 話題を絞る。1つの節で言うことは1つにし、読む人の判断に要らない細かい条件、例外、内訳は載せない。残した話題は、理由と例を省かずに説明する
- 章の最初に、この章を読むと何がわかるかを書き、章の最後は、読む人がすることで終える

書く場所：`spec-kit-study/docs/13-templates.md` を新しく作り、13章「テンプレート」を書く。`spec-kit-study/mkdocs.yml` の nav と、`spec-kit-study/docs/index.md` の目次に、13章の行を足す。1章から12章までは変えない。
材料：
- `spec-kit-study/sample/meter-gateway/.specify/templates/`：説明するテンプレートの原文。constitution-template.md、spec-template.md、plan-template.md、tasks-template.md、checklist-template.md の5つで、これがすべて（Spec Kit 1.5.1）
- `spec-kit-study/sample/meter-gateway/.specify/memory/constitution.md` と `spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/`：同じテンプレートから、例のプロジェクトで実際に作成された文書。テンプレートの項目に何が書かれるかの例に使える
- `spec-kit-study/sample/meter-gateway/.github/skills/`：各コマンドの定義。どのコマンドが、どのテンプレートを、どう使うかが書いてある
- `spec-kit-study/sample/meter-gateway/.specify/scripts/bash/`：テンプレートを読み込むスクリプト。`common.sh` に、差し替えたテンプレート（`.specify/templates/overrides/` など）を探す順序が書いてある
- `inputs/GitHub Spec Kit 勉強会 事前調査/`：調査の記録。`02_workflow_artifacts.md` の「4. 作成されるファイルとテンプレート」に、テンプレートごとの項目と、公式リポジトリの原文の URL がある
- `spec-kit-study/premises.md`：この資料の前提と、これまでに決めたこと
