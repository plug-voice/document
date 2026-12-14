# 5. スキル

繰り返す作業の手順をスキルにすると、依頼のたびに手順を説明しなくて済む。

## 5.1 スキル

スキルは、特定の作業の手順をまとめたものである[^1]。エージェントは、依頼がスキルに合うときに、その手順に従って作業する。

<picture>
  <source media="(max-width: 600px)" srcset="img/skill-effect-narrow.png 2x">
  <img src="img/skill-effect.png" alt="スキルの有無による依頼の違い。スキルなしでは、「週報を作成して。ひな形は週報のひな形.docx を使って。進捗は議事録から、不具合の件数は不具合管理表から取って。順序は、進捗、不具合、来週の予定にして。」と毎回説明する。スキルありでは、「週報を作成して」と依頼すると、Quick がスキル weekly-report（週報の作成手順）に従う">
</picture>

## 5.2 構成

スキルの実体は、`SKILL.md` を置いたフォルダである[^1]。`SKILL.md` に説明と手順を書き、手順で使うひな形や例は、参照ファイルとして同じフォルダに置く。

<picture>
  <source media="(max-width: 600px)" srcset="img/skill-folder-narrow.png 2x">
  <img src="img/skill-folder.png" alt="スキルのフォルダ。weekly-report フォルダに、SKILL.md と週報のひな形.docx がある。SKILL.md には、説明（description。何のスキルか）と手順（instructions。スキルが有効なときに従う手順）を書く。週報のひな形.docx は参照ファイルで、手順で使うひな形、例、スクリプトを置く">
</picture>

## 5.3 作成

スキルは、作成したい内容をチャットで説明して作成する[^1]。Quick が手順の下書きを書き、`SKILL.md` を作成する。

```text
週報を作成するスキルを作成して。
- 進捗は、スペース「PM-200 開発」の議事録から取る
- 不具合は、不具合管理表から、新規、解決済み、未解決の件数を数える
- 週報のひな形.docx の見出し（進捗、不具合、来週の予定）に沿って書く
```

<picture>
  <source media="(max-width: 600px)" srcset="img/skill-create-narrow.png 2x">
  <img src="img/skill-create.png" alt="スキルの作成方法。チャットで作成（作りたいスキルをチャットで説明する）、ファイルから作成（.md か .zip のファイルを選ぶ）、フォルダから作成（SKILL.md のあるフォルダを選ぶ）の3つの方法で、スキルの下書きができる。下書きは、Try it で、スキルを読み込んだ状態の会話を開始して確認する">
</picture>

## 5.4 読み込み

エージェントは、まずスキルの名前と説明だけを見て、依頼に合うスキルの手順だけを読み込む[^1]。依頼の文でスキルの名前を指定して、使うスキルを決めることもできる。

<picture>
  <source media="(max-width: 600px)" srcset="img/skill-loading-narrow.png 2x">
  <img src="img/skill-loading.png" alt="スキルの読み込みの2段階。「週報を作成して」という依頼に対し、Discovery では、weekly-report（週報を作成する）、minutes（議事録を整形する）、Presentations（スライドを作成する）の名前と説明だけを見る。Activation では、依頼に合う weekly-report の SKILL.md の手順と、週報のひな形.docx を読み込む">
</picture>

## 5.5 公開と共有

スキルには下書きと公開版があり、実行に使われるのは公開版である[^1]。公開と共有は別の操作で、公開しただけではメンバーに渡らない。

<picture>
  <source media="(max-width: 600px)" srcset="img/skill-publish-narrow.png 2x">
  <img src="img/skill-publish.png" alt="スキルの公開と共有。下書きは編集する版で、実行には使われない。公開すると、公開版が実行に使われる。共有すると、相手は Viewer になり、公開版が届く">
</picture>

<div class="key-message" markdown>

作業の手順をスキルにすると、**短い依頼**でも、毎回同じ手順で作業が進む。

</div>

[^1]: [Teach agents with skills（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/working-with-skills.html)
