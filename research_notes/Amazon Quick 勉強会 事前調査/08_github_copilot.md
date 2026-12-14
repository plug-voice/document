# GitHub Copilot との使い分け（10章）の出典の確認

確認日：2026年12月14日。どのページも公表日の記載がないので、確認日の時点の内容を記録する。

## GitHub Copilot

### About GitHub Copilot（GitHub Docs）

- URL：https://docs.github.com/en/copilot/get-started/about-github-copilot （`what-is-github-copilot` から転送される）
- 日本語のページ：https://docs.github.com/ja/copilot/get-started/about-github-copilot （題名「GitHub Copilotについて」。英語のページと同じ構成）
- 原文：
    - "GitHub Copilot is an AI assistant that helps you write, understand, and ship software. It suggests code as you type, answers questions about a codebase, reviews your changes, and works on tasks you assign it."
    - "Because Copilot is built into GitHub, it works within the development workflow you already use: Your code and its history. The issues and pull requests you already use to track work. The automations you run in your repository."
    - "Agentic. You describe a goal, and Copilot can work through multiple steps. It researches a repository, proposes a plan, edits files, reviews pull requests, runs tools, and prepares tasks for your review."

### GitHub Copilot on GitHub.com and GitHub Mobile（GitHub Docs）

- URL：https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github （`concepts/agents/cloud-agent/about-cloud-agent` から転送される。日本語のページの題名「GitHub.com および GitHub Mobile でのGitHub Copilot」）
- 原文：
    - "Chat can explain unfamiliar code, suggest fixes, generate tests, or compare approaches."
    - "Copilot can research a repository, plan changes, and implement them in the background. It can edit files and run tests and linters in a cloud development environment, rather than your local IDE."
- 10.3 の場面（コードの調査、実装、テスト、コードレビュー）は、このページと「About GitHub Copilot」による

### Agent skills（GitHub Docs）

- URL：https://docs.github.com/en/copilot/concepts/customizations/agent-skills （日本語のページの題名「エージェントのスキル」）
- 原文：
    - "Agent skills are folders of instructions, scripts, and resources that Copilot can load when relevant to improve its performance in specialized tasks."
    - "Project skills, stored in your repository (`.github/skills`, `.claude/skills`, or `.agents/skills`)" "Personal skills, stored in your home directory and shared across projects (`~/.copilot/skills` or `~/.agents/skills`)"

### Custom agents（GitHub Docs）

- URL：https://docs.github.com/en/copilot/concepts/customizations/custom-agents （日本語のページの題名「カスタム エージェント」）
- 原文：
    - "Custom agents are specialized versions of the Copilot agent that you tailor to particular tasks and workflows."
    - "An agent profile is a Markdown file with YAML frontmatter."
    - "Profiles can be shared at repository, organization, and enterprise levels. Copilot CLI also supports personal profiles."

## AWS Quick

### What is AWS Quick on desktop?（AWS Quick User Guide）

- URL：https://docs.aws.amazon.com/quick/latest/userguide/what-is-desktop.html
- 原文："AWS Quick runs in the cloud. ... What the desktop application adds is access to your machine: the files in the folders you grant, browser automation in your own browser, local code execution, and MCP servers and coding agents you configure locally."
- ブラウザ版では、PC にあるリポジトリのファイルの編集も、PC でのビルドやテストの実行もできないことがわかる

### Connectors（AWS Quick User Guide）

- URL：https://docs.aws.amazon.com/quick/latest/userguide/integrations-connectors.html
- 原文："Coding agents, such as Kiro and Claude Code, run on your own machine so you can delegate development work to them from chat. Coding agents are a capability of the AWS Quick desktop application."
- デスクトップ版の機能で、社内では制限されているので、資料には書いていない

### Microsoft Teams integration（AWS Quick User Guide）

- URL：https://docs.aws.amazon.com/quick/latest/userguide/microsoft-teams-integration.html
- 原文（アクションの表）："Meetings | List Meeting Transcripts | View transcripts from meetings."
- 10.2 の「会議の後」の場面は、この記述による

### Ask questions, explore data, and get insights with chat in AWS Quick（AWS Quick User Guide）

- URL：https://docs.aws.amazon.com/quick/latest/userguide/using-quick-chat.html
- 原文："In the desktop app, you can use coding agents such as Kiro or Claude to accomplish coding tasks directly inside a conversation. Local code execution in the desktop app runs in an isolated sandbox that blocks common coding commands, so you delegate those tasks to a coding agent."

### Word の拡張機能（10.4 の例）

- URL：https://docs.aws.amazon.com/quick/latest/userguide/word-extension-guide.html
- 原文："Review and redline against your rules: Ask Quick to review your document against your criteria, policies, or reference documents. Suggestions appear in Word's track changes and comments, so you decide what gets accepted."

## 資料に書いたことと書かなかったこと

- 10章は、依頼者の指摘で、業務の場面ごとの使い分けに書き直した。最初の版に書いた、扱う情報の違い、ブラウザ版でできないこと、スキルとエージェントの違いは消した
- スキルとカスタムエージェントのページ、デスクトップ版のページは、書き直した後の資料では引用していない
- GitHub のコネクタ（公式ガイドの対応表にある）は書いていない。社内で使えるコネクタは SharePoint、Outlook、Teams だけ
- GitHub Copilot と AWS Quick のスキルの互換性は書いていない。どちらも `SKILL.md` のフォルダだが、AWS Quick の公式ガイドに書式の記述がなく、確かめられていない
- AWS Quick と GitHub Copilot を直接比べた一次情報は見つかっていない。場面の分け方は、両方の公式ドキュメントの記述から導いた
