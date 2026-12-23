# 5. スクリプト

毎回同じ結果が必要な処理は、AI に任せずに、スクリプトにする。

## 5.1 スクリプトにする処理

やり方が1つに決まる処理はスクリプトにし、状況によって答えが変わる判断は AI に任せる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/script-or-ai-narrow.png 2x">
  <img src="img/script-or-ai.png" alt="スクリプトにする処理と、AI に任せる判断。スクリプトにするのは、条件が決まっている解析の実行と、抜けの有無が1つに決まる、計画と指摘の照らし合わせ。AI に任せるのは、コードとヘッダーの関係を読んで、修正するか逸脱にするかを決めることと、直し方がいくつもあるコードの修正。analyze.py のコードは、実行するだけならコンテキストに入らず、出力の指摘の一覧だけが入る">
</picture>

## 5.2 エラー

AI はエラーの文を読んで次の作業を決めるので、エラーには、原因と次にすることを書く[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/error-message-narrow.png 2x">
  <img src="img/error-message.png" alt="cppcheck がない環境でスクリプトを実行したときの、エラーの悪い例と良い例。悪い例は、19行の Traceback の最後に「FileNotFoundError: [Errno 2] No such file or directory: 'cppcheck'」と出力される。cppcheck がないとも、パスの誤りとも読める。良い例は「エラー: cppcheck が見つからない。インストールしてから、もう一度実行する」で、原因と次にすることがわかる">
</picture>

## 5.3 値の根拠

上限などの値には、AI が変えてよいかどうかを判断できるように、根拠をコメントで書く[^1]。

```python title="scripts/analyze.py（一部）"
# 1回に出力する件数。1件が約30トークンなので、50件で約1,500トークンになる
MAX_ITEMS = 50
```

## 5.4 出力の量

スクリプトの出力はコンテキストウィンドウに入るので、必要な項目だけを出力し、件数の上限も決める[^2][^9]。

<picture>
  <source media="(max-width: 600px)" srcset="img/output-size-narrow.png 2x">
  <img src="img/output-size.png" alt="cppcheck の出力のままの例と、analyze.py の出力の比較。cppcheck の出力のままだと、1件の指摘が何行にもわたり、例の6件で37行、465トークンになる。analyze.py は1件を1行にし、50件で打ち切って「残り 12 件は省略した。上の指摘から修正する」と出力する。例の6件で7行、172トークンになる">
</picture>

## 5.5 実行の指示

SKILL.md には、AI がスクリプトを迷わず実行できるように、次のことを書く[^1]。

<div class="fit-narrow" markdown>

| 書くこと | 例 |
| --- | --- |
| 実行するのか、読むのか | `python scripts/analyze.py` を実行する |
| 実行する場所 | プロジェクトのルートで実行する |
| 必要なツール | cppcheck と Python 3 を使う |
| パスの区切り | `\` ではなく `/` で書く |

</div>

<div class="key-message" markdown>

**毎回同じ結果が必要な処理**はスクリプトにし、AI が次の作業を決められる短い出力とエラーを返す。値の根拠はスクリプトに、実行のしかたは SKILL.md に書く。

</div>

[^1]: [スキル作成のベストプラクティス（Claude Platform Docs）](https://platform.claude.com/docs/ja/agents-and-tools/agent-skills/best-practices)
[^2]: [Using scripts in skills（Agent Skills）](https://agentskills.io/skill-creation/using-scripts)
[^9]: トークン数は、tiktoken の `o200k_base` で数えた値
