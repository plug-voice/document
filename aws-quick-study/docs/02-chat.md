# 2. チャット

チャットでは、依頼の難しさに合わせてモードと Thinking effort を選び、回答を出典で確認する。

## 2.1 入力欄

入力欄では、依頼の文のほかに、依頼先のエージェント、添付するファイルやスペース、モードを指定する[^1][^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/chat-input-narrow.png 2x">
  <img src="img/chat-input.png" alt="チャットの入力欄。左上でエージェント（Quick）を選択する。左下の「＋」でファイルの添付とスペースの指定を行う。右下でモードと Thinking effort を選択し、送信する">
</picture>

## 2.2 モード

モードは、高速、バランス、スマートの3つである[^1]。スマートに近いほど推論が深くなり、応答に時間がかかる。

<picture>
  <source media="(max-width: 600px)" srcset="img/modes-narrow.png 2x">
  <img src="img/modes.png" alt="3つのモード。高速は「Haiku、GPT Luna、または同等モデル」で、短い質問や簡単な作業に向く。バランスは「Sonnet、GPT Terra、または同等モデル」で、文書の作成、要約など日々の大半の作業に向く。スマートは「Opus、GPT Sol、または同等モデル」で、複雑な分析や正確さが要る作業に向く。高速からスマートへ、応答は遅く、推論は深く、エージェント時間の消費は多くなる">
</picture>

<div class="supplement" markdown>

エージェント時間は、チャット、リサーチ、フローなどの AI の機能が作業にかけた時間で、利用量として数えられる[^3]。モードの名前とモデルの表記は、日本語の画面による[^2]。

</div>

## 2.3 Thinking effort

Thinking effort は、回答の前に行う推論の量である[^1]。バランスとスマートのモードで、オフ、低、中、高から選ぶ。

<picture>
  <source media="(max-width: 600px)" srcset="img/thinking-effort-narrow.png 2x">
  <img src="img/thinking-effort.png" alt="モードごとの Thinking effort。高速では設定できず、推論を行わずに回答する。バランスとスマートでは、オフ、低、中、高から選ぶ。高に近いほど、推論の量が多い">
</picture>

<div class="supplement" markdown>

日本語の画面では、Thinking effort は「考えています…」と表示される[^2]。

</div>

## 2.4 ファイルの添付とアーティファクト

依頼にファイルを添付すると、Quick はその内容に基づいて回答する[^1]。Quick が作成した文書や表はアーティファクトと呼ばれ、Word、Excel、PowerPoint、PDF などの形式でダウンロードできる。

<picture>
  <source media="(max-width: 600px)" srcset="img/artifact-narrow.png 2x">
  <img src="img/artifact.png" alt="ファイルの添付とアーティファクト。議事録.docx と不具合管理表.xlsx を添付して「議事録と不具合管理表から、今週の週報を作成して」と依頼すると、Quick が週報をアーティファクトとして作成する。アーティファクトは、Word、Excel、PowerPoint、PDF でダウンロードできる">
</picture>

添付は1回に20ファイルまでで、Office の文書、PDF、画像、テキスト、ソースコードに対応している[^1]。

## 2.5 出典

回答の文末の番号を選ぶと、根拠にした資料の題名、URL、抜粋が表示される[^1]。AWS Quick は生成 AI を使っているので、回答は出典で確認してから使う[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/citations-narrow.png 2x">
  <img src="img/citations.png" alt="回答の出典。回答の文「通信モジュールの結合試験は、部品の納期遅れで 1 週間遅れている。」の文末に番号 1 が付く。番号を選ぶと、資料の題名（議事録.docx）、URL、抜粋が表示される。回答の末尾の「ソース」で、出典の一覧を表示する">
</picture>

## 2.6 リサーチ

時間をかける調査は、リサーチに依頼する。リサーチは、目的と資料の指定を受けて調査の計画を立て、引用の付いたレポートを作成する[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/research-narrow.png 2x">
  <img src="img/research.png" alt="リサーチの流れ。目的の入力（調べたいことを数文で書く）、資料の選択（Web 検索、ファイル、スペース）、計画の確認（Quick の計画を修正する）、レポート（引用付き。PDF、Word で出力）の順に進む">
</picture>

調査にかかる時間は、モードが Fast のとき約4〜7分、Deep のとき約20〜30分である[^6]。

<div class="key-message" markdown>

モードと Thinking effort は**依頼の難しさ**に合わせて選び、回答は**出典**で確認してから使う。

</div>

[^1]: [Ask questions, explore data, and get insights with chat in AWS Quick（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/using-quick-chat.html)
[^2]: [[アップデート] AWS Quick の Web アプリの UI が一新されてデスクトップと統一されたぽいので確認してみた（DevelopersIO、2026年11月22日）](https://dev.classmethod.jp/articles/aws-quick-launches-new-web-experience-updated/)。日本語の画面の表記は、この記事の画面で確認した
[^3]: [AWS Quick pricing（AWS）](https://aws.amazon.com/quick/pricing/)
[^4]: [AWS Quick Microsoft Word extension（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/word-extension-guide.html)。「AWS Quick uses generative AI. You should review responses for accuracy.」
[^5]: [Using AWS Quick Research（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/using-amazon-quick-research.html)
[^6]: [Enter research objective（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/enter-research-objective.html)
