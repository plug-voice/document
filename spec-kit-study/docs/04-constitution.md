# 4. constitution

constitution には、プロジェクトですでに守っている原則を書き、機能ごとのコマンドは、これに従って文書とコードを作成する。

## 4.1 役割

constitution.md は、コードの書き方やテストの方針など、プロジェクトの原則を書いたファイルで、機能ごとのコマンドが、実行のたびに読み込む[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/constitution-use-narrow.png 2x">
  <img src="img/constitution-use.png" alt="プロジェクトの原則を書いた constitution.md を、specify、plan、tasks、implement、converge の5つのコマンドが、実行時に読み込む">
</picture>

## 4.2 作成

`/speckit-constitution` に、何を原則にするかを伝えると、constitution.md が作成される。

```text
/speckit-constitution README.md の「開発の決まり」に書かれている、このプロジェクトですでに守っている決まりだけを原則にする。新しい決まりは足さない。文書は日本語で書く。
```

守れていない決まりを原則にすると、以降の計画と分析で、制約ではなくノイズになるので、原則にするのは、プロジェクトですでに守っている決まりか、チームで採用を合意した決まりだけにする[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/constitution-example-narrow.png 2x">
  <img src="img/constitution-example.png" alt="README.md の「開発の決まり」の7項目と、constitution.md の対応。コードで守られている5項目（C11 で書き、警告はエラーとして扱う。動的メモリは使わない。エラーは戻り値で返す。OS に依存する処理は抽象層の裏に置く。コメントと文書は日本語で書く）は、原則 I〜V になった。コードで守られていない2項目（整数は固定幅の型を使う。公開関数に単体テストを書く）は、int の変数が残っている、テストのない公開関数がある、という理由で、原則にならなかった">
</picture>

文書の言語を指定する設定はないので、spec.md などを日本語で作成したいときは、例の原則 V のように、文書を日本語で書くことを原則に含める[^3]。

原則は、守ることを MUST などの語で言い切る形で書かれる。

```markdown
### II. 動的メモリを使わない
`malloc`、`free` などの動的メモリ確保を使ってはならない（MUST NOT）。
`src/` と `tests/` に動的メモリの呼び出しはない。
```

<div class="key-message" markdown>

constitution には、プロジェクトで**すでに守っている原則**だけを書く。機能ごとのコマンドは、実行のたびに、これを読み込む。

</div>

[^1]: [Spec-Driven Development Quickstart（Spec Kit Documentation）](https://github.github.io/spec-kit/quickstart.html)
[^2]: [How to adopt Spec Kit in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/existing-projects.html)
[^3]: 公式ドキュメントが、文書の言語を変える手段として挙げているのは、テンプレートとコマンドを差し替えるプリセットである。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
