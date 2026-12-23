# 3. ファイルの分割

SKILL.md には毎回使う内容だけを残し、ほかの内容は、必要なときだけ読み込まれる別のファイルに分ける。

## 3.1 分ける内容

どの依頼でも使う手順は SKILL.md に残し、一部の依頼だけで使う内容は `references/` に分ける[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/split-narrow.png 2x">
  <img src="img/split.png" alt="SKILL.md の内容を分ける例。分ける前は、作業の手順、間違えやすい点、ADC の制約、ログの制約、逸脱の記録の手順が、すべて SKILL.md にある。分けた後は、作業の手順と間違えやすい点を SKILL.md に残し、毎回読み込む。ADC の制約は battery-adc.md、ログの制約は battery-log.md、逸脱の記録の手順は deviation.md として references/ に分け、必要なときだけ読み込む">
</picture>

SKILL.md が500行を超えそうなときは、さらに分ける内容を探す[^1]。

## 3.2 分け方

`references/` のファイルは、一緒に使う内容ごとに分ける。`battery_log.c` だけを直す依頼では、`battery.c` の制約は読み込まれない[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/by-part-narrow.png 2x">
  <img src="img/by-part.png" alt="「battery_log.c の指摘を直して。」と依頼したときに読み込まれるファイル。SKILL.md を読んだ AI は、battery_log.c の制約を書いた battery-log.md と、逸脱の記録の手順を書いた deviation.md を読み込む。battery.c の制約を書いた battery-adc.md は読み込まない">
</picture>

ファイルには、`doc1.md` ではなく `battery-log.md` のように、内容がわかる名前を付ける[^1]。

## 3.3 読み込む条件

SKILL.md には、どのファイルをどの場面で読むかを書く[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/when-to-read-narrow.png 2x">
  <img src="img/when-to-read.png" alt="読み込む条件の悪い例と良い例。悪い例は「詳しくは、references/ を参照する。」で、どのファイルをいつ読むかがわからない。良い例は「src/battery_log.c を修正するときは、references/battery-log.md を読む。」で、読むファイルと場面がわかる">
</picture>

## 3.4 参照の深さ

`references/` のファイルには、すべて SKILL.md から直接リンクする[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/depth-narrow.png 2x">
  <img src="img/depth.png" alt="参照の深さの悪い例と良い例。悪い例は、SKILL.md から constraints.md、constraints.md から battery-log.md へと順にたどる。たどるファイルが増えると、AI が一部しか読まないことがある。良い例は、SKILL.md から battery-adc.md、battery-log.md、deviation.md へ直接リンクする">
</picture>

## 3.5 目次

AI は長いファイルの先頭だけを読むことがあるので、100行を超えるファイルには、先頭に目次を付ける[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/toc-narrow.png 2x">
  <img src="img/toc.png" alt="目次がないファイルと、目次があるファイルの比較。AI が先頭だけを読んだとき、目次がないと、後ろに何が書かれているかがわからない。目次があると、ログの長さ、書式、検査装置との通信、ログの保存のうち、必要な節がわかり、続きを読める">
</picture>

<div class="key-message" markdown>

SKILL.md には、毎回使う内容と、分けたファイルを**読む場面**を書く。ファイルには、内容がわかる名前と目次を付け、SKILL.md から直接リンクする。

</div>

[^1]: [スキル作成のベストプラクティス（Claude Platform Docs）](https://platform.claude.com/docs/ja/agents-and-tools/agent-skills/best-practices)
[^2]: 2026年12月に、Claude Code で3回実行した結果。`battery-adc.md` は1回も読み込まれなかった
[^3]: [Best practices for skill creators（Agent Skills）](https://agentskills.io/skill-creation/best-practices)
