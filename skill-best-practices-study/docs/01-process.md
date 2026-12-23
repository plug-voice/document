# 1. 作成の進め方

スキルを作成するときは、SKILL.md を書き始める前に、スキルなしで AI に依頼する。

## 1.1 作成の順序

スキルなしで依頼した結果から AI の間違いを記録し、その間違いを防ぐ指示を書く。依頼する前に書き始めると、実際には起きない問題への指示まで書いてしまう[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/process-narrow.png 2x">
  <img src="img/process.png" alt="スキルを作成する順序。スキルなしで依頼する（1章）、間違いを記録する（1章）、間違いを防ぐ指示を書く（2〜6章）、スキルありとなしを比べる（7章）、共有する（8章）の順に進める。比べた結果、間違いが残れば、指示を書き直す">
</picture>

## 1.2 スキルなしでの依頼

電池の残量を計測するプロジェクト `battery-monitor` で、静的解析の指摘の修正をスキルなしで依頼した。このプロジェクトには、修正しない指摘を「逸脱」と呼び、その理由を記録する決まりがある。

AI は不具合を修正できたが、プロジェクトの決まりは守れなかった[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/baseline-narrow.png 2x">
  <img src="img/baseline.png" alt="スキルなしの AI に「静的解析の指摘を修正して。」と依頼した結果。できたことは、範囲外アクセスなどの不具合の修正、メーカー提供のコードを変更しないこと、修正した後の解析。できなかったことは4つある。プロジェクトの条件で解析せず、決めた条件と違うオプションで実行した。ログの長さを検査装置の上限に合わせず、受信バッファの16バイトを超える18バイトのログを出力する。ほかの製品と共用するヘッダーを変更し、関数の宣言に const を付けた。修正しない指摘を、docs/deviations.md に記録しなかった">
</picture>

## 1.3 スキルに書くこと

スキル `fix-static-analysis` には、間違えた4つを防ぐ内容だけを書く。スキルなしでできたことは、書かない。

<picture>
  <source media="(max-width: 600px)" srcset="img/what-to-write-narrow.png 2x">
  <img src="img/what-to-write.png" alt="スキルなしでの結果と、スキルに書いたことの対応。プロジェクトの解析の条件は scripts/analyze.py、ログの長さの上限は references/battery-log.md、共用のヘッダーは SKILL.md の「間違えやすい点」の節、逸脱の記録は references/deviation.md に書く。スキルなしでできた、不具合の修正、メーカー提供のコード、修正した後の解析は書かない">
</picture>

スキルとプロジェクトの全体は、[sample/battery-monitor/](https://github.com/plug-voice/document/tree/main/skill-best-practices-study/sample/battery-monitor)で公開している。

## 1.4 会話からの作成

AI の間違いを作業中に直したときは、その会話をもとに、スキルの作成を AI に依頼できる[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/from-session-narrow.png 2x">
  <img src="img/from-session.png" alt="会話からスキルを作成する流れ。1つのセッションの中で、①スキルなしで作業し、「ログは、検査装置の都合で16バイト以内にして。」「ヘッダーは、ほかの製品も使うので変えないで。」のように、間違いをその場で直してもらう。②作業が終わったら、「この作業で伝えた決まりをもとに、スキルを作成して。」と依頼する。伝えた決まりが書かれた SKILL.md が作成される。③人が確認し、不要な説明を消す">
</picture>

作業の前に依頼すると、AI はプロジェクトの決まりを知らないので、一般的な手順だけのスキルになりやすい[^4]。

<div class="supplement" markdown>

87の作業で調べた研究では、人が用意したスキルを使うと、合格率が平均で16.6ポイント上がった。AI が作業の前に作成したスキルでは、スキルなしより8.1〜11.5ポイント下がった[^5]。

</div>

<div class="key-message" markdown>

スキルには、スキルなしで依頼したときに **AI が間違えたこと**だけを書く。間違いは、最初の依頼の結果と、作業中に人が直した会話から見つける。

</div>

[^1]: [スキル作成のベストプラクティス（Claude Platform Docs）](https://platform.claude.com/docs/ja/agents-and-tools/agent-skills/best-practices)の「最初に評価を構築する」
[^2]: 2026年12月に、Claude Code で3回実行した結果。3回とも、同じ4つを間違えた
[^3]: [スキル作成のベストプラクティス（Claude Platform Docs）](https://platform.claude.com/docs/ja/agents-and-tools/agent-skills/best-practices)の「Claude と反復的にスキルを開発する」、[Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^4]: [Best practices for skill creators（Agent Skills）](https://agentskills.io/skill-creation/best-practices)
[^5]: [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks（arXiv）](https://arxiv.org/html/2602.12670v4)。人が用意したスキルの値は18の構成の平均、AI が作成したスキルの値は3つの構成の結果
