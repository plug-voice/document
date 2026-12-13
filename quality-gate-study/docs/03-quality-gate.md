# 3. 品質ゲート

品質ゲートは、人が確認する前に、テストと AI レビューで生成物を自動で判定し、合格したものだけを人に渡す仕組みである[^1]。

## 3.1 仕組み

<picture>
  <source media="(max-width: 600px)" srcset="img/gate-flow-narrow.png 2x">
  <img src="img/gate-flow.png" alt="実装者の AI エージェントが作成した生成物を、品質ゲートがテストと AI レビューで判定する。合格した生成物は、承認者の人に渡る。不合格の生成物は、AI エージェントに戻る">
</picture>

不合格のときは、AI エージェントが判定の結果を読んで修正し、合格するまで繰り返す[^2]。

判定には、実装した AI エージェントの報告を使わない。AI エージェントは、作業が完了したように見えた時点で作業を終えるので、合否を返す判定がなければ、本当に完了したかどうかはわからない[^2]。

GitHub では、判定に合格していないプルリクエストを、マージできないように設定できる[^3]。

## 3.2 効果

品質ゲートでは、誤りの多くが、人のレビューの前に見つかって修正されるので、デバッグ・レビューも短くなる。

<picture>
  <source media="(max-width: 600px)" srcset="img/time-bars-gate-narrow.png 2x">
  <img src="img/time-bars-gate.png" alt="これまでの開発の時間は、実装とデバッグ・レビューからなる。AI の導入後は、実装が大幅に短くなるが、デバッグ・レビューの長さは変わらない。品質ゲートの導入後は、デバッグ・レビューも短くなり、全体が大幅に短くなる">
</picture>

<div class="supplement" markdown>

AI エージェント Claude Code を開発する Anthropic は、変更を AI レビューなどで自動で判定している。2026年6月から10月に、マージしたプルリクエストは7倍以上に増え、取り消された割合は約3分の1に減った[^4]。

</div>

## 3.3 テストと AI レビュー

テストで判定できることはテストで判定し、判定できない点を AI レビューで補う。

| | テスト | AI レビュー |
| --- | --- | --- |
| 判定の方法 | プログラムを実行し、結果を期待値と比べる | AI エージェントが生成物を読んで判断する |
| 結果 | 毎回同じ | 問題を見逃すことや、誤った指摘をすることがある[^5] |
| 費用 | 繰り返し実行しても、トークンをほとんど使わない[^6] | レビューのたびに、トークンを使う[^7] |
| 判定できること | 動作が期待どおりであること | 設計や可読性など、実行しても合否が出ないこと |

ビルドの成否と静的解析の結果も、テストと同じく、実行すれば合否が出る判定として品質ゲートに使う[^8]。

## 3.4 人の役割

人の作業は、すべての変更を読むことから、判定の基準を決めることと、判定の結果を確認することに変わる[^6]。

| 人の作業 | 内容 |
| --- | --- |
| 基準の決定 | 判定の基準になるテストケースとレビューの観点を、確認して決める |
| 承認 | 品質ゲートに合格した生成物を、判定の結果とともに確認し、承認する |

<div class="supplement" markdown>

Claude Code と GitHub Copilot には、承認を AI レビューに任せる設定もある。既定では無効で、任せる範囲は、人がファイルのパスごとに決める[^9]。

</div>

<div class="key-message" markdown>

品質ゲートでは、**生成物を作成する AI エージェントと、合否の判定を分ける。**

</div>

[^1]: 「品質ゲート」は、決めておいた条件を満たすかどうかで、コードの合否を判定する仕組みを指す語である：[Understanding quality gates（SonarQube Server Docs）](https://docs.sonarsource.com/sonarqube-server/quality-standards-administration/managing-quality-gates/introduction-to-quality-gates)
[^2]: [Best practices for Claude Code（Claude Code Docs）](https://code.claude.com/docs/en/best-practices)
[^3]: [保護されたブランチについて（GitHub Docs）](https://docs.github.com/ja/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)の「マージ前にステータスチェック必須」
[^4]: [Our PRs doubled every 45 days. Here's how code review kept up.（claude.dev Blog、2026年12月8日）](https://claude.dev/blog/our-prs-doubled-every-45-days/)。取り消しは、マージしたプルリクエスト 1,000件あたり 4.9件から 1.6件に減った
[^5]: [Code Review（Claude Code Docs）](https://code.claude.com/docs/en/code-review) ／ [GitHub Copilot コード レビュー（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review)
[^6]: [How the Claude Code team thinks about verification（claude.dev Blog、2026年11月16日）](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
[^7]: [Introducing Claude Ship（Anthropic、2026年11月23日）](https://claude.com/ja/resources/articles/introducing-claude-ship)
[^8]: 脚注2の Claude Code Docs は、合否を返す判定の例に、テスト、ビルドの終了コード、リンターを挙げている
[^9]: Claude Code の Claude Approvals は、2026年11月にベータ版として公開された（脚注7の記事、[Claude Approvals（Claude Code Docs）](https://code.claude.com/docs/en/approvals)）。GitHub Copilot は、脚注5の GitHub Docs の「Copilot 承認」
