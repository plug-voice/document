# 8. clarify、checklist、analyze

任意のコマンドである clarify、checklist、analyze は、文書の問題を、次のコマンドに進む前に見つける。

## 8.1 実行する位置

3つのコマンドは、機能ごとの5つのコマンドの間に入れて実行する。公式ドキュメントは、小さな機能には5つだけの経路を、製品として出荷する機能には3つを加えた経路を挙げている[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/gates-narrow.png 2x">
  <img src="img/gates.png" alt="コマンドの順序と、任意の確認のコマンドの位置。specify の後に clarify（仕様のあいまいな点）、plan の後に checklist（要件の抜け）、tasks の後に analyze（文書間の矛盾）を実行し、その後に implement、converge と進む">
</picture>

## 8.2 clarify

`/speckit-clarify` は、spec.md のあいまいな点を、選択肢の付いた質問として1つずつ尋ね、回答を spec.md に反映する[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/clarify-qa-narrow.png 2x">
  <img src="img/clarify-qa.png" alt="clarify の前の spec.md の Assumptions には、「無応答の待ち時間は、仕様の 200 ms に余裕を加えた固定値とする」と書かれている。AI エージェントが「応答がないと判断するまでの待ち時間は、何ミリ秒にしますか？」と質問し、A 300 ms、B 500 ms（推奨）、C 1000 ms の選択肢を示す。人が B と回答すると、spec.md の Assumptions は「無応答の待ち時間は、500 ms の固定値とする」に変わる">
</picture>

質問は、1回の実行で最大5つである[^2]。

## 8.3 checklist

`/speckit-checklist` は、実装の動作ではなく、要件の文が、もれなく、あいまいさなく書かれているかどうかを確認するチェックリストを作成する[^3]。

```text
/speckit-checklist 通信の異常時（例外応答、応答なし、切断、不正な応答）の要件が、もれなく、あいまいさなく書かれているかを確認する
```

<picture>
  <source media="(max-width: 600px)" srcset="img/checklist-target-narrow.png 2x">
  <img src="img/checklist-target.png" alt="spec.md の要件 FR-010「応答が待ち時間内に得られないときは、「応答なし」であることを知らせる」に対して、チェック項目 CHK011「500 ms の起点（要求の送信完了か、送信開始か）と終点が定義されているか」が作成され、起点が書かれていないことがわかった。人が方針を決めて修正を依頼し、FR-010 は「要求の送信完了から 500 ms 以内に応答の全体を受信できないときは、「応答なし」であることを知らせる」に修正された">
</picture>

項目を満たしているかどうかは、人が判断する。未チェックの項目が残っていると、implement は、続行するかどうかを尋ねる[^1]。

## 8.4 analyze

`/speckit-analyze` は、spec.md、plan.md、tasks.md を照合し、矛盾と抜けを、重大度を付けて報告する[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/analyze-scope-narrow.png 2x">
  <img src="img/analyze-scope.png" alt="AI エージェントが、/speckit-analyze で、spec.md、plan.md、tasks.md の間の矛盾と抜けを照合し、分析のレポートを出力する。ファイルは変更しない。例の指摘は12件（HIGH 1、MEDIUM 5、LOW 6）で、F1（HIGH）は「T008 が、後の T011 で作成する関数を使っている」、F5（MEDIUM）は「応答の長さの上限が、plan.md と data-model.md で違う」">
</picture>

constitution の原則に違反する指摘は、最も重大な CRITICAL になる[^4]。

<div class="key-message" markdown>

clarify は**仕様のあいまいな点**を、checklist は**要件の抜け**を、analyze は**文書間の矛盾**を、次のコマンドに進む前に見つける。

</div>

[^1]: [Spec-Driven Development Quickstart（Spec Kit Documentation）](https://github.github.io/spec-kit/quickstart.html)
[^2]: [clarify のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md)
[^3]: [checklist のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/checklist.md)
[^4]: [analyze のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md)
