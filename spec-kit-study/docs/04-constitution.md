# 4. constitution

機能ごとのコマンドは、constitution に書いたプロジェクトの原則に従って、文書とコードを作成する。

## 4.1 役割

constitution.md は、コードの書き方やテストの方針など、プロジェクトの原則を書いたファイルで、機能ごとのコマンドが実行のたびに読み込む[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/constitution-use-narrow.png 2x">
  <img src="img/constitution-use.png" alt="プロジェクトの原則を書いた constitution.md を、specify、plan、tasks、implement、converge の5つのコマンドが、実行時に読み込む">
</picture>

## 4.2 AGENTS.md との違い

AGENTS.md などのカスタム指示も、プロジェクトの決まりを書いたものだが、Spec Kit のコマンドを使わない依頼でも読み込まれる[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/constitution-agents-narrow.png 2x">
  <img src="img/constitution-agents.png" alt="AI エージェントが読み込むファイルを、依頼ごとに比べた図。Spec Kit のコマンド（/speckit-plan など）を実行する依頼では、AGENTS.md と constitution.md を読み込む。そのほかの依頼（質問、小さな修正など）では、AGENTS.md を読み込み、constitution.md は読み込まれない">
</picture>

Spec Kit のコマンドは、AGENTS.md を作成も変更もしない[^3]。

## 4.3 作成

`/speckit-constitution` に何を原則にするかを伝えると、constitution.md が作成される。

```text
/speckit-constitution README.md の「開発の決まり」に書かれている、このプロジェクトですでに守っている決まりだけを原則にする。新しい決まりは足さない。文書は日本語で書く。
```

守れていない決まりを原則にすると、以降の計画と分析で役に立たない指摘が増えるので、原則にするのは、すでに守っている決まりか、チームで採用を決めた決まりだけにする[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/constitution-example-narrow.png 2x">
  <img src="img/constitution-example.png" alt="README.md の「開発の決まり」の7項目と、constitution.md の対応。コードで守られている5項目（C11 で書き、警告はエラーとして扱う。動的メモリは使わない。エラーは戻り値で返す。OS・ハードウェア依存の処理は抽象層の裏に置く。コメントと文書は日本語で書く）は、原則 I〜V になった。コードで守られていない2項目（整数は固定幅の型を使う。公開関数に単体テストを書く）は、int の変数が残っている、テストのない公開関数がある、という理由で、原則にならなかった">
</picture>

文書の言語を指定する設定はないので、spec.md などを日本語で作成したいときは、例の原則 V のように、日本語で書くことを原則にする[^5]。

原則は、MUST などの語を使った、言い切りの文で書かれる。

```markdown
### II. 動的メモリを使わない
`malloc`、`free` などの動的メモリ確保を使ってはならない（MUST NOT）。
`src/` と `tests/` に動的メモリの呼び出しはない。
```

<div class="key-message" markdown>

constitution には、**すでに守っている原則**か、採用を決めた原則だけを書く。AGENTS.md と違い、読み込まれるのは **Spec Kit のコマンド**を実行したときである。

</div>

[^1]: [Spec-Driven Development Quickstart（Spec Kit Documentation）](https://github.github.io/spec-kit/quickstart.html) ／ [コマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates/commands)
[^2]: [Use custom instructions in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
[^3]: カスタム指示のファイルを更新するのは、追加で導入する拡張機能 agent-context だけである（11.2）。[Coding Agent Context Extension（github/spec-kit）](https://github.com/github/spec-kit/blob/main/extensions/agent-context/README.md)
[^4]: [How to adopt Spec Kit in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/existing-projects.html)
[^5]: この原則でも、見出しはテンプレートのとおり英語のままである。見出しも日本語にするには、テンプレートを差し替える。1つのプロジェクトだけなら `.specify/templates/overrides/` に置き、複数のプロジェクトで使うならプリセットにする。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
