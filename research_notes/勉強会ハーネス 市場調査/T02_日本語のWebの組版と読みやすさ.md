# T02 日本語のWebの組版と読みやすさ（調査日 2026-12-31）

この報告の「実測」は、今回 Material for MkDocs 9.8.3 と MkDocs 1.6.1 で試験ページを作り、Linux のヘッドレス Chromium で測った値である [M]。実機（iPhone、Android、Windows）のフォントでは確かめていない。
「提案」「推論」と書いた所は、出典の値ではなく調査員の判断である。

検索回数の制限（全調査員の共有枠）に達し、WebSearch は1回しか成功しなかった。求められた「12回以上の検索」は満たしていない。残りは、場所がわかっている一次情報を直接開いて補った。

## 1. 要点（設計に使える順）

1. **組版は、書き手の AI に守らせる決まりにせず、テーマの CSS として雛形に固定する。** 行間、行長、見出し、表の字の大きさは CSS で一度決まる。原稿を書くたびに判断させる必要がない（推論）[M][4]。
2. **図の字は、指定値ではなく「画面で実際に表示される大きさ」で検査する。** 横に6箱並べた Mermaid の図は、指定 16px が 390px 幅の画面で 3.9px、1280px 幅でも 7.6px になった [M]。
3. **図の下限（提案）は、実効 12px 以上、目標 14px 以上。** DADS は本文16px以上で14px未満は原則不可 [1]、Apple は iOS の最小が 11pt [9]、Lighthouse の旧監査は 12px だった [10]。「図の中の字」専用の下限を定めた出典は見つからなかった。
4. **スマートフォン向けの図は、縦向き（TB）で、描いた幅を約430px以下にする。** 表示幅328px（360px端末）で16pxの字を12px以上に保つには、図の元の幅が437px以下である必要がある [M]。
5. **行長は、PC で全角40字以下に制限する。** JLReq の横組の上限は約40字 [2]、WCAG 2.2（AAA）も CJK は40字以下 [5]。Material の既定は実測43〜46字で、少し超えるだけである [M]。
6. **本文の行間は 1.7〜1.8（提案）。** DADS は1.5以上 [1]。JLReq は行のアキを文字サイズの0.5〜1倍（行の高さ1.5〜2.0）とし、35字を超える行は広い側がよいとする [2]。Material の既定は 1.6 [4]。
7. **見出しは、太く、濃い色にする。** Material の既定は h1・h2 が細字（300）、h1 が薄い色で、h3 も 400 である [4]。日本語の見出しでの不利を示す研究は確かめていないが、直す費用は CSS 数行である（推論）。
8. **強調は少なくする。** NN/g は、強調した文字は本文の30%以下とする [11]。これは上限であって目標ではない。色だけで意味を伝えない [7]。
9. **Material for MkDocs は 2027-05-05 で提供終了になる** [4]。CSS は Material 固有のクラスへの依存を少なくし、後継の Zensical への移行を見込む [12]。
10. **行長の「最適値」は一つに決まらない。** 20〜30字 [8]、30〜35字 [3]、40字以下 [2][5] と幅があり、条件が違う。検査は「40字を超えない」だけにする（提案）。

## 2. わかったこと

### 問1　推奨値と根拠

| 項目 | 推奨値 | 根拠の性質 | 出典 |
|---|---|---|---|
| 本文の字の大きさ | 16 CSS px 以上 | 公的なデザインシステム | [1]、USWDS も16px以上 [13]、SmartHR も基準16px [14] |
| 小さい字 | 14px は付随情報だけ。14px未満は原則不可 | 同上 | [1] |
| 行の高さ | 1.5以上。一般の Web 本文は1.6〜1.75 | 同上 | [1] |
| 行の高さ | 1.5〜2.0（行のアキ 0.5〜1em） | 印刷の組版の要件 | [2] |
| 行の高さ | 段落内は1.5倍以上（AAA） | アクセシビリティ | [5] |
| 1行の字数（横組） | 最大で約40字 | 印刷の組版の要件 | [2] |
| 同上 | 読みやすいのは30〜35字とも言われる | W3C の作業中の草稿 | [3] |
| 同上 | 20〜30字 | 電子リーダーの研究 | [8] |
| 同上 | CJK は40字以下（AAA） | アクセシビリティ | [5] |
| 段落の間 | 行送りの1.5倍以上（AAA、英語の定義） | アクセシビリティ | [5] |
| 両端揃え | しない（AAA） | アクセシビリティ | [5] |

重要な原文。

- JLReq：「1行の行長（字詰め数）は，縦組の場合，最大で52字くらい，横組では最大で40字くらいにする」[2]
- JLReq：「行間は…二分アキ以上，全角アキ以下の範囲とすることが多い」「全角アキ以上にしたからといって，読みやすくなるわけではない」[2]。行間は広いほどよい、ではない。
- DADS：行の高さは「フォントサイズに対して少なくとも1.5倍を維持することを推奨」[1]。DADS のこのページには、行長と段落間隔の記載がない。
- JLReq-d の草稿は、行のアキの目安を行長ごとに示す。35字以上は1em、30字程度は3/4em、20字以下は1/2em [3]。行の高さに直すと 2.0、1.75、1.5 である。スマートフォン（約20字）は狭め、PC（約40字）は広めでよいことになる。ただし草稿で、合意前である。
- WCAG の文字間隔の基準（SC 1.4.12）は、行の高さ1.5倍、段落の後2倍などにしても壊れないことを求める。日本語では段落の後の空きや語間が当てはまらない場合があると注記している [6]。

**段落の間隔。** デジタルでは、字下げをせず段落の間を空ける方式が多い。1行分まで空けなくてもよい、という趣旨の記述が JLReq-d の草稿にある [3]。（検証：この記述は、草稿の中で「段落の示し方（ここ削除）」と書かれた引用ブロックの中にある。削除予定の文なので、JLReq-d の見解としては使えない。）小林の報告は、段落の間を広げる方式が段落の認識に有効だとする [8]。Material の既定（上下 1em）のままでよい [M]。

**禁則と改行。** 行頭に「。」「、」などを置かない処理はブラウザが自動で行う。`line-break: strict` はより厳しい規則だが、MDN は対象の文字を列挙していない [15]。`word-break: auto-phrase` は文節で改行する。Chrome 119 以降で、日本語だけに対応し、`lang="ja"` が必要である [16]。MDN は実験的な機能としている [17]。約物の余白を詰める `text-spacing-trim` も実験的で、フォントが対応していないと効かない [18]。どちらも「効けば得」の扱いにし、これに頼る設計にしない。

- 悪い例（文節の途中で折り返す見出し）：「AIにコードを書かせる前に決めるこ／と」
- 良い例（`auto-phrase` と `text-wrap: balance` で期待する形。今回、折り返しの効果は目で確かめていない）：「AIにコードを書かせる／前に決めること」

**フォント。** DADS は Noto Sans JP（等幅は Noto Sans Mono）を基本とし、システムフォントの使用は妨げない [1]。JLReq-d の草稿は、小さい字では懐が広く、太すぎない書体が読みやすいとする [3]。Material の既定のフォント指定には日本語フォント名がない [4]。今回の環境では中国語向けの WenQuanYi Zen Hei で表示された [M]。利用者の端末でも、フォントの指定しだいで日本の字形にならないおそれがあるので、日本語フォントを明示する（推論）。

**スマートフォン。** 実測では、本文16px、1行20.5字（360px）から22.4字（390px）だった [M]。WCAG の Reflow は、320 CSS px の幅で、縦と横の両方にスクロールせず読めることを求める。図や表は例外だが、表は専用の横スクロール枠に入れるなどして、ページ全体を横に広げない [19]。NN/g の276人の調査（2016年、英語）では、理解度はスマートフォンと PC で実質同じで、難しい文章はスマートフォンのほうが遅く読まれた [20]。

### 問2　Material for MkDocs の既定と調整

**既定値（ソースと実測）[4][M]**

| 項目 | 既定 |
|---|---|
| 本文 | 16px、行の高さ1.6。画面が広いと 17.6px（実測1920px幅）、19.2px に拡大 |
| h1 | 32px、太さ300、薄い色 |
| h2 | 25px、太さ300 |
| h3 | 20px、太さ400 |
| 表 | 12.8px（本文より小さく、DADS の14px未満）[M][1] |
| 1行の字数 | 360px：20.5字、768px：46字、1280〜2560px：約43字 |
| コード | 本文の85%（13.6px）|

直す必要が大きいのは、表の字の大きさ、見出し、日本語フォント、図である。

**CSS の例**（`docs/stylesheets/extra.css`）。下の内容で、行長40字、行の高さ1.8、表14px以上になることを実測した（見出しの余白、禁則、改行の見た目は未確認）。

```css
body {
  --md-text-font-family: -apple-system, BlinkMacSystemFont, "Hiragino Sans",
    "Noto Sans JP", "Noto Sans CJK JP", "Yu Gothic UI", Meiryo, sans-serif;
}
.md-typeset { line-height: 1.8; line-break: strict; text-spacing-trim: trim-start; }
.md-typeset :is(p, ul, ol, dl, blockquote, .admonition) { max-width: 40em; }
.md-typeset :is(h1, h2, h3, h4) {
  font-weight: 700; letter-spacing: normal; line-height: 1.5;
  color: var(--md-default-fg-color);
  word-break: auto-phrase; text-wrap: balance;
}
.md-typeset h1 { font-size: 1.75em; }
.md-typeset h2 { font-size: 1.4em;  margin: 2em 0 .8em; }
.md-typeset h3 { font-size: 1.2em;  margin: 1.6em 0 .6em; }
.md-typeset table:not([class]) { font-size: .875em; line-height: 1.6; }
.md-typeset .mermaid { display: flow-root; overflow-x: auto; max-width: 100%; }
```

`mkdocs.yml` には次を入れる。`language: ja` で `lang="ja"` が付く。`font: false` は Google Fonts を読み込まない指定である [12]。

```yaml
theme:
  name: material
  language: ja
  font: false
extra_css: [stylesheets/extra.css]
```

注意。
- 見出しの余白は、上を下より大きくする。JLReq-d の草稿は、見出しのレベルが上がるほど前後を広くするとする。見出しは3段階程度がよい、とも書いている [3]。
- ページの一番上の h1 の下など、詰まりすぎや空きすぎは、画面写真で確かめる。
- Zensical では、フォントは `:root` の `--md-text-font` で指定するよう案内している。`font-family` の直接指定は、システムフォントの代替を無効にする [12]。移行時は上の指定を見直す。

### 問3　図の中の文字の下限

**しくみ。** 図が本文の幅より大きいと、全体が縮む。

　実効の字の大きさ ＝ 指定の字の大きさ ×（表示幅 ÷ 図の元の幅）

**実測（Mermaid、指定16px、日本語の短いラベル）[M]**

| 図 | 画面幅 | 実効の字 |
|---|---|---|
| 横に6箱（LR） | 360px | 3.6px |
| 同上 | 390px | 3.9px |
| 同上 | 768px | 8.1px |
| 同上 | 1280px | 7.6px |
| 同じ図、本文の CSS を調整後 | 390px / 1280px | 4.6px / 8.9px |
| 縦に3箱（TB） | 360〜2560px | 16px（縮まない） |
| 横に6箱、`useMaxWidth: false` | 390px | 16px（図の枠の中で横スクロール） |

390px の画面写真でも、横6箱の図の字は読めなかった。`useMaxWidth: false` の図は字が大きいが、6箱のうち2箱弱しか一度に見えず、全体の流れがつかめなかった。

**下限（提案）**

| 表示 | 必須 | 目標 | 元の幅の上限（字が16pxのとき、必須の場合） |
|---|---|---|---|
| スマートフォン（表示幅328px） | 12px | 14px | 437px（目標なら375px） |
| PC（表示幅約640〜690px） | 12px | 14px | 約850〜920px（目標なら約730〜790px） |

同じ式は、SVG や PNG の図にも当てはまる。PNG は拡大しても粗くなるので、SVG を使う（推論）。WCAG は、図を画面の幅に収めることを認めるが [19]、収めた結果読めなければ意味がない。

**直し方の順（提案）**
1. LR を TB にする。
2. 1行のラベルを短くし、箱を減らす。
3. 2つの図に分ける。
4. 表や番号付きの箇条書きにする（順番だけの一本道の図は、箇条書きで足りることが多い）。
5. どうしても大きい図だけ、横スクロールか拡大表示にする。

- 悪い例：「要求を書く→設計を確認する→コードを生成する→テストを実行する→レビューする→公開する」を横一列の図にする（スマートフォンで約4px）。
- 良い例：同じ内容を番号付きの箇条書きにする。分岐や繰り返しがあるときだけ、TB の図にする。

Material の公式の案内は、フローチャートなど5種類の図を正式対応とし、円グラフやガントチャートなどはモバイルでうまく動かないことを主な理由に勧めていない [21]。対応している種類でも、上のとおり横長なら読めない。

### 問4　強調の量の目安

- NN/g（2023年）：強調は選んで使い、強調した文字は本文の30%以下にする。口調を強めるためだけの太字は、走り読みを遅くし混乱させる [11]。
- USWDS：太字と斜体は短い範囲で使い、長く続けない [13]。
- NN/g（2019年）：走り読みする人は見た目の違う語に目を止めるので、要になる語を目立たせる [22]。
- NN/g（2021年）：字の大きさは3段階まで、大きい要素は2つまで、などの目安 [23]。画面デザイン全般の話である。
- WCAG：色だけで情報を伝えない。太字、下線、記号などを併せる [7]。
- JLReq-d の草稿：日本語の強調の方法として、太字、書体の変更、下線、圏点、色、背景、枠などを挙げる [3]。量の目安はない。

**提案する基準（推論。出典の30%より厳しくした）**
- 太字：1段落に1か所まで。1か所は20字程度まで。文全体を太字にしない。
- 枠（admonition）：1つの画面（h2の1節）に1個まで。連続させない。
- 色：本文では、リンク以外の色文字を使わない。図の強調色は1色。
- 見出しの直後の太字、表の中の太字は使わない。

- 悪い例：「**AI**に**任せる前**に、**テスト**と**受け入れ条件**を**必ず**決めます。」
- 良い例：「AI に任せる前に、**受け入れ条件**を決めます。」

## 3. ハーネスへの使い方

### 3.1 雛形に固定する（AI の判断を不要にする）
- 上の `extra.css` と `mkdocs.yml` を、資料の雛形に含める。書き手には「CSS、インラインの style、`<span style>`、`<br>` を原稿に書かない」と指示する。

### 3.2 書き手への指示文の案

> 組版は雛形の CSS が決める。原稿で字の大きさ、色、改行位置を調整しない。
> 図は、分岐、繰り返し、複数の相手のやりとりを示すときだけ作る。一本道の手順は番号付きの箇条書きにする。
> 図は幅360pxのスマートフォンで読む人向けに作る。flowchart は TB にする。横に並べる箱は2個まで。ラベルは1行12字まで。
> 太字は1段落に1か所まで。読者がそこだけ拾っても意味がわかる語に使う。

（「2個まで」「12字まで」は出発点の提案値。実際に通るかは下の検査で決める。）

### 3.3 検査スクリプト（公開前に必ず実行）

描画後のページを Playwright で開き、360px と 1280px で測る。原稿の文字列の検査ではなく、表示結果の検査である。

| 検査 | 合格条件（提案） |
|---|---|
| 図の実効の字の大きさ（最小値） | 12px 以上 |
| ページの横はみ出し `scrollWidth > innerWidth` | なし |
| 横スクロールが必要な図 | 一覧を出して、人か検査役が確認 |
| 太字の割合（本文の字数比） | 10%を超えたら警告 |
| admonition の数 | h2 の1節に2個以上で警告 |

Material は Mermaid の図を閉じた Shadow DOM に入れる [4]。そのままでは中の字を測れないので、読み込み前に次を差し込む（今回この方法で測れた）。

```python
await page.add_init_script(
  "const a=Element.prototype.attachShadow;"
  "Element.prototype.attachShadow=function(o){return a.call(this,{mode:'open'})}")
# 描画を待ってから、ページ内で実行
js = """() => [...document.querySelectorAll('div.mermaid')].map(h => {
  const s = h.shadowRoot.querySelector('svg');
  const scale = s.getBoundingClientRect().width / s.viewBox.baseVal.width;
  const sizes = [...s.querySelectorAll('text, .nodeLabel, .edgeLabel')]
     .filter(e => e.textContent.trim())
     .map(e => parseFloat(getComputedStyle(e).fontSize));
  return Math.min(...sizes) * Math.min(scale, 1);
})"""
```

実測で使ったのは `.nodeLabel` だけである。`text` と `.edgeLabel` を足した形は未実行である。`<img>` で貼った SVG は、この方法では測れない。SVG ファイルの viewBox の幅と字の大きさから、同じ式で計算する。

数値の合格は「読める大きさ」を保証するだけで、図の良さは保証しない。現状分析の「条件に合わせて直す」を避けるため、不合格のときの指示に「表を画像にして通すことは禁止。直し方の順（2章の問3）に従う」と書く。

### 3.4 画面写真の確認（図を「画像として見る」工程）
- 360〜390px と 1280px の全ページの画面写真を撮り、書き手と別の検査役（AI）に画像として読ませる。
- 指示文の案：

> この画像はスマートフォンの表示である。拡大せずに読めない字、途中で切れた図、語の途中で折れた見出し、強調が多くてどこが要点かわからない画面を、場所を示して挙げる。好みは書かない。

### 3.5 作り始めの確認
- 雛形を作った時点で1回、実機のスマートフォンで依頼者に見せる（推論）。組版は一度決めれば使い回せるので、依頼者の時間は1回で済む。

## 4. 効かない、注意が要るという証拠

- **行長の研究は条件に強く依存する。** 小林の報告の20〜30字は電子リーダーの表示の研究に基づく [8]。技術資料にはコードや表があり、そのまま当てはまるとは言えない。JLReq-d も、読みやすさは量、慣れ、個人差、目的で変わり、評価は簡単でないとする [3]。
- **JLReq は印刷の組版が中心である。** 後継の JLReq-d はデジタル向けだが、文案の段階で、削除予定の文や未整理のメモが混じる [3][24]。草稿の数値を規格として扱わない。
- **WCAG の行長、行の高さ、両端揃えは AAA の基準** [5] で、法的な最低限（多くは AA）より高い水準である。
- **CSS の新機能は一部のブラウザだけで効く** [16][17][18]。iOS の Safari で同じ結果になるとは限らない（今回未確認）。
- **`useMaxWidth: false` は万能でない。** 字は読めるが全体が見えない [M]。
- **自動の字の大きさの検査は当てにしすぎない。** Lighthouse の該当監査は Lighthouse 13 で削除された [10]。
- **強調の30%は研究の結果ではなく、専門会社の指針である** [11]。強調（シグナリング）の効果を扱うメタ分析 [25][26] は存在を確認したが、要旨と効果量を開けなかった。量の上限の根拠には使えない。
- **組版は、依頼者の指摘の中心ではない。** 指摘の多くは日本語、構成、図のわかりにくさである。CSS を直しても日本語は良くならない。このテーマの効果が出るのは、主に図と見た目である（推論）。
- 本文の行の長さを絞ると、PC で本文と表、図、コードの右端がそろわない。気になる場合は `.md-grid` 全体の幅を変える方法もあるが、今回は試していない。

## 5. 出典の一覧

| 番号 | 題名 | 著者・発行元 | URL | 発行日・更新日 | 今回開いたか | 信頼度 |
|---|---|---|---|---|---|---|
| 1 | タイポグラフィ（デザインシステム） | デジタル庁 | https://design.digital.go.jp/dads/foundations/typography/ | 日付は未確認 | 開いた | 高 |
| 2 | 日本語組版処理の要件（JLReq） | W3C | https://www.w3.org/TR/jlreq/ （本文は https://github.com/w3c/jlreq の index.html を取得） | 2020年の Note。リポジトリの最終更新 2026-12-17 | リポジトリを読んだ | 高（印刷中心） |
| 3 | JLReq-d 草稿「読みやすさ…」「文字の配置」、実装編「段落の配置」 | W3C 日本語組版タスクフォース | https://github.com/w3c/jlreq-d/tree/main/drafts | 最終更新 2026-12-13 | リポジトリを読んだ | 中（草稿） |
| 4 | Material for MkDocs のソースと README（9.8.3） | squidfunk | https://github.com/squidfunk/mkdocs-material | 2026-12-25 | リポジトリを読んだ | 高 |
| 5 | Understanding SC 1.4.8 Visual Presentation | W3C WAI | https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html | 未確認 | 開いた | 高 |
| 6 | Understanding SC 1.4.12 Text Spacing | W3C WAI | https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html | 未確認 | 開いた | 高 |
| 7 | Understanding SC 1.4.1 Use of Color | W3C WAI | https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html | 未確認 | 開いた | 高 |
| 8 | 日本語書記技術 WG 報告書 | 慶應義塾大学 SFC 研究所（aplab.jp 掲載） | https://www.aplab.jp/_files/ugd/eb8538_e921485ff03b4900aff942b28019d9f4.pdf | 2019-03-31 | PDF の本文を抽出して読んだ（行長と段落の節） | 中 |
| 9 | Human Interface Guidelines: Typography | Apple | https://developer.apple.com/design/human-interface-guidelines/typography | 未確認 | データ版（JSON）の前半を開いた | 高 |
| 10 | Document uses legible font sizes | Chrome for Developers | https://developer.chrome.com/docs/lighthouse/seo/font-size | 未確認 | 開いた | 高 |
| 11 | Formatting long-form content | Nielsen Norman Group | https://www.nngroup.com/articles/formatting-long-form-content/ | 2023-11-17 | 開いた | 中〜高 |
| 12 | Zensical: Fonts | Zensical | https://zensical.org/docs/setup/fonts/ | 未確認 | 開いた | 高 |
| 13 | Typography | U.S. Web Design System | https://designsystem.digital.gov/components/typography/ | 未確認 | 開いた | 高（英語向け） |
| 14 | タイポグラフィ | SmartHR Design System | https://smarthr.design/products/design-tokens/typography/ | 未確認 | 開いた | 中 |
| 15 | line-break | MDN | https://developer.mozilla.org/en-US/docs/Web/CSS/line-break | 未確認 | 前半を開いた | 高 |
| 16 | CSS の国際化の新機能（auto-phrase など） | Chrome for Developers | https://developer.chrome.com/blog/css-i18n-features | 日付は未確認（Chrome 119 の頃） | 開いた | 高 |
| 17 | word-break | MDN | https://developer.mozilla.org/en-US/docs/Web/CSS/word-break | 未確認 | 前半を開いた | 高 |
| 18 | text-spacing-trim | MDN | https://developer.mozilla.org/en-US/docs/Web/CSS/text-spacing-trim | 未確認 | 前半を開いた | 高 |
| 19 | Understanding SC 1.4.10 Reflow | W3C WAI | https://www.w3.org/WAI/WCAG22/Understanding/reflow.html | 未確認 | 開いた | 高 |
| 20 | Reading content on mobile devices | NN/g（Kate Moran） | https://www.nngroup.com/articles/mobile-content/ | 2016-12-11 | 開いた | 中（古い、英語） |
| 21 | Diagrams（Reference） | Material for MkDocs | https://squidfunk.github.io/mkdocs-material/reference/diagrams/ | 未確認 | 開いた | 高 |
| 22 | Text scanning patterns | NN/g（Kara Pernice） | https://www.nngroup.com/articles/text-scanning-patterns-eyetracking/ | 2019-08-25 | 開いた | 中 |
| 23 | Visual hierarchy in UX | NN/g | https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ | 2021-01-17 | 開いた | 中 |
| 24 | JLReq-d の explainer と README | W3C | https://github.com/w3c/jlreq-d | 2026-12-13 | リポジトリを読んだ | 高 |
| 25 | A meta-analysis of how signaling affects learning with media | Schneider ほか | https://doi.org/10.1016/j.edurev.2017.11.001 | 2017/2018 | 書誌情報だけ（本文は403） | 内容は未確認 |
| 26 | Effects of learner-generated highlighting and instructor-provided highlighting… | Ponce, Mayer, Méndez | https://doi.org/10.1007/s10648-021-09654-1 | 2022 | 書誌情報だけ | 内容は未確認 |
| M | 今回の実測（試験ページ） | 調査員 | 作業フォルダ /tmp/claude-0/s/479490131189/scratchpad/work/T02/ | 2026-12-31 | 実行した | 中（Linux の Chromium だけ） |

## 6. 調べきれなかったこと

- 検索の上限のため、日本語の実務記事、J-STAGE などの可読性の研究、反対意見の探索がほとんどできていない。
- Web の技術文書で、日本語の行の高さや行長を比べた近年の実験。
- 「図の中の文字」専用の下限を定めた公的な基準。
- 強調の量と理解の関係を示す研究の中身（[25][26] は未読）。
- iOS の Safari、Android、Windows での表示（フォント、`auto-phrase`、`text-spacing-trim`、横スクロールの操作）。
- 後継の Zensical で、上の CSS と Mermaid の検査がそのまま動くか。
- コードブロックの日本語コメント、表の列が多い場合のスマートフォン表示。

## 検証

2026-12-31 に、出典を開き直し（GitHub は取得し直して本文を検索）、主要な主張10件を確かめた。[M] の実測値は再現していない。

| 主張 | 出典 | 判定 | 補足 |
|---|---|---|---|
| 行長は横組で最大約40字、CJK は40字以下（AAA） | [2][5] | 確認できた | |
| 行の高さは1.5以上、一般の本文は1.6〜1.75。JLReq は行のアキ二分〜全角、35字超は広い側 | [1][2] | 確認できた | JLReq は「全角アキか、それよりやや詰めた行間」。 |
| 本文16px以上、14px未満は原則不可 | [1] | 確認できた | |
| iOS の最小は 11pt、Lighthouse の旧監査は 12px で、13で削除 | [9][10] | 確認できた | Lighthouse はページ内の文字の割合で判定する監査。pt は CSS px と同じ物差しとは限らない。 |
| Material の既定（行の高さ1.6、h1・h2 は300、h3 は400、h1 は薄い色、表12.8px、日本語フォント名なし、Mermaid は閉じた Shadow DOM） | [4] | 確認できた | ソースで確認。 |
| Material は 2027-05-05 で提供終了 | [4] | 確認できた | README に明記。 |
| 強調した文字は本文の30%以下 | [11] | 確認できた | |
| 行長の最適は20〜30字 | [8] | 確認できた | 同じ研究は、20〜40字では読む速さがおおむね同等とも述べる。20〜30字は、読者が読みやすいと感じた約25字も合わせた結論。40字以下の検査とは矛盾しない。 |
| 行長ごとの行間の目安、見出しは3段階程度、見出しのレベルに応じて前後を広くする | [3] | 確認できた | 草稿。行長「30〜35字」は印刷の基準を参考にした記述。 |
| 段落の間は1行分まで空けなくてもよい | [3] | 一部だけ確認できた | 文言はあるが、「ここ削除」とされた節の中。本文に注を入れた。Material の既定のままでよいという判断は [M] と調査員の判断が根拠になる。 |
