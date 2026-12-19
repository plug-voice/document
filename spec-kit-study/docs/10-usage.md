# 10. 使いどころ

Spec Kit では、人が確認する文書が多いので、使うかどうかは、変更の大きさで決める。

## 10.1 文書の量

例の機能追加では、496行のソースコードに対して、9ファイル、840行の文書が作成された。

<picture>
  <source media="(max-width: 600px)" srcset="img/volume-narrow.png 2x">
  <img src="img/volume.png" alt="例の機能追加で、作成・変更された行数。文書（Markdown、9ファイル）は840行、ソースコード（src/）は496行、テストコード（tests/）は926行">
</picture>

人は、コードに加えて、この文書を、コマンドごとに確認する。

<div class="supplement" markdown>

Thoughtworks は、Spec Kit を試したチームから、Markdown の出力が冗長で、認知負荷が高まったという報告があったと述べている[^1]。

</div>

## 10.2 向く変更

Spec Kit は、仕様を実装の前に決めておきたい規模の機能追加に向き、小さな修正には向かない。

<picture>
  <source media="(max-width: 600px)" srcset="img/fit-narrow.png 2x">
  <img src="img/fit.png" alt="向かない変更は、1つのファイルで済む小さな修正と、バグ修正。向く変更は、複数のファイルにまたがる機能追加、プロトコル仕様書など外部の仕様に基づく機能、異常時の振る舞いを実装の前に決めたい機能">
</picture>

小さな修正でも、5つのコマンドを実行し、そのたびに文書を確認することになる。バグ修正には、公式ドキュメントが、この流れとは別の手順を案内している[^2]。

例では、応答がないと判断するまでの待ち時間や、切断の後に再接続するかどうかなど、異常時の振る舞いを、実装の前に7点決めた。

最初は、単独でレビューできる範囲の機能追加で試す[^3]。

<div class="key-message" markdown>

Spec Kit は、仕様を実装の前に決めておきたい規模の**機能追加**に使う。確認する文書が多いので、**小さな修正**には使わない。

</div>

[^1]: [GitHub Spec Kit（Thoughtworks Technology Radar、2026年4月15日）](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit)
[^2]: [Spec-Driven Development Quickstart（Spec Kit Documentation）](https://github.github.io/spec-kit/quickstart.html)
[^3]: [How to adopt Spec Kit in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/existing-projects.html)
