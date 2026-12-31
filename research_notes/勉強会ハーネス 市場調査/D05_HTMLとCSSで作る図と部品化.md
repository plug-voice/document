# D05 HTMLとCSSで作る図と部品化

調査日：2026-12-31。番号 [n] は末尾の出典一覧。「実験」は、今回、作業フォルダで MkDocs 1.6.1 + Material 9.8.3 + ヘッドレス Chromium 161 を使って確かめた結果です。

## 1. 要点（ハーネスの設計に使える順）

1. **図の第一の選択肢を「表か文」、第二を「HTML+CSS の型」、例外を「SVG」にする。** 図は、文章より理解が増えるときだけ使うという基準が、公的な手引きと図解スキルの両方にある [4][11]。
2. **AI に CSS や座標を毎回書かせない。** 型ごとのクラスを CSS に一度だけ用意し、AI は中の文字（HTML のリストや div）だけを書く。スライド生成の研究では、固定の枠を持つレイアウトで重なりを構造的に防いでいる [13]。図の HTML での直接の比較研究は見つからなかった。
3. **箱と文字は HTML、線や矢印が本質の図は SVG（または Mermaid）にする。** 一方向の「→／↓」だけなら CSS で足りる。分岐、合流、戻りの線は CSS で組まない [8][9][17][18]。
4. **現状の「SVG を PNG にした図」は、スマートフォンで字が小さい。** 実験（計算）では、このリポジトリの幅の狭い版の SVG 268件（複製を含む）のうち 256件で、最小の字が画面上 12px 未満、165件で 10px 未満でした。HTML の図は本文と同じ 16px でした（実験）。
5. **型の CSS は、人やAIが正しそうに書いても壊れる。** 実験で、Material の標準 CSS が `ol` の grid 指定を打ち消し、横並びのはずの4ステップが縦に積まれ、箱が接しました。横スクロールと字の大きさの検査は合格でした（実験）。型は配布前に画面で確かめて固定する。
6. **公開前に、描画した画面を2つの幅で確かめる。** 重なりやはみ出しは、文字だけを読むモデルや単純な検査では確実に拾えないという報告がある [14]。一方、画像を見る AI の判定も人と合わないという報告がある [15]。機械の検査（座標の測定）、画像の目視、の両方を使い、合格を「良い図」の証明にしない。
7. **HTML の図は、読み順を HTML の順にする。** grid の配置指定で見た目の順を入れ替えると、読み上げとキーボードの順がずれる [20]。矢印の記号を CSS の疑似要素だけで出すと、意味が伝わらない場合がある [21]。順序は `ol` で表す。
8. **日本語の箱の中の改行には `word-break: auto-phrase` を使う。** Chrome 119 以降で、`lang="ja"` の文節改行ができる [22]。実験でも改善しました。MDN では実験的な扱いです [23]。
9. **Material の grids／cards は「並べる」だけに使う。** 狭い画面で1列になる [1]。矢印や順序の表現はない。annotations は表の中で使えない [2]。
10. **画像にしないことは、アクセシビリティの原則にも合う。** 文字で実現できる見た目は画像にしない（WCAG 1.4.5）。ただし図は例外に入るため、「規格違反だから」という理由にはできない [5][6]。

## 2. わかったこと

### 問い1：画像（SVG、PNG）と比べた利点と欠点

| 観点 | HTML+CSS | SVG（本文に埋め込み） | SVG／PNG を img で読み込む |
| --- | --- | --- | --- |
| 狭い画面 | 折り返して1列にできる。字は16pxのまま（実験） | 全体が縮むので字も縮む | 同左。狭い版を別に作る手間がある |
| 文字の選択、検索 | できる | 多くの場合できる（今回は未検証） | できない |
| 直す手間 | Markdown の中の文字を直すだけ | 座標の調整が要る | 元を直して再出力 |
| 矢印、関係 | 一方向は簡単。分岐や戻りは苦手 | 得意 | 得意 |
| 印刷 | 印刷用の CSS が要る | 安定しやすい | 安定しやすい |
| テーマ（明暗） | CSS 変数で追従 | クラス指定なら追従 [10] | 2ファイル要る [19] |

根拠と補足：

- WCAG 1.4.5 は、文字で同じ見た目を作れるなら文字を使うことを求めます。利用者が字の大きさ、色、行間を変えられるからです。ただし図、グラフ、スクリーンショットは「画像の文字」の対象外です [5]。
- WCAG 1.4.10（320 CSS px で横スクロールなし）にも、図などの2次元の配置が必要な部分の例外があります。例外はその部分だけで、周りの文は折り返す必要があります [6]。
- SVG の `text` は自動で折り返さないため、配置を自分で書く必要があるという実践者の指摘があります（検索結果の要約で確認。原文は開いていないため信頼度は低い）[29]。
- Cloudflare の書き方ガイドは、図は PNG や JPEG でなく SVG を既定にし、Mermaid が合う場合は検索と修正がしやすいので使う、としています。暗い色版が必要な場合は、SVG 内の `prefers-color-scheme` でなく2ファイルを用意します（サイトの切り替えボタンに追従しないため）[19]。
- **反対の実例**：英国国家統計局（ONS）は、今も図を PNG で公開しています（"Publish as PNG for now"。長期の目標は SVG）（検証：引用符内の文は出典にありません。原文は "We currently publish all images as PNG. Our goal is to move towards the more accessible SVG format in the future." です。内容は同じです）。ただし、文章で足りるなら図にしない、幅640pxに収める、表示の字は16pt、代替テキスト必須、という条件が付いています [4]。
- 印刷：ブラウザは印刷時に背景色や背景画像を省くことがあります。`print-color-adjust` の既定は `economy` です [24]。色の塗りだけで区別する型は作らず、枠線と文字で区別します。実験の印刷表示（幅700px）では、枠線の箱と横並びのステップが残りました。狭い画面用の指定は `screen` に限っています。
- Material の annotations は、画面ではボタンの中に隠れ、印刷では番号付きのリストとして出ました（実験）。

**実測（実験）**：`llm-study` は、Python（978行の `make_svg.py`）で横長版と狭い版の SVG を作り、PNG にして `<picture>` で出し分けています。同じ内容を2回配置する作りです。狭い版は viewBox の幅が400で、360px の画面では約328pxに縮みます。字が10.5〜12なら、画面上は約8.6〜9.8pxです（計算）。

### 問い2：AI が図を作るときの部品の持たせ方

**公開されている実践例**

- Material の grids [1]：`attr_list` と `md_in_html` を有効にし、`<div class="grid cards" markdown>` でリストを囲むとカードになります。任意のブロックを並べる generic grid もあります。実験的機能の扱いです。後継の Zensical も同じ書き方を説明しています [3]。
- Starlight（別の文書ツール）は、Steps（番号付きリストを包むだけ）、Card、CardGrid を標準部品にしています（公式ページは未開封、検索結果で確認）[30]。「素の Markdown を部品で包む」設計は参考になります。
- html-house-style（Claude 用スキル、MIT、2026-10-22 更新）[10]：compare、steps、timeline などの部品を「名前で取り出す」コマンドがあり、本文はそれを置き換えて作ります。図は埋め込み SVG で、表示上の字が12px未満にならないことと、スマホで横スクロールしないことを合格条件にし、静的な検査 `check.mjs` を同梱しています。ブラウザがない場合は「描画していない」と明記して渡す手順です。
- diagram-design（スキル、2026-12-30 更新）[11]：図の種類ごとの参照ファイルと手本の HTML を持ちます。1図の節（ノード）は最大9、強調は1〜2、3列の表で同じことが言えるなら表、という決まりがあります。描く前に「図の種類と落とすもの」を短く示します。
- taildoc の PR（2026-11-24）[9]：AI が構造の図を縦長の固定 SVG で作り、スマホで折り返さなかったため、構造の図は HTML+CSS、SVG は数値のグラフと小さな接続線だけ、390/768/1280px で確認、に変えました。小さなリポジトリの1例です。

**研究の知見（スライドの例。文書の図ではない）**

- SlideGen：固定の枠を持つ19のレイアウトで重なりを構造的に防ぐと述べています（"prevent overlaps" by construction）。重なりの実測値は示されていません。文字のあふれは、文を圧縮して 5.3% から 0% になりました [13]。
- SlideLab：あふれ、重なり、切れは、文字だけのモデルや単純な決定的手法では確実に検出できないとして、描画した画像を見て HTML を直す工程を置いています。外すと評価が下がりました。ただし検出の正確さ自体は測っていません [14]。
- AeSlides：DOM の要素の矩形から、重なりと親からのはみ出しを計算する指標を作っています。GPT-5.2 の評価と人の評価の一致は低く（重み付きカッパ約0.19）、画像を見るモデルが明らかな高さのあふれを見逃した例もあります [15]。
- HTML/CSS のインフォグラフィック生成の研究（2026-10）：学習後もキャンバスからのはみ出しは残り、要素間の関係を線や配置で表すことは、要素を置くより難しいとしています [16]。
- DiagramEval：最上位級の LLM に論文の図を SVG で作らせると、接続の一致が低い（Path F1 約0.20〜0.24）。余分な節、接続の欠落、中間の省略が典型です [12]。矢印の多い図を AI に自由に作らせるのは危険です。

### 問い3：実例

今回、実際にページを開いて確かめたもの：

- Material for MkDocs の公式の grids のページ（カードの書き方と挙動）[1]
- 英国法務省のパターン集の Timeline：`div` と `h2`、`time datetime` で組む部品。「作業の一覧、進み具合の表示、ナビには使わない」と、使わない場面も書いています [25]
- 英国政府の Task list：順番が固定の長いサービスには使わないなど、「使わない場面」を部品ごとに書いています [26]
- Ahmad Shadeed のステップ部品の解説：`ol`／`li` と疑似要素の線。長い文で崩れるため `min-width:0` と `overflow-wrap` が要る [27]

「図を HTML+CSS で描いている文書サイト」を網羅して確認することはできませんでした。部品ライブラリがあることと、図として広く使われていることは別です。

**デザイントークン**：W3C のコミュニティグループが 2025-10-28 に最初の安定版（2025.10）を出しました。名前と値の組を JSON で持つ形式で、W3C の標準ではありません [28]。この規模の資料では JSON の仕組みは不要で、CSS 変数（色、角丸、間隔）に数個まとめ、Material の `--md-primary-fg-color` などを参照すれば足ります（これは推論）。

### 問い4：矢印や線が要る図

| 関係 | 手段 |
| --- | --- |
| 一方向の手順（分岐なし） | `ol` + CSS の「→／↓」。画面の幅で向きを変える |
| 対比、並列、層、含む関係 | 箱の並びと入れ子。線は引かない |
| 繰り返し（1つの戻り） | ステップの型 + 「失敗したら 3 に戻る」という**文** |
| 分岐と合流、状態遷移、時系列のやりとり | Mermaid（flowchart、sequence、state） |
| 位置そのものが意味を持つ構成図 | 手書きの SVG。最後の手段 |

- CSS の疑似要素の線は、幅の変化への対応が難しく、拡大率によって1pxの線が消える例があります（検索結果の要約で確認）[31]。また、空の div や疑似要素で組んだ接続は、節と線の関係が HTML から失われるという批判があります [18]。
- CSS anchor positioning は、2026年1月に Baseline Newly available になりました [8]。2つの要素の間に線を張る手法もありますが [17]（2024年の記事）、線の向きの切り替えなどを自分で書く必要があります。AI の型にするには早いと判断します（推論）。
- Material が正式に対応する Mermaid は flowchart、sequence、state、class、ER の5種だけです。pie や gantt などは、スマホでうまく表示できないとして勧めていません [7]。対応する種類でも、横に長い図は縮んで字が小さくなり得ます（今回は未検証）。縦向き（`flowchart TD`）を既定にし、画面で確かめます。

### 図の中の日本語（悪い例と良い例）

箱は幅が狭いので、名詞の連なりや長文はすぐ崩れます。

| 悪い例 | 良い例 |
| --- | --- |
| 変更対象ファイル確認 | **計画を確認する**／人が、変更するファイルを確認する |
| 実装 → 確認 → 修正（誰がするかがない） | **AI** がコードを書く → **人** が差分を確認する |
| SVG の `<text>` を手で2行に分ける | HTML の箱に1文で書き、`word-break: auto-phrase` で折り返す |

実験で、`auto-phrase` の有無で「人が、変更する／ファイルを確認／する」が「人が、変更する／ファイルを／確認する」に、「AI がコードとテ／ストを書く」が「AI がコードと／テストを書く」に変わりました。

## 3. ハーネスへの使い方

### 3.1 スキルの構成

```
study-material/
  assets/template/docs/stylesheets/figures.css   # 型のCSS（AIは編集しない）
  references/figures.md                          # 型の選び方と、型ごとの雛形（コピー用）
  scripts/figcheck.py                            # 描画して測る検査
  scripts/figshot.py                             # 図ごとに2幅のPNGを出す
```

SKILL.md には「図を作る前に references/figures.md を読む」とだけ書き、雛形と検査は別ファイルにします。公式も SKILL.md は500行未満に保ち、詳しい資料とスクリプトは別ファイルにすることを勧めています [32]。

型は最初は5つで足ります（推論）：`fig-steps`（手順）、`fig-compare`（2〜3の対比）、`grid cards`（並列、Material 標準）、`fig-layers`（含む関係、層）、`fig-timeline`（時系列）。それ以外は Mermaid。

### 3.2 型の CSS と雛形（今回の実験で動いた版。steps と compare のみ検証）

```css
.md-typeset ol.fig-steps { list-style:none; margin-left:0; padding:0; display:grid;
  grid-auto-flow:column; grid-auto-columns:1fr; gap:1.6rem; }
.md-typeset ol.fig-steps > li { margin:0; position:relative; padding:.6rem;
  border:1px solid var(--md-default-fg-color--lighter); border-radius:.4rem;
  break-inside:avoid; word-break:auto-phrase; }
.md-typeset ol.fig-steps > li:not(:last-child)::after { content:"→" / "";
  position:absolute; right:-1.2rem; top:35%; }
.md-typeset .fig-compare { display:grid; gap:.8rem;
  grid-template-columns:repeat(auto-fit,minmax(min(14rem,100%),1fr)); }
.md-typeset .fig-compare > div { border:2px solid var(--md-primary-fg-color);
  border-radius:.4rem; padding:0 .8rem; }
@media screen and (max-width:600px) {
  .md-typeset ol.fig-steps { grid-auto-flow:row; }
  .md-typeset ol.fig-steps > li:not(:last-child)::after {
    content:"↓" / ""; right:auto; left:50%; top:100%; }
}
```

```html
<ol class="fig-steps" data-fig="row" markdown>
<li markdown>**依頼を書く**<br>目的と読む人を伝える</li>
<li markdown>**計画を確認する**<br>人が、変更するファイルを確認する</li>
</ol>
```

注意：`ol.fig-steps` の `ol` を外すと、Material の `.md-typeset ol:not([hidden]){display:flow-root}` に負けて崩れます（実験）。`content:"→" / ""` の後半は読み上げ用の代替で、空にしています [21]。順序は `ol` が伝えます。

### 3.3 書き手（AI）への指示文の案

> 図を作る前に、次の順で決める。
> 1. この図で読む人が新しくわかることを、主語と動詞のある1文で書く。書けなければ、図を作らない。
> 2. 2列か3列の表で同じことが言えるなら、表にする。
> 3. 次の型から選ぶ。手順＝fig-steps、対比＝fig-compare、並列＝grid cards、含む関係＝fig-layers、時系列＝fig-timeline。分岐や合流があるときだけ Mermaid（縦向き）。
> 4. references/figures.md の雛形をコピーし、文字だけを書き換える。style 属性、新しいクラス、座標、色を書かない。型に合わないときは、型を作り足さず、図の内容を分けるか表にする。
> 5. 箱の数は9以下。1つの箱は、見出し1つと1文まで。
> 6. 図の内容を、前後の本文で繰り返さない。

「9以下」は [11]、「本文で繰り返さない」は [9]（検証：[9] の原文は "Do not repeat diagram labels verbatim in adjacent prose." で、禁じているのは図のラベルを周りの文で逐語的に繰り返すことです。内容全体を繰り返さない、までは書かれていません）、「表を優先」は [4][11] に基づきます。「見出し1つと1文」は推論です。

### 3.4 評価の基準の案（二択で判定）

- 360px と 1280px で、ページが横にスクロールしない。
- 図の字は、画面上で 12px 以上 [10]。
- 箱どうしが接したり重なったりしない。横並びの型は、広い画面で実際に1行に並ぶ。
- 図を画像の PNG にしていない（スクリーンショットを除く）。
- 矢印を消しても、順序が番号か `ol` で残る。
- 上の合格は「壊れていない」だけを意味する。「わかりやすい」は、画像を依頼者の目で確かめる。**「図の数」「字数あたりの図」を合格条件にしない**（現状分析2の条件合わせを招く）。

### 3.5 スクリプトとフック

次の検査を書き、実験で、直した版は合格、上記の CSS の誤りがある版は不合格になることを確かめました（`/tmp/claude-0/s/479490131189/scratchpad/work/D05/scripts/figcheck.py`）。

- 1280px と 360px で描画する。外部への通信は遮断する。
- 調べること：横スクロール、`data-fig` を持つ図の子要素が接触または重複、`data-fig="row"` が1行でない、字が12px未満、埋め込み SVG の字の実際の大きさ（指定値×表示幅÷viewBox 幅）。
- 調べないこと：`img` で読み込む SVG、Mermaid の描画後（CDN から読むため）、疑似要素の矢印の重なり、箱の中の単語の不自然な改行。

使う場所は、章を書いた直後（書き手が自分で実行）と、公開前（フックか CI）です。あわせて図だけを切り抜いた PNG を2幅で出し、別の AI と依頼者に見せます。**公開の前に依頼者が図の画像を一覧で見られる形**にすると、現状分析9への対策になります（推論）。

### 3.6 既存の資料の扱い

全部を一度に作り直さず、次に直す章から、箱を並べただけの図（現状分析8の25〜34%）を表か HTML の型に替えます。狭い版の SVG は不要になります。矢印が本質の図は SVG のまま残し、字の大きさの検査だけを適用します。

## 4. 効かない、注意が要るという証拠

- **型は配置の事故を減らすが、図の良さは保証しない。** 固定の枠には収まらない内容があり、SlideGen も19のレイアウトでは足りない場合があると述べています [13]。型に合わせて内容を曲げる副作用があり得ます（推論）。
- **HTML の図は、diff と修正が重くなる場合があります。** HTML は Markdown よりトークンが多く、差分が読みにくいという指摘があります（2026年のブログ類の要約。対照実験ではなく信頼度は低い）[33]。型の中を Markdown で書けるようにして、影響を小さくします。
- **HTML にしただけでは、アクセシビリティは良くならない。** 見た目だけの順序の入れ替え [20]、疑似要素の意味の欠落 [18][21]、`display:contents` による意味の喪失 [20]（検証：[20] の MDN のページは、`display:contents` で箱がなくなり子が繰り上がるという配置の説明と、Adrian Roselli の記事へのリンクがあるだけで、意味が失われるとは書いていません。リンク先は未確認です） があります。
- **Mermaid も万能ではない。** VoiceOver で試すと、ラベルが並ぶだけで構造は伝わらなかったという投稿があります [18]。
- **画像を見る AI の合格は当てにならない** [15]。一方、機械の検査も、実験のとおり、項目にない壊れ方は通します。
- **ツールの将来**：Material for MkDocs は保守のみで、重大な不具合と安全の修正は 2027-05-05 までです。後継の Zensical は、生成する HTML を変えていないため独自の CSS はそのまま使えると説明しています。ただし Markdown の処理系は作り直し中です [34]。型は素の HTML と CSS にしておくと移しやすくなります。
- **`auto-phrase` は Chrome 系が中心**で、機械学習の区切りなので意図と違うことがあります [22][23]。他のブラウザの対応は未確認です。
- **全部を HTML にする必要はない。** ONS のように PNG を使う公的サイトもあります [4]。問題は画像かどうかより、小さい字と、要らない図です。

## 5. 出典の一覧

信頼度：高＝公式、規格、論文。中＝実践者や小規模な公開物。低＝検索結果の要約だけ。
「開」＝今回ページを開いた（一部は先頭部分のみ）。

| 番号 | 題名／発行元 | URL | 日付 | 開 | 信頼度 |
| --- | --- | --- | --- | --- | --- |
| 1 | Grids／Material for MkDocs | https://squidfunk.github.io/mkdocs-material/reference/grids/ | 不明 | 開 | 高 |
| 2 | Annotations／同 | https://squidfunk.github.io/mkdocs-material/reference/annotations/ | 不明 | 開 | 高 |
| 3 | Grids／Zensical | https://zensical.org/docs/authoring/grids/ | 不明 | 開 | 高 |
| 4 | Diagrams／ONS service manual | https://service-manual.ons.gov.uk/content/content-types/diagrams | 不明 | 開 | 高 |
| 5 | Understanding 1.4.5 Images of Text／W3C | https://www.w3.org/WAI/WCAG22/Understanding/images-of-text.html | WCAG 2.2 | 開 | 高 |
| 6 | Understanding 1.4.10 Reflow／W3C | https://www.w3.org/WAI/WCAG22/Understanding/reflow.html | WCAG 2.2 | 開 | 高 |
| 7 | diagrams.md／mkdocs-material | https://raw.githubusercontent.com/squidfunk/mkdocs-material/master/docs/reference/diagrams.md | master | 開 | 高 |
| 8 | New to the web platform in January／web.dev | https://web.dev/blog/web-platform-01-2026 | 2026-01頃 | 開 | 高 |
| 9 | PR #20 responsive HTML diagrams／justcarlson | https://github.com/justcarlson/taildoc/pull/20 | 2026-11-24 | 開 | 中 |
| 10 | html-house-style／juliedavila（README と SKILL.md） | https://github.com/juliedavila/html-house-style | 2026-10-22 | 開（clone） | 中 |
| 11 | diagram-design／cathrynlavery（README と SKILL.md） | https://github.com/cathrynlavery/diagram-design | 2026-12-30 | 開（clone） | 中 |
| 12 | DiagramEval／arXiv（EMNLP 2025） | https://arxiv.org/html/2510.25761v2 | 2025 | 開 | 高 |
| 13 | SlideGen／arXiv | https://arxiv.org/html/2512.04529v3 | 2026-08-22 版 | 開（先頭10万字） | 中〜高 |
| 14 | SlideLab／arXiv | https://arxiv.org/html/2609.30294 | 2026-09 | 開 | 中 |
| 15 | AeSlides／arXiv | https://arxiv.org/pdf/2604.22840 | 2026-04-21 | 開（本文を抽出して該当箇所） | 中〜高 |
| 16 | HTML/CSS インフォグラフィック生成の研究／arXiv | https://arxiv.org/html/2610.18860v1 | 2026-10-13 | 開（先頭10万字） | 中 |
| 17 | Flow charts with CSS anchor positioning／Cory Rylan | https://coryrylan.com/blog/flow-charts-with-css-anchor-positioning | 2024-05-31 | 開 | 中 |
| 18 | 上記をめぐる議論（Hacker News の写し） | https://hn.jakechampion.name/item/40808110 | 2024頃 | 開 | 低〜中 |
| 19 | Diagrams／Cloudflare Style Guide | https://developers.cloudflare.com/style-guide/documentation-content-strategy/component-attributes/diagrams/ | 不明 | 開 | 高 |
| 20 | Grid layout and accessibility／MDN | https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Accessibility | 不明 | 開 | 高 |
| 21 | content／MDN | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content | 不明 | 開 | 高 |
| 22 | CSS i18n features／Chrome for Developers | https://developer.chrome.com/blog/css-i18n-features | Chrome 119 当時 | 開 | 高 |
| 23 | word-break／MDN | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/word-break | 不明 | 開 | 高 |
| 24 | print-color-adjust／MDN | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/print-color-adjust | 不明 | 開 | 高 |
| 25 | Timeline／MoJ Design Patterns | https://design-patterns.service.justice.gov.uk/components/timeline/ | 不明 | 開 | 高 |
| 26 | Task list／GOV.UK Design System | https://design-system.service.gov.uk/components/task-list/ | 不明 | 開 | 高 |
| 27 | Stepper component／Ahmad Shadeed | https://ishadeed.com/article/stepper-component-html-css/ | 不明 | 開 | 中 |
| 28 | Design Tokens Format Module 2025.10／DTCG | https://www.designtokens.org/tr/2025.10/format/ | 2025-10-28 | 開 | 高 |
| 29 | Responsive bar charts in HTML and CSS／9elements | https://9elements.com/blog/responsive-bar-charts-in-html-and-css/ | 不明 | 未 | 低 |
| 30 | Components／Starlight | https://starlight.astro.build/guides/components | 不明 | 未 | 低 |
| 31 | 組織図の接続線が拡大時に消える／Telerik KB | https://docs.telerik.com/devtools/aspnet-ajax/knowledge-base/orgchart-connecting-lines-are-missing-when-browser-is-zoomed | 不明 | 未 | 低 |
| 32 | Skills／Claude Code Docs | https://code.claude.com/docs/en/skills | 不明 | 開 | 高 |
| 33 | HTML vs Markdown for AI agents／AgentMail ほか（検索の要約） | https://www.agentmail.to/blog/html-vs-markdown-for-ai-agents | 2026 | 未 | 低 |
| 34 | Zensical／Material for MkDocs ブログ | https://squidfunk.github.io/mkdocs-material/blog/2025/11/05/zensical/ | 2025-11-05（2026-10 追記） | 開 | 高 |

## 6. 調べきれなかったこと

- AI が作る文書の図で、HTML+CSS と SVG（または型のありなし）を直接比べた研究は、見つかりませんでした。型の有効性の根拠は、スライドの研究と実践例からの類推です。
- HTML の図と画像の図で、読む人の理解が変わるかを調べた研究は、今回は探していません。
- Mermaid のスマホでの字の大きさ、SVG 内の文字の検索、Safari と Firefox での型の表示は、試していません。
- `fig-layers` と `fig-timeline` の CSS は、作っても試してもいません。型にする前に、同じ検査と画面確認が要ります。
- 日本語のサイトで、HTML+CSS の図の運用を扱った信頼できる情報は、ほとんど得られませんでした。
- 検索の途中で、このターン共通の WebSearch の上限に達しました（`auto-phrase` の日本語検索は実行できず、公式ページの直接の読み込みで補いました）。
- 本は調べていません。
- 要点4の「268件」は、手本や評価用の複製を含むファイル数で、図の種類の数ではありません。画面上の字の大きさは、表示幅を328pxと仮定した計算値です。

## 検証

検証日：2026-12-31。出典を開き直して照合した。実験（自前の測定）の主張は対象外。

| 主張 | 出典 | 判定 | 補足 |
| --- | --- | --- | --- |
| 図は、文章や表より理解が増えるときだけ使う（要点1） | [4][11] | 確認できた | ONS は文章で足りるなら図にしない。diagram-design は3列の表で同じなら表 |
| 固定の枠で重なりを防ぐ。あふれは 5.3% から 0%（要点2、問い2） | [13] | 確認できた | 重なりの実測値はない。0% は文字の圧縮を足した結果 |
| 重なりやはみ出しは、文字だけのモデルや単純な手法では確実に拾えない（要点6） | [14] | 確認できた | そう述べているだけで、裏づける実験はない。[15] では DOM の規則による検出が画像を見るモデルより高い成績（表1）なので、「機械の検査は弱い」とは読めない |
| 画像を見る AI の判定は人と合わない（要点6） | [15] | 確認できた | カッパ約0.19は GPT-5.2 と人の一致。スライドが対象 |
| 見た目の順の入れ替えは読み上げ・キーボードの順とずれる。疑似要素の内容は伝わらない場合がある（要点7） | [20][21] | 確認できた | |
| `auto-phrase` は Chrome 119 以降、`lang="ja"` が必要、実験的（要点8） | [22][23] | 確認できた | |
| Material の grids は狭い画面で1列。annotations は表で使えない（要点9） | [1][2] | 確認できた | 表はデータ表（data tables）のこと |
| 図は WCAG 1.4.5 の「画像の文字」の対象外（要点10） | [5] | 確認できた | |
| Mermaid の正式対応は5種。pie、gantt などはスマホで不向き（問い4） | [7] | 確認できた | |
| 指示文の根拠：箱は9以下、本文で繰り返さない（3.3） | [11][9] | 一部だけ確認できた | 9は目安（超えたら2図に分ける）で、忠実な取り込みは例外。[9] は図のラベルの逐語の繰り返しだけを禁じる |
| ONS の引用 "Publish as PNG for now"（問い1） | [4] | 一部だけ確認できた | 引用の文言がページにない。PNG で公開し SVG を目標とする内容は一致 |
| `display:contents` による意味の喪失（4章） | [20] | 出典にない | 当該ページに記述なし |
