# 5. 品質ゲート

AI の生成物は、実装とは独立した手段で自動的に判定し、その結果をもとに人が採否を判断する。

## 5.1 品質ゲート

生成物を次の工程へ進める前に通過させる確認を、品質ゲートと呼ぶ[^1]。規則、型、期待値、正解データで判定できる事項は、Lint やテストなど、同じ入力に同じ結果を返す決定的な手段で確認する。生成 AI による評価だけを、品質ゲートの通過条件にはしない[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/gate-narrow.png 2x">
  <img src="img/gate.png" alt="品質ゲートでの確認。決定的な手段（Lint、SAST、型検査、テスト、差分照合）は、規則、型、期待値、正解データで判定できる事項を確認する。SAST は、脆弱性を検出する静的解析である。生成 AI は、意味的なレビューと、人が確認する事項の整理に使い、生成 AI による評価だけを通過条件にはしない。最終的な採否とリスクの受容は、人が判断する">
</picture>

## 5.2 検証基準

判定の基準になるテストケースの期待結果は、実装を動かした結果からではなく、要求と仕様から人が決める[^3]。テスト駆動開発では、AI がテストと実装を作成し、人が期待結果を確定する[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/criteria-narrow.png 2x">
  <img src="img/criteria.png" alt="テスト駆動開発での AI と人の分担。仕様の例は「複数の警告が同時に発生したときは、優先度が最も高い警告を表示する」。①AI が、仕様からテストを作成する。実装はまだしない。②人が、テストの期待結果を、要求と仕様に照らして確定する。例は「センサー異常（優先度 1）と通信異常（優先度 2）が同時に発生したら、センサー異常を表示する」。③AI が、テストを実行し、失敗することを確認する。④AI が、テストを変更せずに、テストを成功させる最小限の実装を作成する。⑤AI が、テストが成功する状態を保ったまま、コードを整理する">
</picture>

## 5.3 独立した検証

テストに合格した実装が、正しいとは限らない[^2]。

- 実装がテストの入力値にだけ適合している
- テストが実質的に何も検証していない
- テストと実装が同じ形で仕様を誤っている

この問題には、作る手段と確かめる手段を分け、実装とは独立した検証の仕組みを設けて対応する[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/separate-narrow.png 2x">
  <img src="img/separate.png" alt="作る手段は、実装を担う AI。確かめる手段は、実装とは独立した検証で、実装のときに提示しないテストケース、ミューテーションテスト（プログラムに意図的に小さな誤りを加え、テストがそれを検出できるかどうかを確認する）、検証専用の AI（人が仕様から決めた期待結果をもとに、テストを設計する）がある。検証専用の AI の結果も、人による確認の対象である">
</picture>

## 5.4 自動の判定

設計標準やコーディング規約のうち、機械的に判定できる事項は、AI の判断に任せず、Lint や CI で自動的に強制する[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/pr-checks-narrow.png 2x">
  <img src="img/pr-checks.png" alt="AI コーディングエージェントが作成した変更は、プルリクエストを経て main ブランチに反映する。プルリクエストでは、CI が、Lint、SAST、シークレットスキャン、依存関係の脆弱性スキャン、テストとカバレッジ計測を自動で実行し、人がレビューする。自動チェックの合格とレビューを経たときだけ、main ブランチを更新できる。main ブランチへの直接のプッシュは禁止する">
</picture>

判定の目標値は、プロジェクトの特性に応じて設定する。ガイドブックの数値は設定例で、基準ではない[^6]。

<div class="fit-narrow name-narrow" markdown>

| 品質観点 | 目標値の例 | 確認方法の例 |
| --- | --- | --- |
| 機能正確性 | 仕様に対する適合率 100% | テストの実行、動作確認 |
| セキュリティ | OWASP Top 10 の各項目への対応、SAST での検出なし | SAST ツール、セキュリティレビュー |
| コードカバレッジ | 分岐カバレッジ 80%以上。重要なモジュールは 90%以上 | コードカバレッジ計測ツール |
| コーディング規約 | 組織とプロジェクトの規約への準拠 | Lint ツール、コードレビュー |

</div>

## 5.5 人の確認

AI の生成物は、すべて人が確認するが、すべてを精読するわけではなく、確認の方法を対象に応じて選ぶ[^7]。

<picture>
  <source media="(max-width: 600px)" srcset="img/human-scope-narrow.png 2x">
  <img src="img/human-scope.png" alt="人の確認。確認の方法は、個々の内容を直接確認する、生成する方法の妥当性を確認する、検証する仕組みの妥当性を確認する、の3つから対象に応じて選ぶ。重要な設計判断、未解決のリスクの受容、成果物の受入れ判断は、人が行う。テストで確認できない依存関係の変更、設定の変更、セキュリティ、差分に現れない作業は、担当者が内容を説明できることを確認の条件にする">
</picture>

<div class="key-message" markdown>

品質ゲートでは、人が仕様から決めた**検証基準**をもとに、実装とは**独立した手段**で**自動的に判定**する。生成 AI の評価だけを通過条件にせず、採否は人が判断する。

</div>

[^1]: ガイドブックは、品質ゲートという語を定義していない。1.6.3「品質保証の方法」で、「生成 AI による評価のみをもって品質ゲートの通過条件としないことが望ましい」と使っている
[^2]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」②「実装及び検証の自動化」
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」①「検証基準の明確化」
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.2.7「テスト駆動開発の進め方（AI と人間の分担）」
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」④「既存の品質確保策の位置付け」、2.3.6「CI/CD パイプライン設定」
[^6]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.5「品質目標の設定」。OWASP Top 10 は、Web アプリケーションの主要なセキュリティリスクをまとめた文書
[^7]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」③「人間による関与範囲の適正化」
