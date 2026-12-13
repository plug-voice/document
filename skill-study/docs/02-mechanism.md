# 2. 仕組み

Copilot は、使うスキルだけ、SKILL.md の本文を読み込む[^1]。

## 2.1 読み込み

SKILL.md の先頭には、スキルの名前を表す name と、説明を表す description を書く。Copilot は、起動時にすべてのスキルの name と description を読み込み、依頼時に使うスキルの本文を読み込む[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/skill-loading-narrow.png 2x">
  <img src="img/skill-loading.png" alt="依頼「uart.c の変更をレビューして」を受けたときのコンテキストウィンドウ。起動時に、すべてのスキル（code-review と packet-analysis）の name と description が入る。依頼時に、使うスキルである code-review の SKILL.md の本文が入る。packet-analysis の SKILL.md の本文は読み込まれない">
</picture>

使わないスキルがコンテキストウィンドウに占めるのは、1つあたり約100トークンの name と description だけである。そのため、多くのスキルを置ける[^2]。

## 2.2 使うスキルの決め方

使うスキルは、Copilot が description で選ぶか、人が name で指定する。

| 依頼の例 | 使うスキルの決め方 |
| --- | --- |
| 「uart.c の変更をレビューして」 | Copilot が、依頼の内容と description を照らし合わせて選ぶ[^1] |
| 「`/code-review` uart.c の変更をレビューして」 | 人が、name で指定する[^1] |

## 2.3 カスタム指示、プロンプトとの違い

<div class="rows-focus" markdown>

| | 読み込むタイミング | 書く内容 | 例 |
| --- | --- | --- | --- |
| プロンプト | 人が入力したとき | その場の依頼 | 「uart.c の変更をレビューして」 |
| カスタム指示 | 常に、または対象に指定したファイルを扱うとき[^3] | 作業を問わず守る決まり[^4] | 回答の言語 |
| **スキル** | **依頼に合ったとき、<br>または `/スキル名` で指定したとき**[^1] | **特定の作業の手順**[^4] | **レビューの手順と観点** |

</div>

レビューの手順をプロンプトに書くと、レビューのたびに人が手順を入力することになる。カスタム指示に書くと、レビュー以外の依頼でも読み込まれる。そのため、関係のない手順がコンテキストウィンドウに混ざる[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/context-compare-narrow.png 2x">
  <img src="img/context-compare.png" alt="レビューではない依頼「uart.c に受信タイムアウトを追加して」を受けたときのコンテキストウィンドウの比較。レビューの手順をカスタム指示に書いた場合は、カスタム指示（回答の言語）、レビューの手順、依頼が入り、レビューの手順はこの依頼には不要である。スキルに書いた場合は、カスタム指示（回答の言語）、code-review の name と description、依頼が入り、code-review の SKILL.md の本文は読み込まれない">
</picture>

<div class="key-message" markdown>

スキルは使うときだけ読み込まれるので、**不要なコンテキスト**が混ざらない。特定の作業の手順は、スキルに書く。

</div>

[^1]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^2]: [Specification（Agent Skills）](https://agentskills.io/specification)
[^3]: [GitHub Copilotのカスタム手順（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/custom-instructions)
[^4]: [Copilotカスタマイズ機能の比較（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/comparing-customizations)
