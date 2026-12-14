# 9. 事例の比較

事例では、過去のプロジェクトの実績の代わりに、AI の成果物と同じ指標で測った値が基準になり、数値は判定の材料として使われている。

## 9.1 品質指標

品質指標は、成果物の検査で見つけた件数だけでなく、AI に渡す入力、AI の処理、取り込んだ後の結果からも取っている。

<picture>
  <source media="(max-width: 600px)" srcset="img/measure-point-narrow.png 2x">
  <img src="img/measure-point.png" alt="開発の流れを、入力、AI の処理、成果物の検査、取り込んだ後に分けたとき、入力と AI の処理を測るのは NTT データ。成果物の検査で測るのは、ゾーン分析、AUMOVIO、セゾンテクノロジー、NTT データ。取り込んだ後の取り消しや障害を測るのは、Microsoft と Anthropic">
</picture>

## 9.2 基準

数値の基準を示した4社は、基準を、過去のプロジェクトの実績ではなく、AI の成果物と同じ指標で測った別の対象から作っている。

<picture>
  <source media="(max-width: 600px)" srcset="img/baseline-source-narrow.png 2x">
  <img src="img/baseline-source.png" alt="ゾーン分析の基準は、過去のプロジェクトの実績。AUMOVIO は人が書いた量産コード、Microsoft は同じ期間のそれ以外の変更、Anthropic は自社の以前の値、NTT データは正常なケースの分布を基準にする">
</picture>

## 9.3 判定

どの事例でも、数値は判定の材料で、数値だけで合否を決めてはいない。

| 事例 | 数値の役割 |
| --- | --- |
| ゾーン分析 | 工程移行の判断材料 |
| AUMOVIO | commit の前のふるい分け |
| Microsoft | 危険な兆候がないことの確認 |
| Anthropic | 品質の低下の検知 |
| セゾンテクノロジー | 検査で見つけた問題の件数の把握 |
| NTT データ | 是正が必要な成果物の抽出 |

<div class="key-message" markdown>

各社は、過去の実績の代わりに**同じ指標で測った比較の対象**を基準にし、数値を**判定の材料**として使っている。

</div>
