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

AI エージェントに実装を任せた組織では、プルリクエストが大きく増えている。

| 組織 | 実例 |
| --- | --- |
| Anthropic | 1週間にマージしたプルリクエストが、23週で **12倍超**に増えた（3,099件 → 38,876件）[^4] |
| OpenAI | 3人のチームが、コードを1行も手で書かずに、5か月で**約1,500件**のプルリクエストをマージした[^5] |
| Microsoft | AI エージェントを導入した開発者は、導入しなかった場合より、マージしたプルリクエストが**約24%**多かった[^6] |

<div class="supplement" markdown>

GitHub 全体でも、AI エージェントが最初の版を作成したプルリクエストの割合は、2026年3月の 17% から、9月には 40% 超に増えた[^7]。

</div>

<div class="key-message" markdown>

人の作業は、実装から、**大量の生成物の確認と承認**に変わる。

</div>

[^1]: [AI-DLC Workflows（awslabs）](https://github.com/awslabs/aidlc-workflows) ／ [AI 駆動開発ライフサイクル：ソフトウェアエンジニアリングの再構築（AWS ブログ、2025年8月）](https://aws.amazon.com/jp/blogs/news/ai-driven-development-life-cycle/)
[^2]: [Pull Request（GitHub Docs）](https://docs.github.com/ja/pull-requests/reference/pull-requests)
[^3]: [スケジュールタスクで作業を自動化する（Claude Code Docs）](https://code.claude.com/docs/ja/routines) ／ [GitHub.com および GitHub Mobile でのGitHub Copilot（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/copilot-surfaces/copilot-on-github)。Claude Code も GitHub Copilot も、変更用のブランチで作業し、プルリクエストを作成する
[^4]: [Our PRs doubled every 45 days. Here's how code review kept up.（claude.dev Blog、2026年12月8日）](https://claude.dev/blog/our-prs-doubled-every-45-days/)。Claude Code と Claude アプリのリポジトリの合計で、2026年6月1日の週と11月9日の週を比べた
[^5]: [ハーネスエンジニアリング：エージェントファーストの世界における Codex の活用（OpenAI、2026年2月11日）](https://openai.com/ja-JP/index/harness-engineering/)。1人あたり、1日に 3.5件
[^6]: [Adoption and Impact of Command-Line AI Coding Agents: A Study of Microsoft's Early 2026 Rollout of Claude Code and GitHub Copilot CLI（arXiv、2026年7月1日）](https://arxiv.org/abs/2607.01418)。Microsoft の研究者が、社内の数万人の開発者を調べた。対象は Claude Code と GitHub Copilot CLI で、1人1日あたりのマージ件数を、導入しなかった場合の推定値と比べた
[^7]: [Octoverse: Commits, pushes, reach new highs in 2026 as developers build with agents（The GitHub Blog、2026年10月28日）](https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)
