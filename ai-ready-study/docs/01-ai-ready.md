# 1. AI-Ready

デジタル庁の「DS-930 AI 駆動開発実践ガイドブック」は、AI が仕様書と設計書を正確に読み取れる状態を、AI-Ready と呼んでいる[^1]。AI に実装を任せるときは、文書をこの状態にしておく。

## 1.1 仕様の抜け

仕様に抜けや曖昧な記述があると、AI は人に確認せず、推測で補って実装する。次の図は、給水ポンプの制御の仕様を1文だけ渡して、AI に実装を依頼した結果である[^6]。仕様に書かれていない3つのことを、AI が推測で決めた。

<picture>
  <source media="(max-width: 600px)" srcset="img/guess-narrow.png 2x">
  <img src="img/guess.png" alt="仕様「水位が低い状態がしばらく続いたら、ポンプを停止する。」には、何 mm より下を低いとするか、何秒続いたら停止するか、どうなれば運転に戻すかが書かれていない。AI は、100 mm 未満が 5 秒続いたら停止し、運転の指令を受けたら運転に戻す、と決めて実装した">
</picture>

<div class="supplement" markdown>

AI エージェントに、作業の対象や範囲を書いていない指示を渡した研究がある。AI エージェントが人に確認せずに進めた作業の半数以上で、作業の対象か範囲が意図と違っていた[^2]。要件に曖昧な記述を混ぜた別の研究では、評価したすべてのモデルで、コード生成の性能が下がった[^3]。

</div>

## 1.2 大きなファイル

抜けをなくそうとして、必要なことをすべて1つのファイルに書くと、今度は AI が必要な記述を見落とす。OpenAI は、プロジェクトの決まりを1つの大きなファイルにまとめたが、うまくいかなかったと報告している[^4]。報告は、大きなファイルの問題を4つ挙げている。

- 大きなファイルを読むと、AI が一度に扱える量の残りが減り、コードや関連する文書が入らなくなる
- すべてが重要と書かれていると、AI はどれを優先すればよいのかを判断できない
- 内容がすぐに古くなり、どの決まりが今も正しいかを AI が判断できない
- 1つの大きな文書は、機械で検査しにくい

## 1.3 4つの原則

DS-930 は、AI-Ready にするための原則を4つ挙げている[^1]。

<div class="fit-narrow" markdown>

| 原則 | 意味 |
| --- | --- |
| 構造化 | 見出しや表など、機械が解釈できる構造で書く |
| 文脈の明示 | 何を、なぜ、いつ行うのかを成果物の中に書く |
| トレーサビリティ | 要件、設計、実装、テストのつながりを追えるようにする |
| 機械可読性 | 曖昧な語を避け、意味のわかる名前とラベルを付ける |

</div>

## 1.4 文書の構造

この資料では、Markdown で書く仕様書と設計書の構造を、見出しや番号や置き場所まで具体的に決める。DS-930 は、そこまでは示していない。構造を決めると、人は書かれていないことに気づける。AI には必要な箇所だけを読ませられ、抜けと食い違いは機械で検査できる。

<picture>
  <source media="(max-width: 600px)" srcset="img/structure-roles-narrow.png 2x">
  <img src="img/structure-roles.png" alt="構造の3つの役割。書く場所を決めると、書かれていないことに気づける（3章、5章）。文書を分けると、必要な箇所だけを AI に読ませられる（2章、6章、7章）。形をそろえると、抜けと食い違いを機械で検査できる（4章、8章）">
</picture>

<div class="supplement" markdown>

この資料で決める構造は、各社の実例をもとにした案である。実例は、11章にまとめた。文書の構造を変えると AI の結果がどれだけ変わるのかを、直接比べた研究は見つかっていない。

</div>

## 1.5 サンプル

2章からは、給水ポンプ制御装置のファームウェア `pump-controller` をサンプルにして説明する[^5]。扱う機能は「空運転防止」である。空運転は、水槽の水位が下がったままポンプが運転している状態で、続くとポンプが故障する。この装置では、水位が 150 mm 以下のときに、水位が下がったと判定する。この 150 mm を、水位下限値と呼ぶ。

ファームウェアは、水位監視タスク、ポンプ制御タスク、操作パネルを扱う表示タスクの3つで動く。タスクの間では、次の3つのメッセージを送受信する。

<div class="fit-narrow wrap-code" markdown>

| メッセージ | 送信 → 受信 | 内容 |
| --- | --- | --- |
| MSG_LEVEL_UPDATE | 水位監視タスク → ポンプ制御タスク | 水位 `level_mm` と、値が有効かどうかの `sensor_ok` |
| MSG_PUMP_CMD | 表示タスク → ポンプ制御タスク | 操作パネルからの、運転か停止かの指令 `run` |
| MSG_FAULT_NOTIFY | ポンプ制御タスク → 表示タスク | 異常の種類 `fault`（1 は空運転異常）と、そのときの水位 `level_mm` |

</div>

<div class="key-message" markdown>

AI は、書かれていないことを**推測**で補い、大きなファイルでは必要な記述を見落とす。AI-Ready にするには、必要なことを曖昧さなく書き、**必要な箇所だけを読める構造**にする。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.3「成果物が AI-Ready（AI 可読）であること」の表20。2026年12月17日に、初版が公開された
[^6]: 2026年12月に、Claude Code（Sonnet）で1回実行した結果。7.5 で、文書を渡した場合の結果と比べる
[^2]: [Coding Agents Are Guessing: Measuring Action-Boundary Violations in Underspecified DevOps Instructions（arXiv 2607.02294）](https://arxiv.org/abs/2607.02294)。2026年7月。69の作業の指示から、対象や範囲の記述を省いた2,208通りの指示で、Claude Code、Codex、OpenCode を評価した
[^3]: [Clarity Is Not Assumed: Understanding LLM-Based Code Generation under Ambiguous Requirements（arXiv 2604.21505）](https://arxiv.org/abs/2604.21505)。2026年9月の第3版。1,304の関数の要件に、曖昧な記述を入れて評価した
[^4]: [Harness engineering: leveraging Codex in an agent-first world（OpenAI）](https://openai.com/index/harness-engineering/)。2026年2月。1つの製品の開発での報告
[^5]: [ai-ready-study/sample/pump-controller（GitHub）](https://github.com/plug-voice/document/tree/main/ai-ready-study/sample/pump-controller)。この資料のために作成した架空のプロジェクト。文書の検査、単体テスト、カバレッジの判定は、実際に実行して確認した
