# 3. スキル

特定の作業の手順は、カスタム指示ではなく、スキルに書く[^1]。スキルは、その作業をするときだけ読み込まれる[^2]。

## 3.1 SKILL.md

スキルは、手順を書いた `SKILL.md` と、作業に使うファイルをまとめたフォルダである[^2]。

```markdown title=".github/skills/release-notes/SKILL.md"
---
name: release-notes
description: リリースノートを作成する。リリースの準備を依頼されたときや、前回のリリースからの変更点をまとめるときに使う。
---

# リリースノートの作成

1. 前回のリリースからの変更点を、変更履歴で確認する
2. 変更点を「機能追加」「不具合修正」「そのほか」に分ける
3. `assets/template.md` の形式で、リリースノートを作成する
```

`SKILL.md` の本文は、依頼が description に合ったときと、人が `/release-notes` のように name で指定したときだけ読み込まれる[^3][^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/skill-loading-narrow.png 2x">
  <img src="img/skill-loading.png" alt="依頼による、コンテキストウィンドウの違い。依頼が「リリースノートを作成して」または /release-notes のときは、release-notes スキルの name と description に加えて、SKILL.md の本文が読み込まれる。依頼が「tests/test_pwm.c にテストを追加して」のときは、name と description だけが読み込まれ、SKILL.md の本文は読み込まれない">
</picture>

## 3.2 \*.prompt.md

`*.prompt.md` は、よく使うプロンプトを保存しておき、人が `/名前` で呼び出すファイルである[^5]。VS Code は `*.prompt.md` を旧機能とし、新規の作成にはスキルを使うよう案内している[^6]。`*.prompt.md` を読み込むのは、VS Code でエージェントを動かす仕組みのうち、削除が予定されている Local ハーネスだけである[^5][^7][^8]。

<picture>
  <source media="(max-width: 600px)" srcset="img/prompt-files-narrow.png 2x">
  <img src="img/prompt-files.png" alt="SKILL.md と *.prompt.md を読み込むツール。SKILL.md は、VS Code の Copilot ハーネス、Copilot CLI、VS Code の Local ハーネスのすべてが読み込む。Copilot ハーネスは新しいセッションの既定で、Local ハーネスは2027年2月に削除される予定である。*.prompt.md は、VS Code の Local ハーネスだけが読み込む">
</picture>

既存の `*.prompt.md` は、VS Code でスキルに変換できる[^9]。

<div class="key-message" markdown>

人が `/名前` で呼び出す手順も、**`SKILL.md`** に書く。`*.prompt.md` は、新しく作成しない。

</div>

[^1]: [Copilotカスタマイズ機能の比較（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/comparing-customizations)
[^2]: [エージェントのスキル（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/agent-skills)
[^3]: [Specification（Agent Skills）](https://agentskills.io/specification)
[^4]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^5]: [Use prompt files in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/prompt-files)
[^6]: [Customize agents for your workflow（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/overview)
[^7]: [Copilot カスタマイズのチートシート（GitHub Docs）](https://docs.github.com/ja/copilot/reference/customization-cheat-sheet)
[^8]: [VS Code retires the Local harness in February 2027（GitHub Changelog、2026年11月16日）](https://blog.github.com/changelog/2026-11-16-vs-code-retires-the-local-harness-in-february-2027/)
[^9]: [Migrate customizations to the Copilot harness in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/migrate-customizations)
