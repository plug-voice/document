# 2. AI 駆動開発の概要

AI 駆動開発では、AI エージェントが各工程の成果物の作成、レビュー、試験を行い、人は監督する。

## 2.1 AI 駆動開発

AI 駆動開発は、AI エージェントが開発作業の主体になり、人が監督する進め方である[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/ai-driven-narrow.png 2x">
  <img src="img/ai-driven.png" alt="これまでは、作成、レビュー、試験、承認のすべてを人が行っていた。AI 駆動開発では、作成、レビュー、試験を AI エージェントが行い、承認だけを人が行う">
</picture>

## 2.2 工程と成果物

AI 駆動開発は、工程を分けて進める開発にも使われ始めている。

<picture>
  <source media="(max-width: 600px)" srcset="img/phase-work-narrow.png 2x">
  <img src="img/phase-work.png" alt="設計では設計書、実装ではコード、試験では試験項目を、AI エージェントが作成し、レビューや試験を行う。各工程の終わりに、人が承認する">
</picture>

| 企業 | 実例 |
| --- | --- |
| NTT データ | 公共分野の案件で、ウォーターフォールの進め方のまま、要件定義からリリースまでの全工程に AI エージェントを使った[^2] |
| SCSK | 開発と保守の全工程を対象にした「AI 駆動開発ワークフロー」の導入を、2026年10月に始めた[^3] |
| NEC | グループ会社の AI ネイティブファクトリーが、要件定義からテストまでを AI 主体で進める開発の確立を目指している[^4] |

<div class="key-message" markdown>

AI 駆動開発では、工程は残っても、成果物を作成し、レビューし、試験する**作業者と作業方法**が変わる。

</div>

[^1]: [awslabs/aidlc-workflows（GitHub）](https://github.com/awslabs/aidlc-workflows) ／ [AI 駆動開発ライフサイクル：ソフトウェアエンジニアリングの再構築（AWS ブログ、2025年8月）](https://aws.amazon.com/jp/blogs/news/ai-driven-development-life-cycle/)
[^2]: [AI-Native開発で広がるSIerの可能性（NTTデータ、2026年5月28日）](https://www.nttdata.com/jp/ja/trends/data-insight/2026/0528/)。Web アプリケーションの構築案件で、2025年10月に本格的な開発を始め、2026年3月末にリリースした
[^3]: [システム開発・保守の全工程をカバーする「AI 駆動開発ワークフロー」の導入開始（SCSK、2026年11月30日）](https://www.scsk.jp/news/2026/pdf/20261130.pdf)
[^4]: [「開発の大半をAIに」NECのAIネイティブファクトリー　1人＋AIで生産性約80倍の事例（TECH+、2026年10月7日）](https://news.mynavi.jp/techplus/article/20261007-5089373/)。2026年10月5日の説明会の記事。AI ネイティブファクトリーは、NEC が2025年12月に設立したグループ会社
