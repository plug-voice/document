# 4. 手順と検証

手順の中に検証を入れ、合格するまで AI が修正を繰り返すように書く。

## 4.1 手順の順序

複数の段階がある作業は、番号を付けた手順にし、手順ごとの結果を書く[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/steps-narrow.png 2x">
  <img src="img/steps.png" alt="fix-static-analysis の6つの手順と結果。1 解析する。scripts/analyze.py を使い、指摘の一覧を出力する。2 計画を書く。結果は plan.json。3 計画を検証する。scripts/check_plan.py を使い、「計画に問題なし」になるまで進まない。4 修正するか記録する。references/ を読む。結果は、コードか逸脱の記録。5 もう一度解析する。scripts/analyze.py を使い、「指摘 0 件」を確認する。6 結果を報告する。結果は、対応の一覧の表">
</picture>

手順が多い作業では、AI が手順を飛ばさないように、終わった手順に印を付けるチェックリストも用意する[^1]。

## 4.2 条件分岐

途中で進め方が分かれる作業では、どちらに進むかを決める条件を手順に書く[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/branch-narrow.png 2x">
  <img src="img/branch.png" alt="指摘ごとの進め方。共用のヘッダーの宣言を変更しないと直せない指摘は、逸脱として記録する。references/deviation.md の手順で進める。それ以外の指摘は、コードを修正する。対象のファイルの制約を読んでから進める">
</picture>

## 4.3 検証の繰り返し

コードを修正した後は、スクリプトで検証し、合格するまで修正を繰り返す[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/loop-narrow.png 2x">
  <img src="img/loop.png" alt="検証の繰り返し。修正した後に、scripts/analyze.py でもう一度解析する。指摘が残っていれば、その指摘を修正する。0件になったら合格とし、結果を報告する。3回繰り返しても指摘が残るときは、修正をやめて人に報告する">
</picture>

繰り返す回数に上限を決めておくと、修正できない指摘があっても、AI は同じ修正を続けずに人に報告できる[^2]。

## 4.4 計画の検証

変更する箇所が多い作業では、コードを変更する前に、計画も検証する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/plan-check-narrow.png 2x">
  <img src="img/plan-check.png" alt="計画の検証。AI は、指摘ごとに修正か逸脱かを plan.json に書く。scripts/check_plan.py は、計画にない指摘（battery_log.c:23 bufferAccessOutOfBounds）と、逸脱の理由がない指摘（battery_log.c:11 constParameterPointer）を出力する。AI は計画を直し、「計画に問題なし」と出力されてから、コードを変更する">
</picture>

計画は、スクリプトで検証できるように、JSON などの決まった形式で書く。

<div class="key-message" markdown>

作業の順序と分岐の条件を手順に書き、**計画と結果の両方を検証**して、合格してから次に進むようにする。

</div>

[^1]: [スキル作成のベストプラクティス（Claude Platform Docs）](https://platform.claude.com/docs/ja/agents-and-tools/agent-skills/best-practices)
[^2]: [Unhobbling agent harnesses（claude.dev）](https://claude.dev/blog/unhobbling-agent-harnesses/)
