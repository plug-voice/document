# 1. AI-Ready

AI に実装を任せるには、仕様書と設計書が、AI に正確に読み取れる形になっている必要がある。デジタル庁の「DS-930 AI 駆動開発実践ガイドブック」は、この状態を AI-Ready と呼んでいる[^1]。

## 1.1 仕様の抜け

仕様に抜けや曖昧な記述があると、AI は人に確認せず、推測で補って実装する。次の図は、給水ポンプの制御の仕様を1文だけ渡して、AI に実装を依頼した結果である[^6]。仕様に書かれていない3つのことを、AI が自分で決めている。

<picture>
  <source media="(max-width: 600px)" srcset="img/guess-narrow.png 2x">
  <img src="img/guess.png" alt="仕様「水位が低い状態がしばらく続いたら、ポンプを停止する。」には、何 mm で低いとするか、どれだけ続いたら停止するか、どうなれば運転に戻すかが書かれていない。AI は、100 mm 未満の状態が 5 秒続いたら停止し、運転の指令を受けたら運転する、と決めて実装した">
</picture>

<div class="supplement" markdown>

AI エージェントに、作業の対象や範囲を省いた指示を渡して調べた研究がある。AI エージェントが人に確認せずに作業を進めた場合、その半数以上で、対象か範囲が人の意図と違っていた[^2]。要件に曖昧な記述を入れた別の研究では、評価したすべてのモデルで、コード生成の性能が下がった[^3]。

</div>

## 1.2 大きなファイル

抜けをなくそうとして、必要なことをすべて1つのファイルに書くと、今度は別の問題が起きる。OpenAI は、AI に読ませるプロジェクトの決まりを1つの大きなファイルにまとめたが、うまくいかなかったと報告している[^4]。報告は、次の4つの問題を挙げている。

- 大きなファイルを読み込むと、AI が一度に読み込める量が残り少なくなり、コードや関連する文書を読み込めなくなる
- すべてが重要と書かれていると、AI はどれを優先すればよいのかを判断できない
- 内容がすぐに古くなり、どの決まりが今も正しいかを AI が判断できない
- 1つのかたまりになった文書は、機械で検査しにくい

## 1.3 4つの原則

DS-930 は、AI-Ready にするための原則を4つ挙げている[^1]。

<div class="fit-narrow" markdown>

| 原則 | 意味 |
| --- | --- |
| 構造化 | 見出しや表など、機械が解釈できる構造で書く |
| 文脈の明示 | 何を、なぜ、いつ行うのかを文書の中に書く |
| トレーサビリティ | 要件、設計、実装、テストのつながりを追えるようにする |
| 機械可読性 | 曖昧な語を避け、意味のわかる名前とラベルを付ける |

</div>

## 1.4 文書の構造

4つの原則は考え方で、仕様書の見出しや番号の決め方までは、DS-930 に書かれていない。この資料では、見出し、番号、置き場所などの文書の構造を、4つの原則に沿って具体的に決めていく。決めたことと原則の対応は、10章にまとめる。構造を決めると、AI に実装を任せるときに、次の3つのことができる。

<picture>
  <source media="(max-width: 600px)" srcset="img/structure-roles-narrow.png 2x">
  <img src="img/structure-roles.png" alt="構造の3つの役割。書く場所を決めると、書かれていないことに気づける（3章、5章）。文書を分けると、必要な箇所だけを AI に読ませられる（2章、6章、7章）。形をそろえると、抜けと食い違いを機械で検査できる（4章、8章）">
</picture>

<div class="supplement" markdown>

この資料で決める構造は、各社の実例をもとにした案である（付録 A）。文書の構造を変えると AI の結果がどれだけ変わるのかを、直接比べた研究は見つかっていない。

</div>

## 1.5 サンプル

2章からは、給水ポンプ制御装置のファームウェア `pump-controller` をサンプルにして説明する[^5]。扱う機能は「空運転防止」である。空運転は、水槽の水位が下がったままポンプが運転している状態で、続くとポンプが故障する。空運転防止は、水位が 150 mm 以下の状態が 3 秒続いたら、ポンプを自動で停止する機能である。この 150 mm を水位下限値、停止した後の状態を空運転異常と呼ぶ。

ファームウェアは、次の3つのタスクで動く。

<div class="fit-narrow" markdown>

| タスク | 役割 |
| --- | --- |
| 水位監視タスク | 水位センサーの値を読み、100 ms 周期でポンプ制御タスクへ水位を通知する |
| ポンプ制御タスク | ポンプの運転と停止を決める。空運転防止は、このタスクに追加する |
| 表示タスク | 操作パネルを扱う。運転と停止の指令をポンプ制御タスクへ送り、異常の通知を受けて表示する |

</div>

水位は 100 ms 周期で通知されるので、3 秒は 30 回の通知に当たる。サンプルの主な文書の全文は、付録 B にある。

<div class="key-message" markdown>

AI は、書かれていないことを**推測**で補う。AI-Ready にするには、必要なことを曖昧さなく書き、1つの大きなファイルにまとめず、**必要な箇所だけ**を AI が読める構造にする。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.3「成果物が AI-Ready（AI 可読）であること」の表20。2026年12月17日に、初版が公開された
[^6]: 2026年12月に、Claude Code（Sonnet）で1回実行した結果
[^2]: [Coding Agents Are Guessing: Measuring Action-Boundary Violations in Underspecified DevOps Instructions（arXiv 2607.02294）](https://arxiv.org/abs/2607.02294)。2026年7月。69の作業の指示から、対象や範囲の記述を省いた2,208通りの指示で、Claude Code、Codex、OpenCode を評価した
[^3]: [Clarity Is Not Assumed: Understanding LLM-Based Code Generation under Ambiguous Requirements（arXiv 2604.21505）](https://arxiv.org/abs/2604.21505)。2026年9月の第3版。1,304の関数の要件に、曖昧な記述を入れて評価した
[^4]: [Harness engineering: leveraging Codex in an agent-first world（OpenAI）](https://openai.com/index/harness-engineering/)。2026年2月。1つの製品の開発での報告
[^5]: [ai-ready-study/sample/pump-controller（GitHub）](https://github.com/plug-voice/document/tree/main/ai-ready-study/sample/pump-controller)。この資料のために作成した架空のプロジェクト。文書の検査、単体試験、カバレッジの判定は、実際に実行して確認した
