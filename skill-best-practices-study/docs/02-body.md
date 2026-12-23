# 2. 本文

SKILL.md の本文には、AI が知らないことだけを書き、失敗しやすい作業ほど細かく指示する。

## 2.1 簡潔さ

SKILL.md の本文は、スキルを使うたびにコンテキストウィンドウに入るので、AI が知っている説明は書かない[^1][^9]。

<picture>
  <source media="(max-width: 600px)" srcset="img/concise-narrow.png 2x">
  <img src="img/concise.png" alt="SKILL.md の本文の悪い例と良い例。悪い例は、cppcheck がどのようなツールか、指摘をどう修正するか、修正した後に何を確認するかを7行で説明していて、116トークンになる。AI が知っている説明がほとんどである。良い例は「python scripts/analyze.py を実行し、指摘の一覧を取得する」で、19トークン。AI が知らないことだけを書いている">
</picture>

文ごとに「この文がないと、AI は間違えるか」を考え、間違えないなら消す[^2]。

## 2.2 指示の細かさ

AI が知らない作業でも、すべてを細かく書く必要はない。条件が少し違うだけで失敗する作業は手順を固定し、やり方がいくつもある作業は AI に任せる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/freedom-narrow.png 2x">
  <img src="img/freedom.png" alt="作業ごとの指示の細かさ。左ほど細かく指示し、右ほど AI に任せる。解析の実行は、条件が1つ違うと指摘の一覧が変わってしまうので、「python scripts/analyze.py を実行する」のようにコマンドを固定する。逸脱の記録は、形式がそろえばよく、理由は指摘ごとに違うので、記録の例を示す。コードの修正は、直し方がいくつもあり、コードを読んで選ぶので、「ログの1行は、16バイト以内にする」のように守る条件だけを書く">
</picture>

## 2.3 指示の理由

守る条件に理由を添えると、AI は条件に合う直し方を選べる[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/reason-narrow.png 2x">
  <img src="img/reason.png" alt="守る条件の悪い例と良い例。悪い例は「絶対に、LOG_TEXT_LEN を変更しないこと。」で、何のための決まりかがわからない。良い例は「ログの1行は、終端文字を含めて16バイト以内にする。ログを受け取る検査装置の受信バッファが16バイトのため、LOG_TEXT_LEN を広げると、検査装置が2行目以降を読めなくなる。」で、書式を縮めればよいと判断できる">
</picture>

「絶対に」などの強い語は、AI が関係のない場面にまで決まりを当てはめる原因になるので、使わない[^3]。

理由を書いても、AI が必ず守るとは限らない[^4]。守られないと困る決まりは、CI でも確認する。

## 2.4 間違えやすい点

AI が間違えたことは、SKILL.md の「間違えやすい点」に1項目ずつ足す[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/gotcha-narrow.png 2x">
  <img src="img/gotcha.png" alt="AI の間違いを SKILL.md に足す例。AI が、battery_log.h の関数の宣言に const を付けた。SKILL.md の「間違えやすい点」に、「src/ のヘッダーにある関数の宣言は変更しない。ほかの製品のプロジェクトも、同じヘッダーを使っているためである。宣言の変更が必要な指摘は、逸脱にする」という1項目を足す">
</picture>

## 2.5 出力の例

報告や記録の形式は、文で説明せずに、例を1つ示す[^1]。

```markdown title="references/deviation.md（一部）"
指摘：`src/battery.c:53 [style] variableScope`

`docs/deviations.md`：

| D-001 | src/battery.c | battery_mv_to_percent | variableScope | 変数は関数の先頭で宣言する決まりのため | 2026-10-05 |
```

## 2.6 避ける書き方

次の書き方は、AI が迷う原因になるので避ける[^1]。

<div class="fit-narrow" markdown>

| 避ける書き方 | 悪い例 | 良い例 |
| --- | --- | --- |
| 選択肢を並べる | cppcheck か clang-tidy で解析する | cppcheck で解析する |
| 用語を混ぜる | 指摘、警告、エラーを混ぜて使う | 「指摘」にそろえる |
| 時期で変わる内容を書く | 2027年3月までは、旧形式で記録する | 今の形式だけを示す |

</div>

<div class="key-message" markdown>

本文には、**AI が知らないこと**と間違えやすいことだけを、理由と例を添え、用語をそろえて書く。手順を固定するのは、失敗しやすい作業だけにする。

</div>

[^1]: [スキル作成のベストプラクティス（Claude Platform Docs）](https://platform.claude.com/docs/ja/agents-and-tools/agent-skills/best-practices)
[^2]: [Best practices for skill creators（Agent Skills）](https://agentskills.io/skill-creation/best-practices)
[^3]: Claude についての説明。[Rethinking Claude Code best practices（claude.dev）](https://claude.dev/blog/rethinking-claude-code-best-practices/)
[^4]: [Understand agent customization（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/concepts/customization)は、スキルを使っても、AI がすべての指示に従うとは限らないとしている
[^9]: トークン数は、tiktoken の `o200k_base` で数えた値
