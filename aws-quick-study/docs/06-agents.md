# 6. エージェント

指示、スペース、コネクタ、スキルを組み合わせて、業務専用のエージェントを作成し、チームで共有する。

## 6.1 エージェント

エージェントは、指示と、使うスペース、コネクタ、スキルを設定した、依頼の相手である[^1][^2]。最初からある Quick のほかに、業務に合わせたエージェントを作成できる。

<picture>
  <source media="(max-width: 600px)" srcset="img/agent-parts-narrow.png 2x">
  <img src="img/agent-parts.png" alt="エージェント「PM-200 アシスタント」の設定。指示（役割、目標、進め方）、参照ドキュメント（週報のひな形）、スペース（PM-200 開発）、コネクタ（SharePoint、Outlook、Teams）、スキル（weekly-report）、Web 検索（オン、オフ）">
</picture>

## 6.2 作成

エージェントは、目的、使う人、作成するものをチャットで説明して作成する[^2]。Quick が提案した名前、説明、指示を、会話で試しながら直し、公開する。

<picture>
  <source media="(max-width: 600px)" srcset="img/agent-create-narrow.png 2x">
  <img src="img/agent-create.png" alt="エージェントの作成の流れ。「PM-200 の進捗と不具合の質問に答えるエージェントを作成して」と依頼すると、Quick が名前、説明、指示を提案した下書きができる。下書きを試し、公開し、共有する">
</picture>

## 6.3 コンテキストの書き分け

エージェントに持たせる内容は、変わりやすさで、指示、参照ドキュメント、スペースに書き分ける[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/agent-context-narrow.png 2x">
  <img src="img/agent-context.png" alt="指示、参照ドキュメント、スペースの書き分け。指示には役割と目標を書き、すべての会話に適用される。例は「開発メンバーの質問に、スペースの資料で答える」。参照ドキュメントには変えてはいけない内容を置き、書かれたとおりに使われる。例は週報のひな形、用語集。スペースには変わる知識を置き、必要なときに検索される。例は議事録、不具合管理表">
</picture>

## 6.4 共有

公開したエージェントは、メンバーを指定して共有する[^3]。エージェントを共有しても、スペースとコネクタは共有されないので、スペースは別に共有し、コネクタはメンバーがそれぞれサインインする。

<picture>
  <source media="(max-width: 600px)" srcset="img/agent-share-narrow.png 2x">
  <img src="img/agent-share.png" alt="エージェントの共有。作成者がエージェント「PM-200 アシスタント」をメンバーに共有すると、指示と参照ドキュメントは共有されるが、スペースとコネクタは共有されない。メンバーには、スペースの共有と、コネクタのサインインが要る">
</picture>

エージェントが使える情報は、使う人がアクセスできる範囲に限られる[^2]。

<div class="key-message" markdown>

エージェントにすると、**役割、資料、手順の組み合わせ**を、チームの全員が同じ設定で使える。

</div>

[^1]: [Agents in AWS Quick（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/working-with-agents.html)
[^2]: [Create and configure agents（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/custom-agents.html)
[^3]: [Share and manage agents（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/share-manage-agents.html)
