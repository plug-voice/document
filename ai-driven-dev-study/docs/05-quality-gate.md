# 5. 品質ゲート

品質ゲートは、AI の生成物を次の工程へ進める前に行う確認である[^1]。ツールが自動的に判定し、その結果を見て人が採用するかどうかを判断する。

## 5.1 確認の分担

品質ゲートでは、ツール、生成 AI、人が分担して生成物を確認する。規則や期待値で判定できることは、Lint やテストのように、何度実行しても同じ結果になるツールで判定する。生成 AI にはレビューを任せるが、生成 AI の評価だけでは品質ゲートを通過させない。採用するかどうかは、人が判断する[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/gate-narrow.png 2x">
  <img src="img/gate.png" alt="品質ゲートでの確認。何度実行しても同じ結果になる手段（Lint、SAST、型検査、テスト、差分照合）は、規則、型、期待値、正解データで判定できることを確認する。SAST は、脆弱性を検出する静的解析である。生成 AI は、内容のレビューと、人が確認する点の整理に使い、生成 AI の評価だけでは通過させない。採用するかどうかと、リスクを受け入れるかどうかは、人が判断する">
</picture>

## 5.2 検証基準

テストで判定するときの正しさの基準は、人が決める。人が期待結果を確定したテストケースを、検証基準と呼ぶ。期待結果は要求と仕様から決め、実装を動かした結果を期待結果にしない[^3]。テスト駆動開発では、テストと実装を AI が作成し、期待結果を人が確定する[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/criteria-narrow.png 2x">
  <img src="img/criteria.png" alt="テスト駆動開発での AI と人の分担。仕様の例は「複数の警告が同時に発生したときは、優先度が最も高い警告を表示する」。①AI が、仕様からテストを作成する。実装はまだしない。②人が、テストの期待結果を、要求と仕様に照らして確定する。例は「センサー異常（優先度 1）と通信異常（優先度 2）が同時に発生したら、センサー異常を表示する」。③AI が、テストを実行し、失敗することを確認する。④AI が、テストを変更せずに、テストを成功させる最小限の実装を作成する。⑤AI が、テストが成功する状態を保ったまま、コードを整理する">
</picture>

## 5.3 独立した検証

実装する「作る手段」と、検証する「確かめる手段」は分ける[^2]。テストに合格した実装にも、次のような誤りが残ることがあるためである。

- 実装がテストの入力値でしか正しく動かない
- テストが実際には何も検証していない
- テストと実装が同じように仕様を取り違えている

<picture>
  <source media="(max-width: 600px)" srcset="img/separate-narrow.png 2x">
  <img src="img/separate.png" alt="作る手段は、実装する AI。確かめる手段は、実装とは独立した検証で、実装のときに AI に見せないテストケース、ミューテーションテスト（プログラムにわざと小さな誤りを入れ、テストが検出できるかどうかを確認する）、検証専用の AI（人が仕様から決めた期待結果をもとに、テストを設計する）がある。検証専用の AI の結果も、人が確認する">
</picture>

## 5.4 自動の判定

品質ゲートの判定は、CI のツールで自動的に行う。AI が作成した変更はプルリクエストにし、CI のチェックに合格しなければ main ブランチに入れない[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/pr-checks-narrow.png 2x">
  <img src="img/pr-checks.png" alt="AI コーディングエージェントが作成した変更は、プルリクエストを通して main ブランチに反映する。プルリクエストでは、CI が、Lint、SAST、シークレットスキャン、依存関係の脆弱性スキャン、テストとカバレッジ計測を自動で実行し、人がレビューする。自動チェックに合格し、レビューを通った変更だけが、main ブランチに入る。main ブランチへの直接のプッシュは禁止する">
</picture>

合格とする目標値は、プロジェクトに合わせて決める。表は、ガイドブックの設定例である[^6]。

<div class="fit-narrow name-narrow" markdown>

| 品質観点 | 目標値の例 | 確認方法の例 |
| --- | --- | --- |
| 機能正確性 | 仕様への適合率 100% | テストの実行、動作確認 |
| セキュリティ | OWASP Top 10 の各項目への対応、SAST での検出なし | SAST ツール、セキュリティレビュー |
| コードカバレッジ | 分岐カバレッジ 80%以上。重要なモジュールは 90%以上 | コードカバレッジ計測ツール |
| コーディング規約 | 組織とプロジェクトの規約に沿っている | Lint ツール、コードレビュー |

</div>

## 5.5 人の確認

AI の生成物は、すべて人が確認する。確認の方法は3つあり、対象に合わせて選ぶ[^7]。

<picture>
  <source media="(max-width: 600px)" srcset="img/human-scope-narrow.png 2x">
  <img src="img/human-scope.png" alt="人の確認。確認の方法は、内容を直接確認する、生成の方法を確認する、検証の仕組みを確認する、の3つから対象に合わせて選ぶ。重要な設計判断、残ったリスクを受け入れるかどうか、成果物を受け入れるかどうかは、人が判断する。依存関係の変更、設定の変更、セキュリティ、差分に現れない作業は、担当者が内容を説明できることを確認の条件にする">
</picture>

<div class="key-message" markdown>

品質ゲートでは、人が仕様から決めた**検証基準**を使い、実装とは**独立した手段**で**自動的に判定**する。生成 AI の評価だけでは通過させず、採用するかどうかは人が判断する。

</div>

[^1]: ガイドブックは、品質ゲートという語を定義していない。1.6.3「品質保証の方法」で、「生成 AI による評価のみをもって品質ゲートの通過条件としないことが望ましい」と使っている
[^2]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」②「実装及び検証の自動化」
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」①「検証基準の明確化」
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.2.7「テスト駆動開発の進め方（AI と人間の分担）」
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」④「既存の品質確保策の位置付け」、2.3.6「CI/CD パイプライン設定」
[^6]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.5「品質目標の設定」。OWASP Top 10 は、Web アプリケーションの主要なセキュリティリスクをまとめた文書
[^7]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」③「人間による関与範囲の適正化」
