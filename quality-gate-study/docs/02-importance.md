# 2. 品質ゲートの重要性

AI の導入で実装は大幅に短くなるが、デバッグを人のレビューに頼るかぎり、開発全体はそれほど短くならない。

## 2.1 実装とデバッグ

開発の時間を、実装と、誤りを見つけて修正するデバッグに分けると、AI の導入で短くなるのは実装だけである。

<picture>
  <source media="(max-width: 600px)" srcset="img/time-bars-narrow.png 2x">
  <img src="img/time-bars.png" alt="これまでの開発の時間は、実装とデバッグからなる。AI の導入後は、実装が大幅に短くなるが、デバッグの長さは変わらず、全体はそれほど短くならない">
</picture>

<div class="supplement" markdown>

- Sonar が2026年11月に公表した調査では、コードの作成よりもレビューに多くの時間を使う人は、AI の導入前の 18% から **53%** に増えた[^1]
- 2026年7〜8月の調査では、開発部門の責任者 300人の **79%** が、AI が書くコードが増えても、リリースは速くなっていないと答えた[^2]

</div>

## 2.2 人のレビューの限界

デバッグが短くならないのは、誤りを見つける作業が、人のレビューに残るからである。AI エージェントがプルリクエストを作成する速さは、人がレビューする速さを大きく上回る[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/review-bottleneck-narrow.png 2x">
  <img src="img/review-bottleneck.png" alt="これまでは、人が実装したプルリクエストを、人がレビューしていた。AI 駆動開発では、AI エージェントが実装したプルリクエストが、人のレビューを待ってたまる">
</picture>

増えた生成物を人のレビューだけで確認しようとすると、速さと品質のどちらかを失う。

| レビューの進め方 | 結果 |
| --- | --- |
| すべてのプルリクエストを丁寧に読む | レビュー待ちが延びる |
| 短い時間で済ませる | 誤りを見逃す |

<div class="supplement" markdown>

- DX が2026年12月に公表した集計では、最初のレビューまでの待ち時間は、AI が書いたコードの割合が 80% 以上の組織で **82分**、20〜40% の組織で 40分だった[^3]
- Sonar の調査では、AI が生成したコードをコミットの前に必ず確認していると答えた人は **39%** で、前年の 48% から減った[^1]

</div>

<div class="key-message" markdown>

AI 駆動開発では、**人がレビューする前に、生成物を自動で判定する仕組み**が必要になる[^3]。

</div>

[^1]: [Sonar Survey: AI Makes Code Abundant, but Code Confidence Remains Scarce（Sonar、2026年11月12日）](https://www.sonarsource.com/company/press-releases/sonar-releases-2027-developer-survey-report/) ／ [AI hit 65% of committed code a year early. Do we know what's in the box?（Sonar）](https://www.sonarsource.com/blog/state-of-code-developer-survey-report-2027/)。開発者とエンジニアリングマネージャー 1,026人が回答した。39% は「完全に同意する」と答えた割合。Sonar は、コードの検証ツールを提供している
[^2]: [Research report: Overcoming the limitations of coding agents in complex software systems（Undo）](https://undo.io/research-report-limitations-coding-agents-complex-software)。売上高 2億5,000万ドル以上の組織の、開発部門の責任者 300人が回答した。Undo は、デバッグのツールを提供している
[^3]: [Code review is the new bottleneck in AI-assisted engineering（DX、2026年12月9日）](https://getdx.com/blog/code-review-bottleneck/)。500 以上の開発組織のデータを集計した結果で、待ち時間は中央値。同じ四半期の組織どうしを比べたもので、1つの組織での変化を追ったものではない。DX は、開発組織の生産性を計測するサービスを提供している。この記事は、レビューの前に実行する自動の検証と、AI によるレビューを、次に投資すべき対象に挙げている
