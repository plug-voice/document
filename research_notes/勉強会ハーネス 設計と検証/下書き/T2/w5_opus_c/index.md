---
hide:
  - toc
---

<div class="hero" markdown>

# LLM 勉強会

GitHub Copilot のモデルの選び方と、会話を続ける・切り替える・圧縮するの判断を、自分でできるようになるための資料

</div>

## 目次

<div class="agenda" markdown>

| 章 | 内容 |
| --- | --- |
| [1. LLM とは](01-llm.md) | 文章の続きを予測する仕組みと、会話を覚えていないこと |
| [2. 各社の LLM](02-models.md) | OpenAI と Anthropic の4段階、用途と単価、選び方 |
| [3. コンテキストウィンドウ](03-context-window.md) | LLM が一度に参照できる量と、その中身 |
| [4. コンテキストの管理](04-context-management.md) | 続ける、切り替える、圧縮する、別のエージェントに任せる |
| [5. ハーネス](05-harness.md) | Copilot と LLM の役割の違い |
| [6. 場面ごとの判断](06-decisions.md) | 作業の始めと途中で、何を選ぶか |

</div>

## この資料の読み方

対象は、GitHub Copilot を VS Code か Copilot CLI で使う、組み込み機器の開発者である。1章から順に読むと、20〜30分で終わる。急ぐときは、6章を先に読み、わからない言葉が出たら前の章に戻る。

モデルの名前、単価、機能は、2026年12月16日に確認した内容である。出典は、各章の最後にある。
