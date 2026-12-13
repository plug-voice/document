# 1. 全体像

GitHub Copilot の動作は、決まった場所に置いたファイルで変えられる[^1]。このファイルをカスタマイズファイルと呼ぶ。カスタマイズファイルの役割は、使われるタイミングで分かれる。

| ファイル | 種類 | 使われるタイミング |
| --- | --- | --- |
| `copilot-instructions.md` | カスタム指示（[2章](02-instructions.md)） | 常に[^2] |
| `AGENTS.md` | カスタム指示（[2章](02-instructions.md)） | 常に[^2] |
| `*.instructions.md` | カスタム指示（[2章](02-instructions.md)） | 対象に指定したファイルを Copilot が扱うとき[^2] |
| `SKILL.md` | スキル（[3章](03-skills.md)） | 依頼がスキルの説明に合ったとき、または人が指定したとき[^3] |
| `*.prompt.md` | プロンプトファイル（[3章](03-skills.md)） | 人が指定したとき[^4] |
| `*.agent.md` | カスタムエージェント（[4章](04-agents.md)） | 人が選んだとき、または Copilot が作業を任せたとき[^3] |
| `REVIEW.md` | カスタム指示（[5章](05-code-review.md)） | GitHub のプルリクエストを、レビュー担当者の Copilot がレビューするとき[^5] |
| `.github/hooks/*.json` | フック（[6章](06-hooks-mcp.md)） | 設定したイベントが起きたとき[^3] |
| `.mcp.json` | MCP の設定（[6章](06-hooks-mcp.md)） | Copilot が外部のツールを使うとき[^3] |

## 1.1 コンテキストウィンドウ

AI が1回の依頼で処理できる情報の量には上限があり、この上限をコンテキストウィンドウと呼ぶ[^6]。読み込まれたカスタマイズファイルの内容は、コンテキストウィンドウを占める[^7]。

内容を、使われるタイミングの違うカスタマイズファイルに分けて書くと、依頼に必要な内容だけがコンテキストウィンドウに入る。

<picture>
  <source media="(max-width: 600px)" srcset="img/context-compare-narrow.png 2x">
  <img src="img/context-compare.png" alt="依頼「tests/test_pwm.c にテストを追加して」に対するコンテキストウィンドウの比較。すべてを copilot-instructions.md に書いた場合は、プロンプトと、ビルドとテストの方法、テストコードの決まり、リリースノートの手順、レビューの観点がすべて入り、リリースノートの手順とレビューの観点は依頼に関係ない。ファイルを分けた場合は、プロンプトと、copilot-instructions.md のビルドとテストの方法、tests.instructions.md のテストコードの決まり、release-notes スキルの name と description が入り、SKILL.md の本文と REVIEW.md は読み込まれない">
</picture>

## 1.2 置き場所

カスタマイズファイルを使える範囲は、置き場所で決まる[^7][^8]。

<picture>
  <source media="(max-width: 600px)" srcset="img/file-locations-narrow.png 2x">
  <img src="img/file-locations.png" alt="カスタマイズファイルの置き場所。プロジェクトのフォルダ motor-control/ に置いたファイルは、プロジェクトの全員が使える。.github/ に copilot-instructions.md、instructions/tests.instructions.md、skills/release-notes/SKILL.md、agents/investigator.agent.md、hooks/format.json を置き、ルートに AGENTS.md、REVIEW.md、.mcp.json を置く。ホームディレクトリの ~/.copilot/ に置いたファイルは、自分だけが、すべてのプロジェクトで使える。copilot-instructions.md、instructions/、skills/、agents/、hooks/、mcp-config.json を置く">
</picture>

[^1]: [Copilot カスタマイズのチートシート（GitHub Docs）](https://docs.github.com/ja/copilot/reference/customization-cheat-sheet)
[^2]: [GitHub Copilotのカスタム手順（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/custom-instructions)
[^3]: [Customize agents for your workflow（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/overview)
[^4]: [Use prompt files in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/prompt-files)
[^5]: [GitHub Copilotを使ったコードレビュー（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/use-copilot-agents/use-code-review)
[^6]: [Understand context in AI agents（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/concepts/context)
[^7]: [Understand agent customization（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/concepts/customization)
[^8]: 置き場所の出典。カスタム指示：[カスタム指示の追加 GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions) ／ スキル：[エージェントのスキル（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/agent-skills) ／ カスタムエージェント：[Custom agent file reference（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) ／ フック：[GitHub Copilot 用のフック（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/hooks) ／ MCP の設定：[MCP configuration reference（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
