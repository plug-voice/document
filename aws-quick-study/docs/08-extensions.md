# 8. 拡張機能

拡張機能を使うと、Word、Excel、PowerPoint、ブラウザで開いている文書やページを、その場で Quick に渡して作業できる。

## 8.1 拡張機能

拡張機能は、Office のアプリやブラウザの中に、Quick のパネルを表示する[^1]。Web アプリではファイルを添付して結果をダウンロードするが、拡張機能では、Quick が開いている文書を読み、文書に直接書き込む。

<picture>
  <source media="(max-width: 600px)" srcset="img/extension-narrow.png 2x">
  <img src="img/extension.png" alt="Web アプリと拡張機能の違い。Web アプリでは、週報.docx を Quick に添付し、修正した週報.docx をダウンロードする。拡張機能では、Word で開いている週報.docx の横に Quick のパネルが表示され、Quick が開いている文書を読み、書き込む">
</picture>

<div class="supplement" markdown>

パネルを閉じている間は文書の内容は読み取られず、依頼を送信するまで AWS Quick にデータは送られない[^2]。

</div>

## 8.2 Office

Word では文書の下書きとレビュー、Excel では数式と集計、PowerPoint ではスライドの作成を依頼できる[^2][^3][^4]。どのアプリでも、スペースの資料に基づく内容を依頼できる。

<picture>
  <source media="(max-width: 600px)" srcset="img/ext-office-narrow.png 2x">
  <img src="img/ext-office.png" alt="Office の拡張機能でできること。Word：下書きの作成、書き直しと要約、変更履歴とコメントでのレビュー。依頼の例は「週報のひな形に沿って下書きを書いて」。Excel：数式の説明と修正、ピボットテーブルとグラフの作成、表やモデルの作成。依頼の例は「重要度ごとの件数を集計して」。PowerPoint：スライドの作成、書き直しと並べ替え、文書からのスライド化。依頼の例は「この週報を 5 枚のスライドにして」">
</picture>

## 8.3 ブラウザ

ブラウザの拡張機能では、開いているページ、複数のタブ、選択した範囲について質問できる[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/ext-browser-narrow.png 2x">
  <img src="img/ext-browser.png" alt="ブラウザの拡張機能。Web ページの横に Quick のパネルが表示され、ページの内容を読み取る。開いているページには「このページを要約して」、複数のタブには「2 つのタブの仕様を比べて」、選択した範囲には「選んだ箇所を説明して」と依頼する">
</picture>

## 8.4 追加方法

拡張機能は、アプリごとのストアから追加する。

| 拡張機能 | 追加方法 |
| --- | --- |
| Word、Excel、PowerPoint | 各アプリのアドインのストアで AWS Quick を検索する[^2][^3][^4] |
| ブラウザ | Chrome と Edge は Chrome ウェブストア、Firefox は Firefox Add-ons から追加する[^5] |

<div class="key-message" markdown>

拡張機能を使うと、**文書やページを開いたまま**、その内容について Quick に依頼できる。

</div>

[^1]: [Connect AWS Quick to your existing tools with extensions（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/working-with-extensions-detail.html)
[^2]: [AWS Quick Microsoft Word extension（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/word-extension-guide.html)
[^3]: [AWS Quick Microsoft Excel extension（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/excel-extension-guide.html)
[^4]: [AWS Quick Microsoft PowerPoint extension（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/powerpoint-extension-guide.html)
[^5]: [AWS Quick browser extension（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/browser-extension-user-guide.html)
