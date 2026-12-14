# 4. コネクタ

コネクタを使うと、SharePoint、Outlook、Teams にある情報を、チャットから読み取れる。

## 4.1 コネクタ

コネクタは、AWS Quick を外部のサービスにつなぐ機能である[^1]。利用者が自分のアカウントでサインインすると、エージェントは、利用者の代わりにサービスの情報を取得する。

<picture>
  <source media="(max-width: 600px)" srcset="img/connector-narrow.png 2x">
  <img src="img/connector.png" alt="コネクタの位置づけ。人が Quick に依頼すると、Quick は、利用者が自分のアカウントでサインインしたコネクタを通して、Microsoft 365 の SharePoint（サイトのファイル、リスト）、Outlook（メール、予定）、Teams（チャット、チャネル、会議）の情報を読み取る">
</picture>

## 4.2 読み取れる情報

3つのコネクタを使うと、メール、会議、ファイルに分かれた情報を、1つの依頼でまとめられる。

| コネクタ | 読み取れる情報 |
| --- | --- |
| SharePoint[^2] | サイトのファイルの検索、リストの項目、Excel ブックのシートとセル |
| Outlook[^3] | メールの一覧と本文、添付ファイル、予定の一覧 |
| Teams[^4] | チャット、チャネルのメッセージ、会議の文字起こし |

```text
PM-200 について、今週の Teams のチャネルの投稿と、受信したメールから、
決まったことと未解決の課題をまとめて。
```

## 4.3 書き込みの制限

コネクタには、メールの送信や予定の作成など、書き込みのツールもある[^3]。社内では書き込みが制限されているので、送信や投稿は、Quick が作成した下書きを人が確認して行う。

<picture>
  <source media="(max-width: 600px)" srcset="img/connector-write-narrow.png 2x">
  <img src="img/connector-write.png" alt="コネクタの読み取りと書き込み。読み取り（使える）：メールの一覧と閲覧、予定の一覧、SharePoint のファイルの検索、チャネルのメッセージの一覧。書き込み（社内では制限）：メールの送信、予定の作成、SharePoint へのアップロード、チャネルへの投稿">
</picture>

<div class="key-message" markdown>

コネクタを使うと、SharePoint、Outlook、Teams に分かれた情報を、**1つの依頼**で集められる。

</div>

[^1]: [Connectors（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/integrations-connectors.html)
[^2]: [Microsoft SharePoint action integration（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/sharepoint-action-integration.html)
[^3]: [Microsoft Outlook integration（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/microsoft-outlook-integration.html)
[^4]: [Microsoft Teams integration（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/microsoft-teams-integration.html)
