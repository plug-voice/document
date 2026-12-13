# 3. Markdown のメリット・デメリット

## 3.1 メリット

<div class="key-message" markdown>

Markdown のメリットは、**AI との親和性が高い**ことである。

</div>

### 各社の推奨

AI を提供する各社は、AI に渡す文章の構造を Markdown で表すことを勧めている。

| 企業 | 記述 |
| --- | --- |
| OpenAI | Markdown の見出しと箇条書きは、プロンプトの区切りと階層をモデルに伝えるのに役立つ[^1] |
| Anthropic | 指示は、Markdown の見出しと箇条書きでまとめる。整理された節は、詰めて書いた段落より Claude が従いやすい[^2] |
| Microsoft | 主要な LLM は、指示しなくても応答に Markdown を使うことが多い。これは、大量の Markdown の文章で学習し、よく理解していることを示唆している[^3] |

### ほかの形式との比較

AI に渡すコンテキストの形式として Word、Excel、テキストファイル、HTML と比べると、次の3点をすべて満たすのは Markdown である。

<div class="rows-focus marks" markdown>

| 形式 | 変換不要 | 構造表現 | トークン効率 |
| --- | :---: | :---: | :---: |
| Word、Excel | <span class="no">×</span> | ○ | <span class="no">×</span> |
| テキストファイル | ○ | <span class="no">×</span> | ○ |
| HTML | ○ | ○ | <span class="no">×</span> |
| **Markdown** | ○ | ○ | ○ |

</div>

- **変換不要**：Word や Excel と違い、AI が読み取る前の変換が要らない。変換では、図やグラフが欠落することがある[^4]
- **構造表現**：テキストファイルと違い、見出しや箇条書きの記号で、文書の区切りと階層を AI に伝えられる[^5]
- **トークン効率**：HTML や Word、Excel と違い、タグが要らないので、同じ内容を少ないトークン数で渡せる[^6]。トークンは、コンテキストウィンドウの上限（1.2）を数える単位である

<div class="bars" markdown>

| 形式 | トークン数 |
| --- | --- |
| HTML | <meter value="16180" max="16180"></meter> 16,180 |
| Markdown | <meter value="3150" max="16180"></meter> 3,150 |

</div>

<div class="supplement" markdown>

トークン数は、ある Web ページを、HTML のままの場合と Markdown に変換した場合とで比べた例[^7]。

</div>

Markdown はテキスト形式なので、AI が書き換えた箇所を、差分表示で行単位で確認できる。

## 3.2 デメリット

| デメリット | 説明 | 対処 |
| --- | --- | --- |
| 複雑な表が書きにくい | 表の記法に、セルを結合する書き方がない。セルの中に箇条書きを書けない[^8] | 表の部分を HTML で書く |
| デザインの表現力が低い | 文字色、文字の大きさ、フォント、背景色、余白などを指定する記法がない | HTML 化する（7章） |

## 3.3 向き・不向き

<div class="grid" markdown>

!!! success "向いている文書"

    - 文章と図が中心の仕様書や設計書
    - 手順書、議事録、README

!!! failure "向いていない文書"

    - 様式の決まった帳票
    - セル結合の多い表
    - 計算を含む表

</div>

[^1]: [Prompt engineering（OpenAI API Docs）](https://developers.openai.com/api/docs/guides/prompt-engineering)の「Message formatting with Markdown and XML」
[^2]: [How Claude remembers your project（Claude Code Docs）](https://code.claude.com/docs/en/memory)
[^3]: [MarkItDown（Microsoft）の README「Why Markdown?」](https://github.com/microsoft/markitdown)
[^4]: [File inputs（OpenAI API Docs）](https://developers.openai.com/api/docs/guides/file-inputs)
[^5]: [Using custom instructions to unlock the power of Copilot code review（GitHub Docs）](https://docs.github.com/en/copilot/tutorials/customize-code-review)
[^6]: Word や Excel のファイルの中身は XML である（[Open XML SDK for Office について（Microsoft Learn）](https://learn.microsoft.com/ja-jp/office/open-xml/about-the-open-xml-sdk)）。4章の画面に使った UART 通信仕様で数えると、文書全体は Markdown で 113 トークン、Word の XML で 1,576 トークン。表の部分は Markdown で 44 トークン、Excel の XML で 411 トークン。pandoc と openpyxl で変換し、OpenAI のトークナイザー（o200k_base）で数えた
[^7]: [Introducing Markdown for Agents（Cloudflare Blog）](https://blog.cloudflare.com/markdown-for-agents/)
[^8]: [GitHub Flavored Markdown Spec の「Tables (extension)」](https://github.github.com/gfm/#tables-extension-)
