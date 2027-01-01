---
hide:
  - toc
---

<div class="hero" markdown>

# LLM 勉強会

</div>

GitHub Copilot を VS Code と Copilot CLI で使用している開発者に向けた、LLM の入門資料である。20〜30分で読み終わる。

<div class="key-message" markdown>

LLM は**会話の内容を保持しない**。Copilot が毎回、会話の履歴全体を LLM に送信している。

</div>

このため、モデルは作業の難易度と単価で選択し、話題が変わったらセッションを切り替える。

## 目次

<div class="agenda" markdown>

| 章 | 内容 |
| --- | --- |
| [1. LLM とは](01-llm.md) | LLM の仕組みと、会話が続いているように見える理由 |
| [2. モデルの4段階](02-models.md) | Anthropic と OpenAI のモデルの用途、単価、選び方 |
| [3. コンテキストウィンドウ](03-context-window.md) | LLM が1回に参照できる量の上限と、空きを確保する方法 |
| [4. ハーネス](04-harness.md) | 人と LLM の間で Copilot が行っている処理 |

</div>

## 最初に試す操作

Copilot CLI で `/context` を実行し、コンテキストウィンドウの内訳を確認する。VS Code では、チャットの入力欄にある内訳の表示を確認する。表示の読み方は [3.3](03-context-window.md#33) で説明する。

## 資料で使用する例

UART ドライバ（`uart-driver`）の受信データが欠落する不具合を、Copilot に調査、修正させる作業を例にする。ドライバ、不具合、図の中の会話は、説明のために作成したものである。
