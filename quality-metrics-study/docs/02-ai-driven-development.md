# 2. AI 駆動開発の概要

AI 駆動開発では、AI エージェントがコードの作成、レビュー、試験を自律的に進め、変更の量が急速に増える。

## 2.1 AI 駆動開発

AI 駆動開発は、AI エージェントが開発作業の主体になり、人が監督する進め方である[^1]。AI エージェントは、作業の結果をプルリクエストなどにまとめて提出し、人が確認して取り込みを承認する。以降、このようにまとめて提出するコードの差分を「変更」と呼ぶ。

<picture>
  <source media="(max-width: 600px)" srcset="img/ai-driven-narrow.png 2x">
  <img src="img/ai-driven.png" alt="これまでは、作成、レビュー、試験、承認のすべてを人が行っていた。AI 駆動開発では、作成、レビュー、試験を AI エージェントが行い、承認だけを人が行う">
</picture>

## 2.2 コードの量

AI 駆動開発に移行した企業では、AI が作成するコードと変更が急速に増えている。

| 企業 | 実例 |
| --- | --- |
| Google | 新しいコードの **75%** を AI が生成している[^2] |
| Uber | プルリクエストの **70% 超**を AI エージェントが作成している[^3] |
| Anthropic | Claude Code と Claude アプリのプルリクエストが、約 **45日ごとに倍増**した[^4] |

<div class="key-message" markdown>

AI 駆動開発では、コードの作成、レビュー、試験の主体が AI エージェントになり、**変更の量が急速に増える**。

</div>

[^1]: [awslabs/aidlc-workflows（GitHub）](https://github.com/awslabs/aidlc-workflows) ／ [AI 駆動開発ライフサイクル：ソフトウェアエンジニアリングの再構築（AWS ブログ、2025年8月）](https://aws.amazon.com/jp/blogs/news/ai-driven-development-life-cycle/)
[^2]: [Sundar Pichai shares news from Google Cloud Next 2026（Google、2026年4月22日）](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/)。Google の CEO の発言。AI が生成し、エンジニアが承認したコードの割合で、前年の秋は 50% だった
[^3]: [Running a Software Factory Efficiently at Uber Scale（Uber、2026年8月27日）](https://www.uber.com/jp/en/blog/efficient-software-factory/)。手元か、クラウドの AI エージェントによるプルリクエストの割合
[^4]: [Our PRs doubled every 45 days. Here's how code review kept up.（claude.dev Blog、2026年12月8日）](https://claude.dev/blog/our-prs-doubled-every-45-days/)。1週間にマージしたプルリクエストは、2026年6月から11月の23週で12倍超に増えた
