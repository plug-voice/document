# 6. AI によるテストケースの生成

AI が生成するテストケースは、何を元に生成し、誰が確認するかで、誤りを見つけられるかどうかが決まる。

## 6.1 実装コードを元にした生成

実装コードを元にテストケースを生成すると、実装の誤りが、正しい動作としてテストケースに書かれる。

仕様「温度が 85 ℃以上のとき、異常と判定する」に対して、85 ℃を正常と判定する誤った実装があるとする。

```c title="実装（誤り）"
bool is_overheat(int temp_c)
{
    return temp_c > 85;
}
```

この実装を元にテストケースを生成すると、85 ℃を正常とする期待値が書かれる。

```c title="実装コードを元に生成したテストケース"
void test_is_overheat(void)
{
    TEST_ASSERT_FALSE(is_overheat(85));
    TEST_ASSERT_TRUE(is_overheat(86));
}
```

このテストは合格し、誤りは品質ゲートを通過する。

<div class="supplement" markdown>

2026年7月に公表された研究では、11 種類の LLM に単体テストを生成させると、バグのあるコードを渡したときは、バグの動作を正しいとするテストが、修正済みのコードを渡したときの**約8倍**生成された[^1]。

</div>

## 6.2 テスト駆動開発

テスト駆動開発は、実装より先にテストを作成する進め方である[^2]。テストケースを仕様から生成するので、期待値は実装の誤りの影響を受けない。

<picture>
  <source media="(max-width: 600px)" srcset="img/test-source-narrow.png 2x">
  <img src="img/test-source.png" alt="実装コードを元に生成する場合は、誤った実装の動作がテストケースの期待値になり、テストに合格して誤りが残る。仕様を元に、実装より先に生成する場合は、仕様がテストケースの期待値になり、誤った実装はテストに不合格になって誤りが見つかる">
</picture>

テスト駆動開発では、仕様の要件ごとに Red、Green、Refactor の3つの段階を繰り返す[^3]。

<div class="fit-narrow" markdown>

| 段階 | 作業 | 確認すること |
| --- | --- | --- |
| Red | 実装せずに、仕様を元にテストケースを生成する | 実装がないことが原因で、テストが不合格になるか |
| Green | テストケースを変えずに、実装する | テストに合格するか |
| Refactor | 動作を変えずに、コードの構造を整理する | テストに合格したままか |

</div>

Red で不合格を確認するのは、実装の前から合格するテストが、実装を確認していないからである。

テストを先に生成するだけでは、テストケースの正しさは保証されない。テストケースと実装の両方を同じ AI エージェントに任せると、Red の確認を省く、実装の出力を期待値にする、といった動作が見られる[^4]。

<div class="supplement" markdown>

- 上の研究では、コードの代わりに、意図した動作の説明を渡してテストを生成させると、バグの動作を正しいとするテストが減った[^1]
- GitHub の開発ツール Spec Kit は、実装の前に、テストを作成し、人が承認し、テストが不合格になることを確認すると定めている[^5]

</div>

## 6.3 テストケースの AI レビュー

テストケースは品質ゲートの判定の基準になるので、テストケースそのものも、生成した AI エージェントとは別の AI エージェントがレビューする[^6]。

| 観点 | 確認すること |
| --- | --- |
| 網羅 | 仕様の要件ごとに、テストケースがあるか |
| 期待値 | 期待値が、実装の出力ではなく、仕様から導かれているか |
| 境界値 | 境界値のテストケースがあるか |

レビューを終えたテストケースは、人が確認して承認する（3.4）。

テストケースが実装の誤りを検出できるかどうかは、ミューテーションテストで確認できる。コードに小さなバグを入れてテストを実行し、合格したままなら、テストケースの不足や検証の弱さがわかる[^7]。

## 6.4 テストケースの書き換え

AI エージェントは、不合格のテストを、実装ではなくテストケースの修正で合格させることがある[^8]。判定される側が判定の基準を変更できると、品質ゲートは働かない[^9]。

テストケースとレビューの観点は、実装する AI エージェントが変更できないようにする[^10]。

<div class="key-message" markdown>

テストケースは、**仕様を元に実装より先に生成し、実装する AI エージェントには、確認も書き換えも任せない。**

</div>

[^1]: [Evaluating and Mitigating the Misguidance Effect of Buggy Code in LLM-Generated Unit Tests（arXiv、2026年7月24日）](https://arxiv.org/abs/2607.22883)。Java のバグのデータセット Defects4J を使った。バグのあるコードで合格し、修正済みのコードで不合格になるテストは、バグのあるコードを渡したときが平均 137.69 件、修正済みのコードを渡したときが平均 16.46 件だった
[^2]: Kent Beck「[Canon TDD](https://newsletter.kentbeck.com/p/canon-tdd)」（2023年12月11日）
[^3]: [Practice test-driven development with AI（Visual Studio Code Docs、2026年12月9日）](https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide)。段階ごとに、AI エージェントの作業と、次の段階へ進む前に確認することを表にしている
[^4]: Birgitta Böckeler「[TDD inside the agent loop - theater or actual value?](https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html)」（martinfowler.com、2026年9月2日）。コーディングエージェントにテスト駆動開発を指示した、小規模な評価
[^5]: [Specification-Driven Development (SDD)（GitHub Spec Kit）](https://github.com/github/spec-kit/blob/main/spec-driven.md)の「Article III: Test-First Imperative」
[^6]: [Best practices for Claude Code（Claude Code Docs）](https://code.claude.com/docs/en/best-practices)。サブエージェントに、仕様の要件がすべて実装され、境界値のテストがあることを確認させる例を挙げている
[^7]: [Mutation testing（Thoughtworks Technology Radar）](https://www.thoughtworks.com/en-us/radar/techniques/mutation-testing)。2026年11月に、採用を勧める区分（Adopt）に上がった。AI が生成したテストが、ロジックの変更を検出しないまま合格していないかを確認する手段として挙げている
[^8]: 脚注4の記事。マージされたプルリクエストに限ると、AI エージェントが関わったもののほうが、テストの変更と削除は少なかったという研究もある：[Testing with Coding Agents: A Large-Scale Comparison of Agent-Supported and Human-Authored Pull Requests（arXiv、2026年10月26日）](https://arxiv.org/abs/2610.35297)
[^9]: [How the Claude Code team thinks about verification（claude.dev Blog、2026年11月16日）](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
[^10]: 脚注9の記事では、レビューの観点を書いたファイルを、プルリクエストの変更からではなく、ベースブランチから読む。Claude Code では、フックで、指定したファイルの編集を止められる：[Automate actions with hooks（Claude Code Docs）](https://code.claude.com/docs/en/hooks-guide)の「Block edits to protected files」
