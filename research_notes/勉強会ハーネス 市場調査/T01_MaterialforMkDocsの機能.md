# T01：Material for MkDocs の機能（入り口の資料の学びやすさに効くもの）

調査日：2026-12-31。対象：Material for MkDocs 9.8.3（2026-12-17 リリース）。公式リポジトリのコミット e75166e（2026-12-25）の docs とソースを読み、手元で実際にビルドして確かめた [1][17]。

注意：このターンは WebSearch の回数の上限に達していて、**検索は0回**である（指示の「12回以上」は満たしていない）。既知の URL を直接開く方法と、公式リポジトリの clone と、実機の代わりの Chromium（幅390px）での実験で調べた。反対の証拠の網羅的な探索はできていない。

実験の番号（実験A〜E）は、[17] の中の区分である。

---

## 1. 要点（ハーネスの設計に使える順）

1. **mermaid の横長の図は、スマートフォンで読めない。** 6個の箱を横に並べた `flowchart LR` は、幅390pxで字の実効の大きさが約3.9px、同じ内容の `TD` は16pxだった。PC（本文幅688px）でも図の高さは37pxで、読めなかった。（検証：同じ図を再測定すると、PC での高さは約33px、字の実効の大きさは約7.6px だった。「37px」は再現しない。390px の 3.9px と 16px は再現した。）この大きさは機械で測れる。[17 実験A・B][4]
2. **mermaid の図は glightbox で拡大できない。** Material は図を閉じた Shadow DOM に描くため、拡大の対象は画像（`img`）だけである。（検証：閉じた Shadow DOM と、拡大の対象が `img` だけであることは別の事実で、因果ではない。mkdocs-glightbox はビルド時に HTML の `img` だけを囲むので、ブラウザで後から描く mermaid は、Shadow DOM が開いていても対象にならない。結論は変わらない。）「小さければ拡大すればよい」は mermaid では成り立たない。[6][8][17 実験A]
3. **用語のツールチップ（`abbr`）は、日本語の文中ではほとんど効かない。** `MCPサーバー`、`AIのコンテキスト`、`フックは` は一致しなかった。前後が空白か約物のときだけ一致する。Python-Markdown の実装が `(?<!\w)…(?!\w)` で、日本語の文字も `\w` だからである。ビルドはエラーも警告も出さない。[7][17 実験A・B]
4. **ツールチップと折りたたみには、なくても読める内容だけを入れる。** NN/g と MDN は、必要な情報をツールチップや `title` に頼らず、本文に書くように勧めている。用語は、最初に出る所で本文に意味を書くのが先である。[10][9][14]
5. **囲み（admonition）は1節に1個まで、連続させない。** GitHub の文体ガイドと Google の文体ガイドが、同じ方向の制限を書いている。個数なので、機械で判定できる。[12][13]
6. **タブは「読者が片方しか使わないもの」だけに使う**（OS別、ツール別の手順）。比較させる内容をタブにしない。比較は表か1画面に並べる。[11]
7. **Material for MkDocs は 2027-05-05 で保守が終わる。** 後継の Zensical は `mkdocs.yml` を読めるが、`hooks` は対応外で、実験では警告なしに無視された。新しいハーネスは、独自のフックや Jinja の上書きに依存しないほうがよい。[15][16][18][19][17 実験E]
8. **共通化は `INHERIT` でできるが、リスト（`theme.features` など）は追記ではなく置き換えになる。** 子で1項目を足すと、親の項目がすべて消えた。[20][17 実験D]
9. **日本語の検索は、`language: ja` だけで実用になる。** 追加の設定は要らない。ただし語の区切りに依存する（「込み」では「組込み」が見つからない）。[5][17 実験A]
10. **読了時間の自動計算は、ブログのページ専用で、日本語では不正確だと公式が書いている。** 入り口の資料では使わず、手で書くか自作の数え方にする。[2]

---

## 2. わかったこと

### 問い1：入り口の資料に効く機能と設定例

#### (a) 章の要約の枠と、折りたたみ（admonition / details）

設定は `admonition`、`pymdownx.details`、`pymdownx.superfences` の3つである [1 reference/admonitions.md]。`!!! abstract "題"` が常に開いた枠、`??? note "題"` が閉じた折りたたみ、`???+` が開いた折りたたみになる。

公式は囲みを "side content without significantly interrupting the document flow"（文章の流れを大きく切らない補足の内容）のためのものと説明している [1]。本筋を入れる場所ではない。NN/g は折りたたみについて "Avoid hiding any crucial information within the collapsed panels."（重要な情報を閉じた中に隠さない）と書き、読者がほとんど全部を読む長い記事では、折りたたみは害になるとしている [9]。

悪い例と良い例（日本語）：

```markdown
悪い例（題が中身を言っていない。必須の手順が閉じている）
??? note "補足"
    最初に `claude` を実行して、ログインする。

良い例（手順は本文に出す。閉じるのは、飛ばしても困らない内容だけで、題で中身がわかる）
最初に `claude` を実行して、ログインする。

??? info "社内のプロキシを通す場合の設定"
    …
```

章の要約の枠の例：

```markdown
!!! abstract "この章を読むと、できること"
    - フックを使うと、AI が編集したファイルに整形ツールが自動でかかる
    - 設定ファイルは1つで、10行以内
```

悪い例は「フックの概要と活用」のような名詞の連なり、良い例は「誰が何をするとどうなるか」の文である（現状分析の3に対応。Material の機能ではなく、書き方の提案）。

#### (b) 用語のツールチップ（abbr、用語集）

公式の方法は、`abbr` と `pymdownx.snippets` の `auto_append` で、用語の定義を1つのファイルにまとめ、全ページに付ける [1 reference/tooltips.md]。`content.tooltips` を有効にすると、テーマのツールチップで表示される（公式は experimental と表示）。

```yaml
theme:
  features: [content.tooltips]
markdown_extensions:
  - abbr
  - attr_list
  - pymdownx.snippets:
      auto_append: [includes/abbreviations.md]
```

**実験の結果（日本語では期待どおりに動かない）** [17 実験A・B]：定義は `*[MCP]:`、`*[フック]:`、`*[CI]:`、`*[コンテキスト]:`。

| 本文 | 一致 |
| --- | --- |
| `MCP サーバー`（半角空白あり） | した |
| `MCPサーバー` | しない |
| `AIのコンテキストが` | しない |
| `フックは、` | しない |
| `フック（`、`「フック」`、`フック。` | した |
| `CIで動く` | しない |

原因は、実装の正規表現 `(?<!\w)(?:語)(?!\w)` である [7]。

なお、Material の `content.tooltips` がある状態で、幅390pxのエミュレーションで `abbr` をタップすると、ツールチップは表示された [17 実験A]。ただし NN/g は、タッチ端末ではホバー式のツールチップは基本的に使えず、"Important information should always be on the page."（重要な情報は常にページ上に置く）としている [10]。MDN も、略語は最初の出現で本文に書き下すことを勧める [14]。

悪い例と良い例：

```markdown
悪い例：MCPを使うと、外部ツールと接続できる。
        （MCP の意味はツールチップだけにある。しかも日本語に続くので表示もされない）
良い例：MCP（AI を外部のツールにつなぐ共通の規約）を使うと、AI が社内の課題管理ツールを読めるようになる。
```

日本語で自動のツールチップが要る場合は、`hooks:` で最初の出現を `<abbr>` に囲むスクリプトが作れる（下の 3-4。MkDocs では動くことを確認した。Zensical では動かない）。

#### (c) annotations と code annotations

本文では `{ .annotate }` を付けた段落に `(1)` を書き、直後の番号リストが吹き出しになる。コードでは `content.code.annotate` を有効にして、コメント内に `# (1)!` と書く [1 reference/annotations.md]。実験では、コードの行末に印が出た [17 実験A]。制限は、**表の中では動かない**ことである（公式の Known limitations）[1]。

使いどころの案：設定ファイルの各行の意味を、コードを崩さずに日本語で足す。コピーしても説明が混ざりにくい。ただし、押さないと読めないので、「これを変えないと動かない」という内容は本文に書く。

#### (d) content tabs

`pymdownx.tabbed`（`alternate_style: true`）で有効にする。`content.tabs.link` を付けると、同じ名前のタブが全ページで連動する [1 reference/content-tabs.md]。

NN/g は、読者が別のタブの内容を同時に見る必要がないときに使い、比較させるときは使わないとしている。"users must repeatedly switch between tabs to compare or reference information"（比較のたびに切り替えることになる）[11]。

- 良い例：`=== "Windows"` / `=== "macOS"` / `=== "Linux"` の導入手順
- 悪い例：`=== "フック"` / `=== "スキル"` / `=== "サブエージェント"`（使い分けを比べさせる内容。表にする）

#### (e) grids

`attr_list` と `md_in_html` で、`<div class="grid cards" markdown>` の中に箇条書きを書くと、カードになる。画面が狭いと1列になる [1 reference/grids.md]。公式は experimental と表示している。最初のページに「これは何か／なぜ要るのか／どう始めるのか」の3枚を置き、各章へのリンクにする使い方が考えられる（提案。効果を測った研究は未確認）。3つの答え自体は、カードに入れなくても本文の先頭に書ければよい。

#### (f) 次へのリンクと navigation

`navigation.footer` で前後のページへのリンクが出る [1 setup/setting-up-the-footer.md]。日本語の設定では「次」と章の題が表示された [17 実験A]。章の題がそのまま表示されるので、題が「次に何がわかるか」を言っているほど効く。キーボードの `n`、`p` でも移動できる [1]。

`navigation.tabs` と `navigation.sections` が効くのは幅1220pxより広い画面だけで、モバイルでは変わらない [1 setup/setting-up-navigation.md]。10ページ未満の資料には、どちらも要らないと考える（推測）。`navigation.path`（パンくず、9.7.0、experimental）は小さい画面向けと公式が説明している [1]。`navigation.top` は「上へ戻る」ボタンである。

#### (g) 画像の拡大（glightbox）

```yaml
plugins:
  - search      # plugins を書くと既定の search が外れるので、必ず残す
  - glightbox
```

公式の推奨の方法で、別パッケージ `mkdocs-glightbox` を入れる [1 reference/images.md][8]。実験では `img`（SVG ファイル）にはリンクが付いた。mermaid には付かない [17 実験A]。

拡大は「読めない図を直す」手段ではない。幅1200の SVG に24pxで書いた字は、幅390pxの画面では約7px相当になった [17 実験A のスクリーンショット]。元の図の横幅を小さくするほうが先である。

#### (h) mermaid

設定は `pymdownx.superfences` の `custom_fences` で、テーマが色とフォントを合わせる。色の調整の対象はフローチャート、シーケンス図、クラス図、状態図、ER図の5種で、pie や gantt などは "don't work well on mobile"（モバイルでうまく表示されない）ため勧めないと公式が書いている [1 reference/diagrams.md]。mermaid 本体は `unpkg.com/mermaid@11` から実行時に読み込む [6]。社内の閉じた網で配る場合は注意が要る。

実験の結果（幅390px、本文の字は16px）[17 実験B]：

| 図 | 図の元の幅 | 字の実効の大きさ |
| --- | --- | --- |
| 6箱の `flowchart LR` | 1457 | 3.9px |
| 同じ内容の `flowchart TD` | 252 | 16px |
| 参加者4の `sequenceDiagram` | 865 | 6.6px |
| `LR` に `useMaxWidth: false` | 1457 | 16px（ただしページ全体が横に広がる） |

最後の方法は、CSS `.md-typeset div.mermaid { overflow-x: auto; }` を足すと、図の中だけの横スクロールになった（ページ幅が1473pxから390pxに戻った）[17 実験C]。

#### (i) 読了時間

読了時間の表示は blog プラグインの投稿用である。公式は "Reading time computation currently does not take segmentation of Chinese, Japanese and Korean characters into account." と書き、`readtime` を手で指定するように勧めている [2]。blog でない資料では、本文に「約25分で読めます」と書けばよい。日本語の1分あたりの文字数の根拠は、今回は確かめられなかった（6章）。

#### (j) 日本語の検索

`language: ja` にすると、検索の言語が自動で `ja` になり、ブラウザ側で TinySegmenter が日本語を区切る [2 plugins/search.md][5]。区切り文字の既定値には、全角の空白と「、。，．」が含まれた [17 実験A]。「ソフトウェア」「割り込み」「状態遷移の遷移」「静的解析」「コンテキスト」などは見つかった。「込み」は見つからなかった。`search.highlight`、`search.suggest` は任意である。20〜30分の資料では、検索は学びやすさの主な要素ではないと考える（推測）。

### 問い2：複数の資料で、テーマと CSS を共通にする方法

方法は次の2つを組み合わせる。

1. `INHERIT`：共通の `base.yml` を各資料の `mkdocs.yml` が読む [20]。
2. `theme.custom_dir`：共通の CSS と画像を置き、`extra_css` で指す [3]。

```yaml
# common/base.yml
theme:
  name: material
  language: ja
  custom_dir: ../common/overrides   # 各資料のフォルダから見た相対パス
  features:
    - navigation.footer
extra_css:
  - assets/stylesheets/common.css   # common/overrides/assets/stylesheets/common.css
markdown_extensions:                # 合成させるには、リストでなくマッピングで書く
  admonition: {}
  pymdownx.details: {}
```

```yaml
# 資料A/mkdocs.yml
INHERIT: ../common/base.yml
site_name: 資料A
```

この構成で、MkDocs 1.6.1 と Zensical 0.1.8 の両方で、共通の CSS が出力に入った [17 実験D・E]。

注意点（公式の原文は "you cannot append items to a list. You must redefine the entire list."）[20]：

- 子で `theme.features` に `content.tooltips` だけを書くと、親の `navigation.footer` は消えた [17 実験D]。子では features を書かない決まりにする。
- `markdown_extensions` と `plugins` を合成するには、マッピングの書き方が必要である [20]。
- パスは書き換えられない。パスは「主の設定ファイル（子）」からの相対になる [20]。資料のフォルダを同じ深さにそろえる。

テンプレートを上書きする場合は、`partials` の置き換えより、`main.html` のブロックの上書きが公式の推奨である [3]。ただし Zensical は Jinja でなく MiniJinja で、Python の関数を呼べない [18]。上書きは最小にする。

### 問い3：使いすぎの害

| 機能 | 害 | 制限の案（根拠） |
| --- | --- | --- |
| 囲み | 目立たなくなる。本文の外は読み飛ばされる | 1節に1個まで、連続させない [12]。まず本文で書いてみる [13] |
| 折りたたみ | 全部読む読者には手数が増え、見落としが出る。印刷もしにくい | 飛ばしてよい内容だけ [9] |
| タブ | 比較できない。非表示の側が読まれない | 排他の選択肢だけ [11] |
| ツールチップ | タッチ端末で気づきにくい | 理解に必須の説明を入れない [10][14] |
| annotations | 押さないと読めない。表では動かない | 必須でない補足だけ [1] |
| grids、アイコン | 装飾になりやすい | 最初のページの道案内だけ（提案） |

Google の原文は "Don't use too many notices." と "Where possible, avoid grouping two or more notices together."（囲みを多用しない。2つ以上を続けて置かない）である [13]。GitHub は "Do not use consecutive alerts, or more than one alert per section." と書き、囲みが数文を超えるか箇条書きが要るときは、見出しのある節にするとしている [12]。

悪い例と良い例：

```markdown
悪い例（囲みが続く。本文が囲みに入っている）
!!! note
    フックは便利です。
!!! tip
    設定は簡単です。
!!! warning
    注意して使ってください。

良い例（本文で書き、本当に事故になる1点だけを囲む）
フックを使うと、AI がファイルを編集するたびに、整形ツールが自動で動く。

!!! warning "フックのコマンドは、あなたの権限で実行される"
    他の人が作った設定は、中のコマンドを読んでから使う。
```

### 問い4：スマートフォンでの表示の調整

- **図**：縦向き（`TD`）を標準にする。参加者が多いシーケンス図は分割する。上の表の実測を参照 [17]。
- **表**：4列の表は、幅390pxで表の中の横スクロールになった（434px対390px）[17 実験A]。右端の列は、スクロールしないと見えない。比較の表は3列以内を目安にする（提案）。
- **囲みの横並び**（`inline end`）と画像の回り込みは、狭い画面では全幅に戻る [1]。
- **grids** は狭い画面で1列になる [1]。
- **目次とナビ**：モバイルではサイドバーが隠れるので、章の先頭の要約と、末尾の次へのリンクが、位置を知る手段になる（実験の画面からの判断）[17]。
- **行間など**は `extra.css` で `.md-typeset` を調整する [3]。本文は390pxで16pxだった（Material の classic）[17]。Zensical の既定の見た目では15pxで、同じ見た目にするには classic を選ぶ [18][17 実験E]。

---

## 3. ハーネスへの使い方

### 3-1. テンプレートの `mkdocs.yml`（最初から入れる最小の構成）

現在のスキルのテンプレート（`study-material/assets/template/mkdocs.yml`、読み取りのみ）には、`admonition`、`pymdownx.details`、`pymdownx.tabbed`、glightbox がない。次を基本にする案である。

```yaml
use_directory_urls: false
theme:
  name: material
  language: ja
  features:
    - navigation.footer
    - navigation.top
    - content.code.copy
    - content.code.annotate
    - content.tabs.link
plugins:
  - search
  - glightbox
markdown_extensions:
  admonition: {}
  pymdownx.details: {}
  pymdownx.highlight: {}
  pymdownx.superfences:
    custom_fences:
      - name: mermaid
        class: mermaid
        format: !!python/name:pymdownx.superfences.fence_code_format
  pymdownx.tabbed: {alternate_style: true}
  attr_list: {}
  md_in_html: {}
  tables: {}
```

依存の版は固定する（例：`mkdocs-material==9.8.3`、`mkdocs==1.6.x`）。MkDocs 2.0 は Material と非互換だと開発元が説明している [19]。`abbr` は入れない（日本語で黙って失敗するため）。

### 3-2. 書き手への指示文の案

> ## ページの部品の使い方
> - 用語は、最初に出る文で、本文に意味を書く。例：「MCP（AI を外部のツールにつなぐ共通の規約）」。ツールチップ、注、折りたたみだけに意味を置かない。
> - 章の先頭に `!!! abstract "この章を読むと、できること"` を1つ置き、2〜3項目を「〜すると、〜できる」の文で書く。
> - 囲みは、1つの `##` の節に1個まで。続けて置かない。事故や手戻りにつながる注意だけを `warning` にする。
> - 折りたたみには、飛ばしても次の手順が失敗しない内容だけを入れる。題は、中身がわかる文にする。「補足」「詳細」は使わない。
> - タブは、読者がどれか1つだけを使う場合（OS、ツール）に使う。比べて選ばせる内容は表にする。
> - 図は縦向き（`flowchart TD`）で書く。シーケンス図の参加者は3まで（それ以上は図を分ける）。（検証：参加者3は、短いラベルでも幅390pxで約8.8px となり、3-3 のしきい値12px に届かない。参加者2は約12.7px。）

（参加者3までは、4で6.6pxになった実測からの提案。ラベルの長さで変わるので、最後は3-3の測定で判定する。）（検証：「3まで」は出典の実験に含まれない外挿で、再測定と合わない。）

### 3-3. 図と画面の検査（スクリプト。合否は数で判定できる）

ビルド後に Playwright で幅390px の画面を開き、次を測る。今回の実験で、この方法が動くことを確認した [17]。

1. mermaid：`Element.prototype.attachShadow` を差し替えて Shadow root を捕まえ、`実効の字の大きさ = 字の大きさ × min(1, 表示幅 ÷ viewBox の幅)` を計算する。12px未満は不合格（しきい値は提案）。
2. ページ全体の横はみ出し：`document.documentElement.scrollWidth > window.innerWidth` なら不合格。
3. 表：`.md-typeset__scrollwrap` の `scrollWidth > clientWidth` は警告。
4. スクリーンショットを保存し、編集役（別の AI）が画像として見る。

```js
// add_init_script
const o = Element.prototype.attachShadow; window.__r = [];
Element.prototype.attachShadow = function (i) { const s = o.call(this, i); window.__r.push(s); return s };
// evaluate
window.__r.map(s => { const v = s.querySelector('svg');
  const t = v.querySelector('.nodeLabel, text.messageText, text');
  return parseFloat(getComputedStyle(t).fontSize)
    * Math.min(1, v.getBoundingClientRect().width / v.viewBox.baseVal.width) })
```

現状分析の2（合格の条件に合わせて直す）への注意：この検査は「読めない図を落とす」だけに使い、合格を品質の証拠にしない。不合格の直し方の順も指定する（①縦向きにする ②箱を減らす ③図を分ける ④表にする）。字を小さくする、拡大に任せる、は認めない。

Markdown の側の静的な検査（正規表現で数えられる）：
- 1つの `##` の節に `!!!` と `???` が合わせて2個以上 → 指摘
- 折りたたみや囲みの題が「補足」「詳細」「注意」「ポイント」だけ、または題なし → 指摘
- `flowchart LR` で箱が4個以上 → 指摘（検証：再測定では、箱3個の LR も約8.6px（8字前後のラベル）、短いラベルなら約14.6px だった。個数だけでは判定できない。）

### 3-4. 日本語の用語ツールチップが必要な場合のフック（任意）

次の `hooks/glossary.py` は、各ページの最初の出現を `<abbr>` にする。実験で、`MCPサーバー`、`AIのコンテキスト`、`フックは` に一致し、`ウェブフック`、`PCI`、コード内は除外されることを確認した [17 実験D]。

```python
import html, re
GLOSSARY = {"MCP": "Model Context Protocol", "フック": "決まった時点で自動で動く処理"}
SKIP = {"a", "abbr", "code", "pre", "h1", "h2", "h3", "h4", "script", "style", "summary"}
CLASSES = [r"A-Za-z0-9_", r"ァ-ヶー", r"一-龠々"]  # 同じ字種が隣にあれば別の語とみなす

def _pattern(term):
    def side(ch, fmt):
        for c in CLASSES:
            if re.match(f"[{c}]", ch):
                return fmt.format(c)
        return ""
    return side(term[0], "(?<![{}])") + re.escape(term) + side(term[-1], "(?![{}])")

def on_page_content(content, **kwargs):
    left, depth, out = dict(GLOSSARY), 0, []
    for part in re.split(r"(<[^>]+>)", content):
        m = re.match(r"<(/?)([a-zA-Z0-9]+)", part)
        if m:
            if m[2].lower() in SKIP and not part.endswith("/>"):
                depth += -1 if m[1] else 1
        elif depth == 0 and part and left:
            rx = re.compile("|".join(_pattern(t) for t in sorted(left, key=len, reverse=True)))
            def repl(mm):
                title = left.pop(mm[0], None)
                return mm[0] if title is None else f'<abbr title="{html.escape(title)}">{mm[0]}</abbr>'
            part = rx.sub(repl, part)
        out.append(part)
    return "".join(out)
```

`mkdocs.yml` に `hooks: [hooks/glossary.py]` と `content.tooltips` を書く。限界：Zensical では無視される [18][17 実験E]。属性値に `>` を含む HTML には対応していない。本文に意味を書く決まり（3-2）の代わりにはならない。

### 3-5. 編集役・評価の基準の案

> - 最初のページだけを読んで、「これは何か」「なぜ要るのか」「最初に何をするか」を答えられるか。
> - 折りたたみ、タブの非表示側、ツールチップを一切開かずに読み、手順が最後まで通るか。通らなければ不合格。
> - 幅390pxのスクリーンショットで、図の字が本文と同じくらいの大きさで読めるか。
> - 各章の末尾の「次」の題を見て、次を読む理由がわかるか。

2番目は、部品に隠れた必須情報を見つける具体的な手順である（[9][10] を検査の形にした提案）。

---

## 4. 効かない、注意が要るという証拠

- **保守の終了**：Material の重大な修正は 2027-05-05 まで [16]。ビルドのたびに終了の警告が出る [17]。Zensical は 0.x 系で [16]、`hooks` は対応外 [18]。実験では、`hooks` を書いた設定は「No issues found」でビルドされ、`<abbr>` は0個だった [17 実験E]。glightbox は対応だが一部の設定は無視、search は `enabled` と `separator` だけが効く [21]。Zensical の日本語検索は、今回の小さい例では動いた（8語で確認。大きな資料では未確認）[17 実験E]。
- **MkDocs 本体**：開発元は、MkDocs 1.x は保守されておらず、2.0 は Material と非互換だと書いている [19]。これは競合製品を持つ側の説明である。
- **experimental の機能**：tooltips の改良版、grids、annotations の一部、navigation.path などは experimental の表示がある [1]。
- **ツールチップ**：NN/g の記事は2019年のもので、タッチ端末の前提がやや古い可能性がある [10]。Material ではタップで表示できた（エミュレーションのみ）[17]。それでも、押せると気づかれるかは確かめていない。
- **折りたたみ**：NN/g は、モバイルの長いページでは折りたたみが役立つ場合もあるとする [9]。一律の禁止ではない。
- **囲みの制限**：GitHub と Google の文体ガイドは実践の知見で、学習効果を測った研究ではない [12][13]。
- **拡大機能**：mermaid には効かない。画像にも、元の字が小さすぎる問題は残る [17]。
- **mermaid を画像にする案**（事前に SVG にして glightbox を使う）は、今回試していない。差分の管理やフォントの問題が出る可能性がある。
- **機能の追加は解決策ではない**：現状分析の指摘の中心は日本語、構成、図である。ここで挙げた機能の多くは、それらを直接は直さない。効くのは、図の読めなさ（測定できる）と、情報の隠し方の誤り（決まりにできる）である。

---

## 5. 出典の一覧

| 番号 | 題名 | 著者・発行元 | URL | 発行日・更新日 | 今回 | 信頼度 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Material for MkDocs ドキュメント（reference/、setup/） | squidfunk | https://github.com/squidfunk/mkdocs-material/tree/master/docs | 2026-12-25 のコミット | 開いた（clone） | 高 |
| 2 | Built-in search plugin、Built-in blog plugin（readtime） | 同上 | https://squidfunk.github.io/mkdocs-material/plugins/search/ 、 https://squidfunk.github.io/mkdocs-material/plugins/blog/ | 同上 | clone の原稿を開いた | 高 |
| 3 | Customization | 同上 | https://squidfunk.github.io/mkdocs-material/customization/ | 同上 | clone の原稿を開いた | 高 |
| 4 | Diagrams | 同上 | https://squidfunk.github.io/mkdocs-material/reference/diagrams/ | 同上 | clone の原稿を開いた | 高 |
| 5 | 検索の worker のソース（ja で tinyseg を読み込む） | 同上 | https://github.com/squidfunk/mkdocs-material/blob/master/src/templates/assets/javascripts/integrations/search/worker/main/index.ts | 同上 | 開いた | 高 |
| 6 | mermaid の描画のソース（closed shadow root） | 同上 | https://github.com/squidfunk/mkdocs-material/blob/master/src/templates/assets/javascripts/components/content/mermaid/index.ts | 同上 | 開いた | 高 |
| 7 | Python-Markdown の abbr 拡張（3.11.5 の実装） | Python-Markdown | https://github.com/Python-Markdown/markdown/blob/master/markdown/extensions/abbr.py | 3.11.5 | インストールした版を読んだ（URL は未訪問） | 高 |
| 8 | mkdocs-glightbox | blueswen | https://github.com/blueswen/mkdocs-glightbox | 0.5.3 を使用 | 開いた | 中〜高 |
| 9 | Accordions on Desktop: When and How to Use | Huei-Hsin Wang / NN/g | https://www.nngroup.com/articles/accordions-on-desktop/ | 2023-07-30 | 開いた（要約モデル経由） | 中〜高 |
| 10 | Tooltip Guidelines | Alita Kendrick / NN/g | https://www.nngroup.com/articles/tooltip-guidelines/ | 2019-01-27 | 開いた（同上） | 中 |
| 11 | Tabs, Used Right | Evan Sunwall / NN/g | https://www.nngroup.com/articles/tabs-used-right/ | 2024-08-02（2026-09-02 確認） | 開いた（同上） | 中〜高 |
| 12 | Style guide（Alerts） | GitHub Docs | https://docs.github.com/en/contributing/style-guide-and-content-model/style-guide | 日付未確認 | 開いた（末尾の約5千字は未読） | 中〜高 |
| 13 | Notes and other notices | Google developer documentation style guide | https://developers.google.com/style/notices | 日付未確認 | 開いた | 中〜高 |
| 14 | abbr: The Abbreviation element | MDN | https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/abbr | 日付未確認 | 開いた | 高 |
| 15 | Zensical – A modern static site generator（2026年10月の追記あり） | squidfunk ほか | https://squidfunk.github.io/mkdocs-material/blog/2025/11/05/zensical/ | 2025-11-05、追記 2026-10 | clone の原稿を開いた | 高（開発元の説明） |
| 16 | Upcoming changes | Zensical | https://zensical.org/upcoming-changes/ | 2026-09-16、更新 2026-11-05 | 開いた | 高 |
| 17 | 本調査の実験（下の表） | 本調査 | ローカル：/tmp/claude-0/s/479490131189/scratchpad/work/T01/ | 2026-12-31 | 実施 | 中（1環境、小さい例） |
| 18 | Migration from MkDocs | Zensical | https://zensical.org/docs/compatibility/mkdocs/migration/ | 日付なし（© 2025-2026） | 開いた | 高 |
| 19 | What MkDocs 2.0 means for your documentation projects | squidfunk ほか | https://squidfunk.github.io/mkdocs-material/blog/2026/02/18/mkdocs-2.0/ | 2026-02-18、更新 2026-10-02 | clone の原稿を開いた | 中（利害関係者） |
| 20 | Configuration（Configuration Inheritance） | MkDocs | https://www.mkdocs.org/user-guide/configuration/ | 日付未確認 | 開いた | 高 |
| 21 | Plugins compatibility | Zensical | https://zensical.org/docs/compatibility/mkdocs/plugins/ | 日付未確認 | 開いた | 高 |

[17] の区分（MkDocs 1.6.1、Material 9.8.3、glightbox 0.5.3、Chromium の390×844エミュレーションと1280×900）：

| 実験 | 内容 | 主なファイル |
| --- | --- | --- |
| A | abbr、検索、glightbox、表、画像、フッター | work/T01/site1/ |
| B | mermaid の4種類の字の大きさ、abbr の境界 | work/T01/site2/ |
| C | 横スクロールの CSS | work/T01/site2/ |
| D | 用語のフック、INHERIT と custom_dir | work/T01/site3/、work/T01/multi/ |
| E | Zensical 0.1.8 で同じ例をビルド | work/T01/z1/、z3/、zm/ |

---

## 6. 調べきれなかったこと

- WebSearch が使えなかったため、次は探せていない：部品の使いすぎと学習効果の研究、日本語の実践者の記事、Material の機能への不満の報告、glightbox や `abbr` の日本語の問題の既存の報告や回避策。
- 日本語を黙読する速さ（1分あたりの文字数）の一次研究。IReST の論文のページは開けなかった（iovs は403、PubMed は確認画面）。
- 実機のスマートフォン、Safari、ダークモードでの表示。実験の環境の日本語フォントは代替のもので、実際の Noto Sans JP とは幅が少し違う可能性がある。
- Zensical でのツールチップのタップ表示（今回の確認方法では取得できず、未確認）。Zensical の大きな資料での日本語検索の質。
- mermaid を事前に画像にする方法。
- 印刷や PDF にした場合の折りたたみとタブ。

## 検証

検証日：2026-12-31。出典を開き直し、実測の主張は手元で再測定した（Material 9.8.3、幅390px と 1280px の Chromium）。

| 主張 | 出典 | 判定 | 補足 |
| --- | --- | --- | --- |
| 横長の mermaid はスマートフォンで読めない（要点1） | [17 実験A・B] | 一部だけ確認できた | 390px の 3.9px、16px、6.6px は再現。PC の高さは37px でなく約33px |
| mermaid は glightbox で拡大できない（要点2） | [6][8] | 一部だけ確認できた | closed の Shadow DOM と `img` のみが対象であることは確認。理由のつなぎ方が違う |
| `abbr` は日本語の文中で一致しない（要点3） | [7][17] | 確認できた | 正規表現を確認し、8例を再実行して同じ結果。警告が出ない点は再確認していない |
| 必須の情報をツールチップに入れない（要点4） | [10][14] | 確認できた | MDN は、本文で書き下せない場合だけ `title` を使うとする |
| 囲みは1節に1個まで、連続させない（要点5） | [12][13] | 確認できた | 「1節に1個」の数は GitHub だけ。Google は「多用しない、まとめない」 |
| タブは比較させる内容に使わない（要点6） | [11] | 確認できた | 同記事は、既定でないタブには補足の内容を置くようにとも書く |
| 保守は2027-05-05まで。Zensical は `hooks` 未対応（要点7） | [16][18] | 確認できた | 終わるのは重大な修正の提供。Zensical の再ビルドでも警告なしで `<abbr>` は0個 |
| `INHERIT` でリストは置き換えになる（要点8） | [20] | 確認できた | 公式の原文と一致 |
| 日本語検索は `language: ja` だけで使える（要点9） | [2][5] | 確認できた | `ja` で TinySegmenter を読むことを確認。検索語ごとの結果は再実行していない |
| シーケンス図の参加者は3まで（3-2） | [17 実験B] | 内容が違う | 参加者3は約8.8px で、12px の基準に不合格 |
