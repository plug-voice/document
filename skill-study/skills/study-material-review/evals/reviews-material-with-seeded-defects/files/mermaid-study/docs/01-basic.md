# 1. 基本の記法

フローチャートは、ノードと矢印をテキストで書くだけで描ける[^1]。

## 1.1 宣言とノード

`flowchart` に向きを添えて宣言し、ノードを矢印でつなぐ。

````markdown
```mermaid
flowchart TD
    A[受信割り込み] --> B[データレジスタを読む]
    B --> C[バッファに格納]
```
````

```mermaid
flowchart TD
    A[受信割り込み] --> B[データレジスタを読む]
    B --> C[バッファに格納]
```

`A[...]` の `A` は ID で、`[...]` の中が箱に表示される文字である。

Mermaid を使うと、AI が自分で図を修正することができます[^2]。

| 向き | 流れる方向 |
| --- | --- |
| `TD` | 上から下 |
| `LR` | 左から右 |

## 1.2 ノードの形

ノードは、括弧の種類で形が変わる。

| 記法 | 形 | 使いどころ |
| --- | --- | --- |
| `A[処理]` | 四角 | 処理 |
| `A([開始])` | 角の丸い横長 | 開始と終了 |
| `A{条件}` | ひし形 | 分岐 |

```mermaid
flowchart LR
    S([開始]) --> P[データを読む] --> E([終了])
```

<div class="key-message" markdown>

フローチャートは、**`flowchart`、ノード、`-->` の3つで書ける。**

</div>

[^1]: [Flowcharts Syntax（Mermaid）](https://mermaid.js.org/syntax/flowchart.html)
[^2]: [Mermaid Live Editor の使い方（Mermaid）](https://mermaid.js.org/intro/no-such-page-xyz.html)
