# 3. AI-Ready

AI に作業を任せるときは、仕様書や設計書をあいまいに書かない。あいまいだと、AI は意図と違うものを作成する。

## 3.1 AI-Ready とは

仕様書や設計書が、AI に正しく伝わる書き方になっていることを、AI-Ready と呼ぶ[^1]。

たとえば、仕様に回数を書かないと、AI が回数を決めてしまう。

<picture>
  <source media="(max-width: 600px)" srcset="img/spec-clear-narrow.png 2x">
  <img src="img/spec-clear.png" alt="仕様に「何回か間違えたら、ロックする」と書くと、AI は5回でロックするコードを書き、意図と違うものになる。仕様に「3回間違えたら、ロックする」と書くと、AI は3回でロックするコードを書き、意図どおりになる">
</picture>

## 3.2 4つの原則

ガイドブックは、AI-Ready な文書の書き方を、4つの原則にまとめている[^1]。

<div class="fit-narrow" markdown>

| 原則 | 書き方 | 例 |
| --- | --- | --- |
| 構造化 | 見出しや表を使う | 「ロックの条件」という見出しを付ける |
| 文脈の明示 | 目的と、対象外のことを書く | 「目的は、他人の操作を防ぐこと」「遠隔操作は対象外」 |
| トレーサビリティ | 要件、設計、テストを番号で対応付ける | 要件 REQ-021 のテストに、同じ番号を書く |
| 機械可読性 | あいまいな言葉を使わない | 「すぐに」ではなく「1秒以内に」と書く |

</div>

## 3.3 ファイル形式

すべての文書を Markdown にする必要はない。Word や Excel と使い分ける[^1]。

<div class="fit-narrow" markdown>

| 形式 | 向いている文書 | 例 |
| --- | --- | --- |
| Word、Excel、PowerPoint | 人が読んで合意する文書 | 企画書、業務要件 |
| Markdown | 変更した箇所をレビューで確認する文書 | 詳細設計書 |

</div>

## 3.4 Excel の表の書き方

Excel の表は、1行に1件ずつ書き、セルを結合しない。色で区別していることは、文字でも書く[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/office-example-narrow.png 2x">
  <img src="img/office-example.png" alt="Excel で書いた画面の一覧の例。悪い例は、区分のセルを結合し、未確定の画面をセルの色だけで表している。良い例は、1行に1件ずつ書き、状態の列に「確定」「未確定」と書いている">
</picture>

## 3.5 正本

同じ内容の文書が2つあるときは、どちらが正しいかを決めておく。正しいほうの文書を正本と呼ぶ[^1]。

たとえば、Excel を正本にしたら、AI に読ませる Markdown は Excel から変換する。内容を変更するときは、Excel を直して、もう一度変換する。

<picture>
  <source media="(max-width: 600px)" srcset="img/source-narrow.png 2x">
  <img src="img/source.png" alt="人が、正本の Excel を直す。Excel を Markdown に変換し、AI は Markdown を読む">
</picture>

<div class="key-message" markdown>

仕様書や設計書は、AI に**正しく伝わる**ように書く。Word や Excel も、**書き方に気を付ければ**使える。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.3「成果物が AI-Ready（AI 可読）であること」
