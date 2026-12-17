# 6. 計画

複数のファイルにまたがる変更は、実装の前に計画の作成を依頼し、計画を確認してから実装を任せる。

## 6.1 Plan

依頼を `/plan` で始めると、GitHub Copilot は実装の前に計画を提示し、人が計画を承認するまで、プロジェクトのファイルを変更しない[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/plan-flow-narrow.png 2x">
  <img src="img/plan-flow.png" alt="Plan の流れ。人が /plan で依頼すると、Copilot がコードを調べて質問する。人が質問に回答すると、Copilot が計画を提示する。人が計画を確認して承認すると、Copilot が実装し、人が差分を確認する。承認までは、プロジェクトのファイルは変更されない">
</picture>

## 6.2 計画の作成

1. 「New Chat」で新しいチャットを始め、次の依頼を送信する

    ```text
    /plan 満杯のときに、最も古いデータを上書きして書き込むモードを追加する。
    - モードは、rb_init() の引数で選ぶ
    - 上書きしないモードの動作は、今と変えない
    - 変更するのは、ring_buffer.h、ring_buffer.c、docs/spec.md の3つ
    - ビルドとテストは実行しない
    実装の前に、私が決める必要のあることを挙げて。
    ```

    ![Chat ビューの入力欄に「/plan」と入力し、候補に /plan と、その説明「Create an implementation plan before coding」が表示されている](img/vscode-plan.png){ width="455" }

2. GitHub Copilot からの質問に回答する。判断に迷うときは、推奨する案とその理由を尋ねる

## 6.3 計画の確認

計画は、Review Plan のカードに表示され、カードの操作で、修正の依頼か承認かを選ぶ[^1]。

| 操作 | 結果 |
| --- | --- |
| Open Full Plan | 計画の全文を開く |
| Submit Feedback | カードに書いたコメントを送り、計画の修正を依頼する |
| Implement Plan | 計画を承認し、実装を始める |
| Reject | 実装を始めずに、計画を却下する |

1. 「Open Full Plan」で計画を開き、変更するファイルと変更の内容が、依頼のとおりかどうかを確認する
2. 修正したい点があれば、カードにコメントを書き、「Submit Feedback」を選ぶ

    ```text
    docs/spec.md の変更の内容を、計画に具体的に書いて。
    ```

## 6.4 実装

1. 「Implement Plan」を選ぶ
2. コマンドの承認を求められたら、4.2 と同じように、内容を読んで選ぶ
3. 3つのファイルの差分を、計画と照らし合わせて確認し、「Keep」を選ぶ

<div class="key-message" markdown>

**計画**を先に確認すると、方向の違いを、ファイルが変更される前に直せる。

</div>

[^1]: [Plan work with agents in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/planning)
