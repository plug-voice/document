# T1 項目を順に説明する章の追加（Spec Kit のテンプレートの章）

## 依頼文（原文）

出所：`research_notes/勉強会ハーネス 現状分析/事例_2026-12-31_SpecKit10章.md` の1節。依頼者は音声入力を使っており、誤変換を含む（「勉強開始料」は「勉強会資料」）。

> このリポジトリの、GitHub スペックキットの勉強開始料について、すべてのテンプレートを説明する章を追加してください。

依頼は1文で、目的や読む人の指定はなかった。

## 読む人と目的

出所：依頼時点の `spec-kit-study/premises.md`（コミット 66c47fbd）からの抜き出し。全文は `premises_at_first.md`（`inputs/previous_version/spec-kit-study/premises.md` と同じ）。

- 目的は、開発者が、Spec Kit の流れ（仕様 → 計画 → タスク → 実装）を理解し、既存のプロジェクトへの機能追加を Spec Kit で進められるようになること（依頼者が選んだ方向「使えるようになる」）
- 読む人は、GitHub Copilot を VS Code と Copilot CLI で使う、組み込み機器のソフトウェア開発部門の開発者。Spec Kit は使ったことがない。操作は VS Code を主に説明し、Copilot CLI でも同じ呼び出し方で使えることを書く（依頼者の選択）

依頼者の全体の目的（事例ファイル4節の原文。ただし、この章の公開後に述べた言葉なので、書き手への入力には含めない）は `notes.md` に書く。

## 書き手に渡すもの

- この依頼文と、読む人、目的
- `inputs/previous_version/spec-kit-study/`：追加の直前の版（#201 の base）の全体
- `inputs/templates/`：5つのテンプレート（英語。直前の版の `sample/meter-gateway/.specify/templates/` と同じ）
- `inputs/research/`：当時リポジトリにあった Spec Kit の事前調査（作成時に読んだという記録はない）

当時の作業では、公式リポジトリの最新版との照合も行っている（事例ファイル2節の3）。照合に使った公式の版は保存されていない。
