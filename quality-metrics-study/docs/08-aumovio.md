# 8. AUMOVIO（旧 Continental の車載事業）

AUMOVIO は、V 字モデルの実装と単体試験に AI を使い、規則への適合を、コードを生成した AI とは別の静的解析で検査している。

## 8.1 V 字モデルと AI

AUMOVIO[^1] は、システム設計から、関数の本体と単体テストを AI で生成する[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/v-model-narrow.png 2x">
  <img src="img/v-model.png" alt="V 字モデルのシステム設計、詳細設計、実装、単体試験、結合試験のうち、システム設計から実装の関数の本体と、単体試験の単体テストを AI が生成する">
</picture>

## 8.2 規則の検査

変更はすべて、レビュー、要求へのトレース、MISRA・AUTOSAR の規則の検査を経てから commit する[^3]。規則の検査のツールは、AI が自律的に呼び出すだけでなく、開発者がどのコードにも実行できる[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/verify-tool-narrow.png 2x">
  <img src="img/verify-tool.png" alt="AI エージェントは generate でコードを生成し、edit で修正する。開発者は verify でどのコードも検査できる。commit の条件は、レビュー、要求へのトレース、MISRA・AUTOSAR の検査">
</picture>

<div class="supplement" markdown>

論文は、検査のツールを開発者にも使えるようにした理由を、コードを生成したモデルは、そのコードを判定するのに向かないからだと述べている。2週間の試行では、9人の開発者が最も多く使ったのは検査のツールだった[^3]。

</div>

## 8.3 違反数の限界

AI が生成したコードの関数あたりの違反数は、人が書いた量産コードの半分だったが、品質が高いことを示すものではない[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/violations-narrow.png 2x">
  <img src="img/violations.png" alt="C のコーディング規則の関数あたりの違反数は、AI が生成したコードが 1.22、人が書いた量産コードが 2.45。AI のコードは、検査が数える形を多く含む">
</picture>

AI のコードは、呼び出し元で保証されている NULL チェックなども関数ごとに書き、検査はそれを規則どおりと数えるので、違反数が減る[^3]。

<div class="supplement" markdown>

論文は、組み込みでは、このような重複したチェックがコードサイズを増やし、タイミングの解析を難しくすると指摘している。規格を近似した検査は、規格を満たさなくても数値を良くできるので、検査は commit の前のふるい分けと、生成のコンテキストとして使うとしている[^3]。

</div>

<div class="key-message" markdown>

AUMOVIO は、コードを生成した AI とは別の静的解析を **commit の前の検査**に使い、違反数の少なさを品質の高さとはみなさない。

</div>

[^1]: [Spin-off Automotive（Continental）](https://www.continental.com/en/investors/events/spin-off-automotive/)。AUMOVIO は、Continental の車載事業が分離した会社で、2025年9月18日に上場した
[^2]: [AUMOVIO Boosts Software Development with an Agentic Coding Assistant Powered by Amazon Bedrock（AWS for Industries、2026年1月15日）](https://aws.amazon.com/blogs/industries/aumovio-boosts-software-development-with-an-agentic-coding-assistant-powered-by-amazon-bedrock/)
[^3]: [Generation and Verification: Human-Agent Collaboration for Safety-Critical Automotive Software Engineering（REALM 2026、2026年10月）](https://aclanthology.org/2026.realm-1.38/)。AWS と AUMOVIO の研究者の論文。違反数は、AUMOVIO の規則を正規表現で検査する静的解析で、C の 574個の関数を評価したもの。AI の値は、最も違反数が少なかった Qwen3 32B（プロンプトを工夫したもの）
