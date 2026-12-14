# 3. スペース

チームの資料をスペースにまとめると、チャットはその資料に基づいて回答する。

## 3.1 スペース

スペースは、チームや業務ごとに資料をまとめる場所である[^1]。チャットに添付したファイルはその会話でしか使えないが、スペースに置いたファイルは、スペースにアクセスできる全員が、どの会話でも使える。

<picture>
  <source media="(max-width: 600px)" srcset="img/space-effect-narrow.png 2x">
  <img src="img/space-effect.png" alt="ファイルの添付とスペースの違い。ファイルの添付では、議事録.docx を会話 1、会話 2 のそれぞれに添付する。スペース「PM-200 開発」に議事録.docx、開発計画書.docx、不具合管理表.xlsx を置くと、自分の会話 1、自分の会話 2、メンバーの会話から使える">
</picture>

## 3.2 作成と共有

スペースは、メニューの「スペース」で作成する[^3]。作成した人は Owner になり、ファイルをアップロードして、メンバーに共有する[^1]。共有されたメンバーは Viewer として、スペースの資料に質問できる。

<picture>
  <source media="(max-width: 600px)" srcset="img/space-share-narrow.png 2x">
  <img src="img/space-share.png" alt="スペースの権限。スペース「PM-200 開発」に、開発計画書.docx、議事録（週次）、不具合管理表.xlsx、週報のひな形.docx、過去の週報を置く。Owner は、ファイルの追加と削除、スペースの共有ができる。Viewer は、資料への質問、ファイルのダウンロードができる">
</picture>

<div class="supplement" markdown>

1つのスペースには、10,000 ファイル、合計 10 GB までアップロードできる[^1]。Office の文書と PDF のほかに、`.c`、`.h`、`.md` などのテキストのファイルにも対応している。

</div>

## 3.3 チャットでの指定

入力欄の「＋」でスペースを指定すると、Quick はそのスペースの資料から回答する[^2]。答えがスペースにないときは、ほかの情報で補わずに、ないと答える。

<picture>
  <source media="(max-width: 600px)" srcset="img/space-chat-narrow.png 2x">
  <img src="img/space-chat.png" alt="スペースを指定した依頼。スペース「PM-200 開発」を指定して「通信モジュールの結合試験が遅れている原因は？」と依頼すると、Quick はスペースの開発計画書.docx、議事録.docx、不具合管理表.xlsx のうち議事録.docx を根拠に、「部品の納期が 1 週間遅れたためである。」と回答する。回答には、ソースとして議事録.docx が付く">
</picture>

スペースの指定は、その会話だけに適用される[^2]。

<div class="key-message" markdown>

スペースに資料を置くと、ファイルを添付しなくても、チームの全員が**同じ資料**に基づく回答を得られる。

</div>

[^1]: [Organize, collaborate, and share resources with spaces in AWS Quick（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/working-with-spaces.html)
[^2]: [Ask questions, explore data, and get insights with chat in AWS Quick（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/using-quick-chat.html)。「Chat with a space」の節
[^3]: [Creating a space（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/creating-spaces.html)
