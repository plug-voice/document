# 3. 導入

Spec Kit は、既存のプロジェクトに、コードを変更せずに導入できる。

## 3.1 例のプロジェクト

この資料では、電力計の計測値を収集するゲートウェイのファームウェア `meter-gateway` に、電力計と通信する Modbus TCP クライアントを追加する。

<picture>
  <source media="(max-width: 600px)" srcset="img/example-narrow.png 2x">
  <img src="img/example.png" alt="ゲートウェイ（meter-gateway）は、アプリケーション、追加する機能である Modbus TCP クライアント、既存のコードである TCP の抽象層（tcp_port.h）で構成される。ゲートウェイは、Modbus TCP サーバーである電力計 EM-300 に要求を送り、応答を受け取る。EM-300 の通信仕様書 em300-modbus-tcp.md が、機能追加のインプットになる">
</picture>

4章以降の文書とコードは、このプロジェクトで Spec Kit を実際に実行して作成したもので、全体を[リポジトリ](https://github.com/plug-voice/document/tree/main/spec-kit-study/sample/meter-gateway)で公開している[^1]。

## 3.2 インストールと初期化

specify CLI をインストールし、プロジェクトのルートで初期化する[^2]。インストールには、Python 3.11 以上と uv が必要である。Windows で PowerShell のスクリプトを選ぶときは、PowerShell 7 以上も必要である。

```sh
uv tool install specify-cli
cd meter-gateway
specify init --here --force --integration copilot
```

初期化すると、コマンドが、作業の手順を書いたファイルであるスキルとして追加される。

<picture>
  <source media="(max-width: 600px)" srcset="img/init-tree-narrow.png 2x">
  <img src="img/init-tree.png" alt="初期化すると、meter-gateway に、.github/skills/（speckit-constitution、speckit-specify など、コマンドに当たる AI エージェントのスキル9個）と、.specify/（memory/constitution.md、templates/、scripts/。constitution.md はひな形の状態）が追加される。docs/、src/、tests/、Makefile、README.md などの既存のファイルは変更されない">
</picture>

初期化の前に、作業中の変更をコミットしておくと、追加されたファイルを差分で確認できる[^3]。

## 3.3 コマンドの呼び出し

コマンドは、GitHub Copilot のチャットの入力欄に `/speckit-specify` のように入力して呼び出し、続けて依頼の内容を書く[^4]。

![VS Code の画面。Explorer の meter-gateway の .github/skills に、speckit-analyze から speckit-tasks までの9つのフォルダがある。Chat の入力欄に「/speckit」と入力すると、/speckit-analyze、/speckit-checklist、/speckit-clarify、/speckit-constitution、/speckit-converge、/speckit-implement、/speckit-plan、/speckit-specify、/speckit-tasks の9つが候補に表示される](img/vscode-skills.png){ width="1100" }

GitHub Copilot CLI でも、同じ名前で呼び出せる[^5]。

<div class="key-message" markdown>

初期化すると、既存のファイルを変更せずに、コマンドが**スキル**として追加される。VS Code でも GitHub Copilot CLI でも、チャットから `/speckit-specify` のように呼び出す。

</div>

[^1]: 電力計 EM-300 と、その通信仕様書は、この資料のために作成した架空のものである。コマンドの実行には Claude Code を使った。コマンドの内容は、GitHub Copilot 用に追加されるスキルと同じである
[^2]: [Installation Guide（Spec Kit Documentation）](https://github.github.io/spec-kit/installation.html)
[^3]: [How to adopt Spec Kit in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/existing-projects.html)
[^4]: [GitHub Copilot（Spec Kit Documentation）](https://github.github.io/spec-kit/integrations/copilot.html) ／ [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^5]: [GitHub Copilot CLI のスキルを追加する（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
