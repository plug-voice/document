# 4. コンテキストの管理

会話が長くなるほど料金は増え、精度は下がるので、コンテキストウィンドウに入れる履歴は、今の作業に必要なものに絞る。

## 4.1 セッション

セッションは、AI ツールで作業するときの単位で、会話の履歴はセッションごとに分かれている[^1]。新しいセッションのコンテキストウィンドウには、前のセッションの履歴は入らない。

<picture>
  <source media="(max-width: 600px)" srcset="img/session-switch-narrow.png 2x">
  <img src="img/session-switch.png" alt="セッション1（受信フィルタの追加）のコンテキストウィンドウは、調査、実装、テストの履歴でほぼ埋まっている。別の作業に移るので、新しいセッションを始める。セッション2（ビルドスクリプトの修正）のコンテキストウィンドウには、セッション1の履歴は入らず、指示、ツールの定義、プロンプトのほかは空いている">
</picture>

セッションを続けるか、新しく始めるかは、これまでの履歴が今の作業に必要かどうかで決める[^2]。

| セッション | 場面 |
| --- | --- |
| 続ける | 複数の段階がある1つの作業を進めている<br>同じ問題に繰り返し取り組んでいる<br>コードベースを調べながら、理解を深めている |
| 新しく始める | 関係のない作業に移る<br>作業が誤った方向に進み、最初からやり直したい |

新しいセッションは、Copilot CLI でも VS Code のチャットでも、`/clear` で始める[^3]。

## 4.2 圧縮

圧縮は、会話の履歴を要約に置き換えて、コンテキストウィンドウに空きを作る機能である[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/compaction-narrow.png 2x">
  <img src="img/compaction.png" alt="圧縮の前は、メッセージ（プロンプト、回答、ツールの実行結果）がコンテキストウィンドウの大半を占めている。/compact か自動の圧縮で、メッセージは履歴の要約に置き換わり、空きが増える。要約には、細部が含まれないことがある">
</picture>

圧縮は、使用量が上限に近づくと自動で行われるほか、`/compact` で任意のタイミングに実行できる。同じ作業の次の段階に入る前に実行すると、空きを確保してから続けられる。

圧縮した履歴は元に戻せないので、圧縮を繰り返して重要な内容が失われたときは、新しいセッションを始める。

## 4.3 サブエージェント

作業の一部は、サブエージェントという別の AI エージェントに任せられる。サブエージェントは、メインの会話とは別のコンテキストウィンドウを持つ[^4]。作業を複数のサブエージェントに分けると、作業ごとの履歴は別々のコンテキストウィンドウに入るので、1つのコンテキストウィンドウには収まらない量の情報を扱える[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/subagent-narrow.png 2x">
  <img src="img/subagent.png" alt="受信処理、送信処理、割り込み処理の3つの調査を進める場合の比較。1つのコンテキストウィンドウで進めると、3つの調査の履歴がすべてメインのコンテキストウィンドウに入り、空きがほとんど残らない。サブエージェントに分けると、3つの調査の履歴は、サブエージェント1、2、3のコンテキストウィンドウに1つずつ入る。メインは作業を依頼し、サブエージェントは結果だけを返すので、メインのコンテキストウィンドウには3つの結果だけが入り、空きが残る">
</picture>

互いに依存しない作業は、サブエージェントで並行して進められる[^6]。サブエージェントを使うには、プロンプトで「受信処理、送信処理、割り込み処理を、サブエージェントで調査して」のように依頼する。サブエージェントもトークンを消費するので、全体の料金が減るとは限らない[^6]。

<div class="key-message" markdown>

セッションは、履歴が今の作業に**必要**なら続け、**不要**なら新しく始める。長い作業は**圧縮**で空きを作り、分けられる作業は**サブエージェント**に任せる。

</div>

[^1]: [Understand AI agents（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/concepts/agents)
[^2]: [GitHub Copilotのコンテキストの管理（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/context-management)
[^3]: [GITHUB COPILOT CLI コマンド リファレンス（GitHub Docs）](https://docs.github.com/ja/copilot/reference/copilot-cli-reference/cli-command-reference) ／ [Manage agent sessions in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions)
[^4]: [GitHub Copilotのコンテキストの管理（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/context-management) ／ [Create custom subagents（Claude Code Docs）](https://code.claude.com/docs/en/sub-agents)
[^5]: [Effective context engineering for AI agents（Anthropic、2025年9月29日）](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)。サブエージェントを、コンテキストの制約に対処する方法の1つとしている
[^6]: [Use subagents in Visual Studio Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/subagents)
