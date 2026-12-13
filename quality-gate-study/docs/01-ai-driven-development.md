# 1. AI 駆動開発の概要

AI 駆動開発では、AI エージェントが実装を自律的に進めるので、生成物の量が急増する。

## 1.1 AI 駆動開発

AI 駆動開発は、AI エージェントが開発作業の主体になり、人が監督する進め方である[^1]。

| | これまで | AI 駆動開発 |
| --- | --- | --- |
| 作業の主体 | **人** | **AI エージェント** |
| AI の役割 | コード補完や質問への回答で補助する | 計画から実装、検証までを自律的に進める |
| 人の役割 | 設計、実装、テストを行う | 方針を決め、工程の節目で AI の生成物を確認して承認する |

## 1.2 プルリクエスト

プルリクエストは、ブランチの変更をマージする前に、GitHub 上でレビューを受ける機能である[^2]。AI エージェントは、ブランチで実装を進め、プルリクエストを作成する[^3]。人は、プルリクエストで生成物を確認し、承認する。

<picture>
  <source media="(max-width: 600px)" srcset="img/pr-position-narrow.png 2x">
  <img src="img/pr-position.png" alt="AI エージェントが、プルリクエストを作成する。人が、プルリクエストで生成物を確認して承認すると、変更が main ブランチにマージされる">
</picture>

## 1.3 生成物の量

AI エージェントが作成するプルリクエストは、急速に増えている。

| 対象 | 作成された件数 |
| --- | --- |
| GitHub 全体 | 2026年3月から9月の半年で**約6倍**に増え、プルリクエスト全体の 40% 超になった[^4] |
| Anthropic | **約45日ごとに2倍**に増えた[^5] |

<div class="key-message" markdown>

人の作業は、実装から、**大量の生成物の確認と承認**に変わる。

</div>

[^1]: [AI-DLC Workflows（awslabs）](https://github.com/awslabs/aidlc-workflows) ／ [AI 駆動開発ライフサイクル：ソフトウェアエンジニアリングの再構築（AWS ブログ、2025年8月）](https://aws.amazon.com/jp/blogs/news/ai-driven-development-life-cycle/)
[^2]: [Pull Request（GitHub Docs）](https://docs.github.com/ja/pull-requests/reference/pull-requests)
[^3]: [スケジュールタスクで作業を自動化する（Claude Code Docs）](https://code.claude.com/docs/ja/routines) ／ [GitHub.com および GitHub Mobile でのGitHub Copilot（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/copilot-surfaces/copilot-on-github)。Claude Code も GitHub Copilot も、変更用のブランチで作業し、プルリクエストを作成する
[^4]: [Octoverse: Commits, pushes, reach new highs in 2026 as developers build with agents（The GitHub Blog、2026年10月28日）](https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)。AI エージェントが最初の版を作成したプルリクエストの件数で、2026年9月は 1億1,000万件
[^5]: [Our PRs doubled every 45 days. Here's how code review kept up.（claude.dev Blog、2026年12月8日）](https://claude.dev/blog/our-prs-doubled-every-45-days/)。Claude Code と Claude アプリの開発でのプルリクエスト。変更は、人の依頼を受けて、AI エージェントの Claude が書く
