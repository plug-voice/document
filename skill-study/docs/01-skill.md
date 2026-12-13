# 1. スキルとは

スキルは、特定の作業の手順と、その作業に使うファイルをまとめたフォルダである[^1]。

レビューの手順をスキルに書いておくと、GitHub Copilot は、プロジェクトで決めた観点と形式でレビューする[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/skill-effect-narrow.png 2x">
  <img src="img/skill-effect.png" alt="依頼「uart.c の変更をレビューして」に対する Copilot の指摘。スキルなしでは、一般的な観点で指摘する。スキルありでは、Copilot が code-review スキルを読み込み、プロジェクトで決めた観点と形式で指摘する。指摘は、ファイル:行、重要度、指摘、修正案の列の表で、「待ちループにタイムアウトがない、上限時間で抜ける」と「共有変数に volatile がない、volatile を付ける」の2行">
</picture>

## 1.1 構成

スキルに必須のファイルは、手順を書く SKILL.md だけである[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/skill-structure-narrow.png 2x">
  <img src="img/skill-structure.png" alt="スキルのフォルダ code-review/ の構成。SKILL.md（手順）は必須。scripts/（スクリプト）、references/（資料）、assets/（ひな形などのファイル）は任意">
</picture>

scripts/、references/、assets/ は、ツールや資料を使う作業で置く（6章）。

## 1.2 置き場所

スキルを使える範囲は、置き場所で決まる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/skill-location-narrow.png 2x">
  <img src="img/skill-location.png" alt="スキルの置き場所。ホームディレクトリの ~/.copilot/skills/code-review は、自分だけが、すべてのプロジェクトで使える。プロジェクトのフォルダの uart-driver/.github/skills/code-review は、プロジェクトの全員が、uart-driver で使える。どちらも VS Code と Copilot CLI が読み込む">
</picture>

[^1]: [エージェントのスキル（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/agent-skills)
[^2]: [Specification（Agent Skills）](https://agentskills.io/specification)
