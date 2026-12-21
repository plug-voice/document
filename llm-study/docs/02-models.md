# 2. 各社の LLM

Anthropic と OpenAI のモデルは、性能と単価の違う4段階に分かれているので、作業の難しさに合わせて選ぶ。

## 2.1 モデルの段階

Anthropic の Claude と OpenAI の GPT には、どちらも4段階のモデルがある[^1][^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/tiers-narrow.png 2x">
  <img src="img/tiers.png" alt="Anthropic のモデルは、上位から順に Claude Fable 5.2、Claude Opus 5.5、Claude Sonnet 5.5、Claude Haiku 5.5。OpenAI のモデルは、上位から順に GPT-6.3 Astra、GPT-6.2 Sol、GPT-6.1 Terra、GPT-6 Luna。上位のモデルほど、単価が高い">
</picture>

一般に、パラメータ（1.3）の多いモデルほど性能は高いが、回答の生成に計算資源を多く使うので、単価も高い[^3]。

<div class="supplement" markdown>

Anthropic と OpenAI は、各モデルのパラメータ数を公表していない。Anthropic は、Haiku を小型のモデル、Sonnet と Opus を Haiku より大きなモデルと呼んでいる[^4]。

</div>

## 2.2 公式の用途

各社が示す用途は、上位のモデルほど、難しく長時間にわたる作業である[^1][^2]。

| モデル | 各社が示す用途 |
| --- | --- |
| Claude Fable 5.2 | 高度な推論や長時間の自律的な作業 |
| Claude Opus 5.5 | 長時間の自律的なコーディングやナレッジワーク |
| Claude Sonnet 5.5 | 速度と性能の両方が求められる作業 |
| Claude Haiku 5.5 | 分類、抽出、振り分けなど、応答の速さが求められる大量の処理 |
| GPT-6.3 Astra | 最も難易度の高いプロジェクト |
| GPT-6.2 Sol | コーディングから大規模な AI エージェントの運用まで、日常の作業全般 |
| GPT-6.1 Terra | 画像の理解、正確なコンピュータ操作、自然な文章の作成 |
| GPT-6 Luna | 範囲を絞った大量の処理 |

## 2.3 単価

GitHub Copilot でこれらのモデルを使うときの料金は、入力と出力のトークン数に、モデルごとの単価を掛けた額になる[^5]。100万トークンあたりの単価は、最上位と最下位のモデルで**80倍**の差がある。

<div class="bars" markdown>

| モデル | 入力 | 出力 |
| --- | --- | --- |
| Claude Fable 5.2 | $8.00 | <meter value="40" max="40"></meter> $40.00 |
| Claude Opus 5.5 | $4.00 | <meter value="20" max="40"></meter> $20.00 |
| Claude Sonnet 5.5 | $2.00 | <meter value="10" max="40"></meter> $10.00 |
| Claude Haiku 5.5 | $0.10 | <meter value="0.5" max="40"></meter> $0.50 |
| GPT-6.3 Astra | $8.00 | <meter value="40" max="40"></meter> $40.00 |
| GPT-6.2 Sol | $2.00 | <meter value="10" max="40"></meter> $10.00 |
| GPT-6.1 Terra | $1.00 | <meter value="5" max="40"></meter> $5.00 |
| GPT-6 Luna | $0.10 | <meter value="0.5" max="40"></meter> $0.50 |

</div>

<div class="supplement" markdown>

GitHub Copilot では、料金が AI クレジットに換算され、プランに含まれるクレジットから差し引かれる。1クレジットは0.01ドルである[^6]。

</div>

## 2.4 エフォートレベル

エフォートレベルは、LLM が回答の前にどれだけ思考するかの設定である[^7]。上げると、思考に使うトークンが増え、複雑な問題では回答の質が上がることがあるが、料金と時間も増える[^8]。

<picture>
  <source media="(max-width: 600px)" srcset="img/effort-narrow.png 2x">
  <img src="img/effort.png" alt="エフォートレベルと出力のトークンの関係。エフォートレベルを低、中、高と上げるほど、回答の前に思考に使うトークンが増える。回答のトークンは変わらない。思考のトークンが増えるほど、料金と時間が増える">
</picture>

エフォートレベルは、VS Code ではチャットの入力欄のモデルピッカーで、Copilot CLI では `/model` で、モデルと一緒に選ぶ[^9]。

## 2.5 選び方

まず Sonnet か Terra を使い、作業の難しさに合わせて、エフォートレベル、モデルの順に変える[^10][^8][^11]。

<picture>
  <source media="(max-width: 600px)" srcset="img/choose-narrow.png 2x">
  <img src="img/choose.png" alt="選び方の順序。Sonnet か Terra から、エフォートレベルは既定のまま始める。単純な作業や繰り返しの作業には、Haiku か Luna を使う。複雑な作業では、エフォートレベルを上げる。それでも期待した結果が得られないときは、上位のモデル（Opus、Sol、Fable、Astra）に変える">
</picture>

<div class="key-message" markdown>

モデルは**上位**ほど難しい作業に向き、**単価**が高い。**Sonnet** か **Terra** から始め、作業の難しさに合わせて、エフォートレベルとモデルを変える。

</div>

[^1]: [Models overview（Claude Platform Docs）](https://platform.claude.com/docs/en/models/overview)。2026年12月時点のモデル
[^2]: [Models（OpenAI API）](https://developers.openai.com/api/docs/models)。2026年12月時点のモデル
[^3]: [Gemma 4 model overview（Gemma Docs）](https://gemma.ai/models/gemma-4/)。Google は、パラメータ数を公表している Gemma のモデルについて、パラメータの多いモデルは、一般に性能が高いが、実行に必要な処理、メモリ、電力が増える、としている ／ [Choice of agent host（Microsoft Learn）](https://learn.microsoft.com/en-us/agents/architecture/host-platform)。規模の大きいモデルは、複雑な作業で質の高い結果を出すが、トークンあたりの料金が高い、としている
[^4]: [Introducing Claude Haiku 5.5（Anthropic、2026年10月7日）](https://www.anthropic.com/claude-haiku-5-5)。Haiku 5.5 を「small model」、Sonnet 5.5 と Opus 5.5 を「our larger models」と書いている
[^5]: [GitHub Copilot のモデルと価格設定（GitHub Docs）](https://docs.github.com/ja/copilot/reference/copilot-billing/models-and-pricing)。単価は、2026年12月時点の米ドルでの価格。入力が一定のトークン数（OpenAI のモデルは 272K、Claude Haiku 5.5 は 100K）を超えると、これより高い単価が適用される
[^6]: [GitHub Copilot のモデルと価格設定（GitHub Docs）](https://docs.github.com/ja/copilot/reference/copilot-billing/models-and-pricing) ／ [Updates to GitHub Copilot billing and plans（GitHub Changelog、2026年6月1日）](https://blog.github.com/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/)。2026年6月1日から、すべてのプランが AI クレジットでの課金になった
[^7]: [Effort（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/effort) ／ [Reasoning models（OpenAI API）](https://developers.openai.com/api/docs/guides/reasoning)。思考のトークンは、出力のトークンとして課金される
[^8]: [GitHub Copilotでサポートされている AI モデル（GitHub Docs）](https://docs.github.com/ja/copilot/reference/ai-models/supported-models) ／ [AI language models in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/language-models)。どちらも、エフォートレベルは既定のまま使い、複雑な作業のときだけ上げるよう勧めている。エフォートレベルを、GitHub Docs は「推論レベル」、Visual Studio Code Docs は「thinking effort」と呼んでいる
[^9]: [AI language models in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/language-models) ／ [GITHUB COPILOT CLI コマンド リファレンス（GitHub Docs）](https://docs.github.com/ja/copilot/reference/copilot-cli-reference/cli-command-reference)
[^10]: [AI モデルの比較（GitHub Docs）](https://docs.github.com/ja/copilot/reference/ai-models/model-comparison)。使うモデルがわからないときは、汎用のモデルから始めるよう勧めている
[^11]: [Choosing the right model（Claude Platform Docs）](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)。多くの場合、モデルを変えるより、エフォートレベルの調整のほうが有効だとしている
