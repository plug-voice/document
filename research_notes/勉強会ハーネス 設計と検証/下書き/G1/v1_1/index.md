---
hide:
  - toc
---

<div class="hero" markdown>

# LLM 勉強会

</div>

GitHub Copilot を VS Code と Copilot CLI で使う開発者に向けて、LLM の仕組みと、モデルやセッションの使い分けを説明する。20〜30分で読み終わる。

<div class="key-message" markdown>

LLM は会話の内容を保持しない。Copilot が毎回、**会話の履歴全体を LLM に送信している**。このため、モデルは作業の難易度と単価で選択し、話題が変わったらセッションを切り替える。

</div>

## 目次

<div class="agenda" markdown>

| 章 | 内容 |
| --- | --- |
| [1. LLM とは](01-llm.md) | LLM の定義、トークン、会話が続いているように見える理由 |
| [2. モデルの4段階](02-models.md) | Anthropic と OpenAI のモデルの用途と単価、段階の選択 |
| [3. コンテキストウィンドウ](03-context-window.md) | サイズの制限、マルチエージェント、コンパクト、セッションの切り替え |
| [4. ハーネス](04-harness.md) | 人と LLM の間で Copilot が行っている処理 |

</div>

## 資料全体で使う例

UART ドライバ（`uart-driver`）で、受信データの一部が欠ける不具合が起きている。この不具合を Copilot に調査させ、修正させる。

<div class="supplement" markdown>

この例は、説明のために作成したものである。

</div>

## 最初に試す操作

Copilot CLI で `/context` を実行し、コンテキストウィンドウの内訳を確認する。VS Code での操作と内訳の見方は [3.2](03-context-window.md#32) で説明する。
