# 5. Microsoft

Microsoft の .NET の開発チームは、AI エージェントが作成した変更の品質を取り消しの割合で確かめ、これまでの基準を変えていない。

## 5.1 品質指標

.NET のランタイムの開発チームは、AI エージェントが作成した変更の品質を、マージした後に取り消した変更の割合で測った[^1]。取り消しは、マージした変更を元に戻すことである。

<picture>
  <source media="(max-width: 600px)" srcset="img/revert-narrow.png 2x">
  <img src="img/revert.png" alt="変更を作成し、レビューを経てマージした後に、問題が見つかると取り消す。取り消しの割合は、取り消した変更の件数を、マージした変更の件数で割る">
</picture>

## 5.2 基準

比べた相手は、同じ期間に同じリポジトリでマージした、AI エージェント以外の変更である[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/revert-rate-narrow.png 2x">
  <img src="img/revert-rate.png" alt="マージした変更のうち取り消した変更の割合は、AI エージェントが作成した変更が 0.6%（535件のうち3件）、それ以外の変更が 0.8%（4,251件のうち33件）">
</picture>

## 5.3 判定

チームは、2つの割合の差に統計的な意味はなく、危険な兆候はないと判断した[^1]。そのうえで、AI エージェントの変更にも、これまでと同じ基準で人のレビューを続けている[^1]。

<div class="supplement" markdown>

記事は「Our standards have not and will not change.」と述べている。AI エージェントが作成する変更が、人のレビューできる量を超えたときの選択肢のうち、品質を下げることは受け入れられないとした[^1]。

</div>

<div class="key-message" markdown>

Microsoft の .NET の開発チームは、**同じ期間の AI エージェント以外の変更**と比べて品質を確かめ、**これまでの基準を変えていない**。

</div>

[^1]: [Ten Months with Copilot Coding Agent in dotnet/runtime（.NET Blog、2026年3月23日）](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/)。AI エージェントは、GitHub Copilot コーディングエージェント。2025年5月から2026年3月までの、dotnet/runtime リポジトリのプルリクエストを集計したもの。取り消しは、題名に「revert」を含むプルリクエストで数えている
