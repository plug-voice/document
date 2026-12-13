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

Copilot は、すべてのスキルの name と description を先に読み込み、依頼が description に合ったスキルだけ、本文を読み込む[^3]。人が `/release-notes` のように、name で指定することもできる[^4]。

## 3.2 \*.prompt.md

`*.prompt.md` は、よく使うプロンプトを保存しておき、人が `/名前` で呼び出すファイルである[^5]。VS Code は `*.prompt.md` を旧機能とし、新規の作成にはスキルを使うよう案内している[^6]。Copilot CLI は、`*.prompt.md` を読み込まない[^7]。

<div class="supplement" markdown>

VS Code には、エージェントを動かす仕組みとして、新しいセッションで既定の Copilot ハーネスと、以前からの Local ハーネスがある。`*.prompt.md` を読み込むのは Local ハーネスだけで、Local ハーネスは2027年2月に削除される予定である[^8]。

</div>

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
