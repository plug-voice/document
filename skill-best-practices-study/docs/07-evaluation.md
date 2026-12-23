# 7. 評価と改善

スキルの効果は、同じ依頼をスキルありとなしで実行し、結果を比べて評価する。

## 7.1 スキルありとなしの比較

3つ以上の依頼と、合否を判定できる確認項目を用意し、スキルありとなしの結果を比べる[^1][^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/eval-result-narrow.png 2x">
  <img src="img/eval-result.png" alt="3つの依頼を、スキルありとなしで3回ずつ実行し、確認項目を満たした回数。「静的解析の指摘を修正して。」と「battery_log.c の指摘を直して。」では、決めた条件で解析する、共用のヘッダーを変更しない、ログを16バイト以内にする、逸脱を記録する、の4項目が、スキルなしで0回、スキルありで3回。「この指摘は直さない。記録しておいて。」では、docs/deviations.md に記録するが、スキルなしでも3回、スキルありで3回。コードにコメントを書くが、スキルなしで1回、スキルありで3回">
</picture>

同じ依頼でも、AI の結果は実行のたびに変わるので、それぞれ何回か実行する[^2]。

## 7.2 評価ツール

GitHub Copilot では、GitHub Copilot Evals を使うと、依頼と確認項目を保存しておき、同じ比較を何度でも実行できる[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/evals-flow-narrow.png 2x">
  <img src="img/evals-flow.png" alt="GitHub Copilot Evals の使い方。/eval create で、依頼と確認項目を評価として保存する。/eval run で実行すると、確認項目ごとの合否がわかる。/eval compare で、スキルありとなし、変更前と後を比べる">
</picture>

GitHub Copilot Evals は、2026年12月時点ではプレビュー版である。VS Code では拡張機能、Copilot CLI ではプラグインとしてインストールする。

## 7.3 AI の動きの確認

間違いが残ったときは、AI が読んだファイルと実行したコマンドを確認し、原因に合わせてスキルを直す[^1]。

| AI の動き | スキルの直し方 |
| --- | --- |
| 必要なファイルを読まない | SKILL.md に、読む場面を書く |
| 同じファイルを毎回読む | 内容を SKILL.md に移す |
| 一度も読まないファイルがある | ファイルを消すか、SKILL.md に読む場面を書く |
| 想定と違う順に進める | 手順の順序とファイルの分け方を見直す |

AI の動きは、Copilot CLI では ++ctrl+o++ を押して詳細を表示し、VS Code では Agent Debug Logs で確認する[^4]。

## 7.4 改善の繰り返し

スキルを直したら、新しいセッションで試す。直したセッションでは、AI が会話の内容も使って作業するので、SKILL.md の書き漏れに気づけない[^6]。

<picture>
  <source media="(max-width: 600px)" srcset="img/improve-loop-narrow.png 2x">
  <img src="img/improve-loop.png" alt="2つのセッションでの改善の繰り返し。試すセッションでは、スキルを使って作業し、AI の動きを確認する。例では、計画の検証に合格しないまま、コードを変更していた。スキルを直すセッションで、「1ファイルだけの依頼で、計画の検証がほかのファイルの指摘もエラーにした。対象のファイルを指定できるようにして。」と伝え、SKILL.md とスクリプトを直す。直したスキルは、新しく始めたセッションで試す">
</picture>

図の例では、`check_plan.py` に対象のファイルを渡せるようにした。修正した後は、3回とも、計画の検証に合格してからコードを変更した。

## 7.5 モデルの変更

使うモデルを変えたら、スキルありとなしの比較をやり直す[^1][^7]。

<picture>
  <source media="(max-width: 600px)" srcset="img/retire-narrow.png 2x">
  <img src="img/retire.png" alt="使うモデルを変えたときの見直し。スキルありとなしで、もう一度比べる。スキルなしでも合格した内容は、スキルから消す。スキルありで間違えたときは、足りない指示を書き足す">
</picture>

<div class="key-message" markdown>

**スキルありとなしの結果**を同じ依頼で比べ、残った間違いの原因を AI の動きから見つけてスキルを直す。モデルを変えたときも、同じ比較で、スキルに残す内容を決める。

</div>

[^1]: [スキル作成のベストプラクティス（Claude Platform Docs）](https://platform.claude.com/docs/ja/agents-and-tools/agent-skills/best-practices)
[^2]: [Optimizing skill descriptions（Agent Skills）](https://agentskills.io/skill-creation/optimizing-descriptions)
[^3]: [Test your Copilot skills（GitHub Copilot Evals）](https://github.github.com/evals/)、[Get started（GitHub Copilot Evals）](https://github.github.com/evals/getting-started/)
[^4]: [GitHub Copilot CLI コマンド リファレンス（GitHub Docs）](https://docs.github.com/ja/copilot/reference/copilot-cli-reference/cli-command-reference)、[Debug chat interactions（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view)。Agent Debug Logs はプレビュー版で、作業の前に設定 `chat.agentHost.agentDebugLog.enabled` を有効にする
[^5]: 図は、2026年12月に、Claude Code で3回ずつ実行した結果。3つ目の依頼の全文は「battery_log_add の constParameterPointer の指摘は、直さないことにした。記録しておいて。」
[^6]: [Evaluating skill output quality（Agent Skills）](https://agentskills.io/skill-creation/evaluating-skills)
[^7]: [Unhobbling agent harnesses（claude.dev）](https://claude.dev/blog/unhobbling-agent-harnesses/)
