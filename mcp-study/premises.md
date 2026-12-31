# MCP 勉強会資料の前提

- 作成のスキル study-material の eval で作成した資料を、依頼者の指示でリポジトリに入れた。入れる前に、出典を原文で確認し、画面を撮影して本文を直した
- 目的は、開発者が MCP の仕組みを理解し、GitHub Copilot に MCP サーバーを接続できるようになること
- 読む人は、組み込み機器のソフトウェア開発者。MCP を使ったことがない
- 章の構成：1章＝MCP とは、2章＝仕組み、3章＝Copilot への接続
- 各章の役割：1章＝MCP は、AI アプリケーションが外部のシステムのツールを呼び出すための共通規格。2章＝AI は、クライアントを介してツールを呼び出す。ツールを使えるようにするには、サーバーの起動コマンドか URL をクライアントに設定する。3章＝起動コマンドか URL を設定するだけで接続でき、設定ファイルは VS Code と Copilot CLI で共有できる
- 例は、Web ページを取得する fetch サーバー（`uvx mcp-server-fetch`）で通す。見本のプロジェクトは `spi-flash-driver`
- 設定ファイルは、VS Code Docs の MCP configuration reference に合わせて、プロジェクトのルートの `.mcp.json`（キーは `mcpServers`）で書く。GitHub Docs の VS Code 向けのページは `.vscode/mcp.json`（キーは `servers`）のままだが、VS Code Docs は新しく作成しないよう述べ、Copilot CLI は読み込まない
- MCP の仕様は 2026-07-28 版。脚注の URL も、この版のページにする
- 3章の画面は、ブラウザ版の VS Code 1.150 と Copilot CLI 1.0.124 で撮影したもの。Copilot にサインインしていないので、サーバーを起動してツールを呼び出す画面はない（VS Code は、サインインしないと MCP サーバーを起動できない）。`uvx mcp-server-fetch` が単体で起動することは確認した
- 図は Mermaid で書いた（スキルの手順による）。ほかの資料のような SVG の元データはない
- 調査の記録は `research_notes/MCP 勉強会 事前調査/`
