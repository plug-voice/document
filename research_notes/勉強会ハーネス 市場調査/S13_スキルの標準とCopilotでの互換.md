# S13 スキルの標準とCopilotでの互換（2026-12-31 調査）

用語：Copilot には実行の土台（ハーネス）が複数ある。VS Code で選ぶ「Copilot」は Copilot CLI、Copilot app と同じ土台。ほかに VS Code の「Claude」（Claude Agent SDK を組み込んだもの）、「Codex」、「Local」（非推奨。2027年2月までに削除）がある [6]。以下で単に「Copilot」と書くときは、前者の Copilot ハーネスを指す。

## 1. 要点

1. **両方で使う中核は、仕様に沿ったスキル（SKILL.md ＋ scripts/ ＋ references/）にする。** Copilot は `.claude/skills/` を読む [1][7][8]。今回、Copilot CLI 1.0.129 で、このリポジトリの3つのスキルの複製が認識されることを確かめた [T1]。
2. **Claude Code 独自の本文の機能は、Copilot では展開されない。** `$ARGUMENTS`、`${CLAUDE_SKILL_DIR}`、`` !`コマンド` `` は文字のまま渡り、`context: fork` は効かず本体の会話に読み込まれた [T2]。
3. **フックは「読まれるが、同じようには動かない」。** `.claude/settings.json` は読まれ、発火もする [7][11]。しかし、平文の標準出力と `hookSpecificOutput` の入れ子は、モデルに届かなかった。届いたのは最上位の `additionalContext` だけだった [T3]。
4. **このリポジトリの現在のリマインダーのフック（`cat reminder.md`）は、Copilot CLI では何も注入しない** [T3]。
5. **ツールの引数の名前が違う。** ファイル作成の引数は、Copilot では `tool_input.path` で届いた（Claude Code のスクリプトが読むのは `file_path`）[T4]。検査スクリプトはフックの引数に頼らず、ファイルを自分で探す作りにする。
6. **サブエージェント（`.claude/agents/*.md`）は Copilot でも読まれる** [13][T1]。ただし、Copilot のカスタムサブエージェントには、既定では CLAUDE.md などのリポジトリの指示が渡らない [13]。
7. **ワークフロー（`.claude/workflows/*.js`）は、そのまま移せる手段が見つからなかった。** Copilot の dynamic workflows は、拡張機能の中に別の API で書く（公開プレビュー）[14][15]。
8. **プロンプトファイル（`*.prompt.md`）は使わない。** Copilot ハーネスは読まない。スキルにする [9][10]。
9. **「ファイルが読まれる」は「動く」の証明にならない。** 移したら両方で実際に走らせて確かめる（公式も同じ注意）[5]。

## 2. わかったこと

### 2.1 Agent Skills の標準

仕様 [1] の要点は次のとおり。

| 項目 | 内容 |
|---|---|
| 必須 | `name`（64字以内。小文字、数字、ハイフン。親フォルダー名と同じ）、`description`（1024字以内。何をするかと、いつ使うか） |
| 任意 | `license`、`compatibility`（500字以内）、`metadata`、`allowed-tools`（実験的） |
| 読み込み | 名前と説明だけを起動時に読む → 使うときに本文 → 必要なときに scripts/ などを読む |
| 推奨 | 本文は500行未満、5000トークン未満。参照は SKILL.md から1段まで。相対パスで書く |

- 管理は Agentic AI Foundation の憲章の下に置かれている（リポジトリの GOVERNANCE.md）[2]。
- 検証には参照ライブラリの `skills-ref validate` を使う [1]。
- 発動の試験の手引きがある。「使うべき」「使うべきでない」の問い合わせを約20件作り、各3回走らせて発動率を測る。調整用6割と確認用4割に分ける [3]。
- 出力の質の試験は、スキルありとなし（または旧版）の両方で走らせて比べる [4]。
- 手引きは、エージェントは単独でこなせると判断した簡単な作業ではスキルを読まないことがある、と述べる [3]。

### 2.2 Claude Code の拡張と、Copilot の対応

Claude Code は標準に独自の項目を足している [16]。

> "Claude Code extends the standard with additional features like invocation control, subagent execution, and dynamic context injection."
> （Claude Code は、呼び出しの制御、サブエージェントでの実行、文脈の動的な差し込みを、標準に足している）

| 機能 | Claude Code [16] | Copilot CLI [13] | VS Code [7] |
|---|---|---|---|
| `.claude/skills/` の読み込み | ○ | ○ [T1] | Copilot ○ [12]／Claude ○ |
| `name` `description` | 任意・推奨 | 必須 | 必須（名前が不正だと黙って読み込まれない） |
| `disable-model-invocation` `user-invocable` `argument-hint` | ○ | ○（文書に記載） | ○ |
| `allowed-tools` | ○ | ○（書式は違いうる。`shell` などの名前） | 未確認 |
| `context: fork` | ○ | ×（本体に読み込まれた）[T2] | 項目はあるが、設定を有効にする必要がある（機能フラグ付き） |
| `$ARGUMENTS`、`` !`cmd` ``、`${CLAUDE_SKILL_DIR}` | ○ | ×（文字のまま）[T2] | 文書に記載なし（未確認） |
| `model` `effort` `hooks` `paths` `agent` | ○ | 一覧に記載なし | 一覧に記載なし |

- Copilot CLI は、スキル発動時に本文の前へ「Base directory for this skill: …」を付けた [T2]。「このスキルのフォルダーの `scripts/x.py`」と書けば、場所は伝わる。
- 個人用スキルの場所は一致しない。Copilot CLI は 1.0.36 で `~/.claude/` のスキルとエージェントを読むのをやめた（変更履歴）[T5]。個人用は `~/.copilot/skills` か `~/.agents/skills` [13]。Claude Code の文書の読み込み場所の表に `.agents/skills` はない [16]。リポジトリで共有するなら `.claude/skills/` が両方に通じる。
- claude.ai へのアップロードや Skills API では、仕様外の項目があるとエラーになる [16]。

### 2.3 フック

Copilot は次を読む [5][11]：`.github/hooks/*.json`、`.github/copilot/settings.json`、`.claude/settings.json`、`.claude/settings.local.json`。クラウドエージェントが読むのは `.github/hooks/*.json` だけである [11]。VS Code の公式文書はこう注意する [5]。

> "Sharing a hook file location does not establish runtime compatibility."
> （フックのファイルの置き場所が同じでも、実行時の互換があるとは限らない）

| 観点 | 違い |
|---|---|
| イベント名 | PascalCase（`PreToolUse` など）で書くと、snake_case の入力と Claude 流のツール名（`Write` など）になる [11] |
| 設定の形 | Claude の入れ子の matcher 形式は受け付ける（変更履歴 1.0.6）[T5][T3] |
| ツールの引数 | `tool_input.path` で届いた [T4]。編集ツールには `apply_patch` もあり、形が違いうる（未検証） |
| 環境変数 | `CLAUDE_PROJECT_DIR` は CLI では設定されていた [T3]。公式の参照には記載がない。クラウドと VS Code は未確認 |
| `UserPromptSubmit` の出力 | 最上位の `additionalContext` だけがモデルに届いた [T3] |
| `PostToolUse` で exit 2 | Copilot は利用者への警告だけ [11]。stderr はモデルに届かなかった [T4]（Claude Code では Claude に見える [17]） |
| `PreToolUse` の異常終了 | Copilot はどの非ゼロ終了でも拒否（fail-closed）。時間切れは通す [11]。Claude Code は exit 1 などを原則「止めないエラー」にする [17] |
| `Stop` で続行させる | 両方とも `{"decision":"block","reason":…}` と `stop_hook_active` があり、8回連続で打ち切る [11][17] |
| `prompt` 型、`agent` 型 | Claude Code にはモデルで判定する型がある [17]。Copilot の `prompt` 型は `sessionStart` で文字を送るだけ [11] |

悪い例（Claude Code では効くが、Copilot CLI では届かない）：

```sh
cat "$CLAUDE_PROJECT_DIR/.claude/reminder.md"
```

良い例（両方に届く形。Claude Code 2.1.358 は入れ子を、Copilot CLI 1.0.129 は最上位を使った [T3]）：

```python
import json, os, pathlib
p = pathlib.Path(os.environ.get("CLAUDE_PROJECT_DIR", ".")) / ".claude/reminder.md"
t = p.read_text(encoding="utf-8")
print(json.dumps({"additionalContext": t,
    "hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                           "additionalContext": t}}))
```

GitHub の参照 [11] には、コマンド型の `userPromptSubmitted` の出力は捨てられる、という趣旨の記述がある。一方、変更履歴の 1.0.65 は `additionalContext` をモデル向けの入力に含めると述べ [T5]、実測でも届いた [T3]。文書と実装が食い違うので、版が変わるたびに確かめ直す。

### 2.4 サブエージェントとカスタムエージェント

- 読み込み：Copilot CLI は `.github/agents/` の次に `.claude/agents/` を読む [13]。VS Code も Claude 形式を読む [18]。
- 項目：Copilot は Claude のツール名の別名（`Read`、`Edit`、`Grep`、`Bash`、`Task`）を受け付け、知らないツール名は無視する [19]。VS Code の Local は対応するツール名とモデル名を読み替えるが、Claude の実行機能がすべて使えるわけではない [18]。
- `skills`、`permissionMode`、`memory` などの Claude の項目が Copilot CLI で効くかは、CLI の項目一覧に無い（`skills` は VS Code の Copilot 形式にはある）[13][18]。
- 指示の継承：カスタムサブエージェントは、`include-custom-instructions: true` がないと CLAUDE.md などを受け取らない [13]。さらに VS Code が SDK 向けに変換するときは、この項目を引き渡さない [18]。
- 呼び出し方：Copilot は `task` ツール、VS Code の Local は `runSubagent` を使う。指示文にツール名を書くと移らない [20]。
- `.github/agents/*.agent.md` の本文は3万字まで（GitHub の参照）[19]。

### 2.5 ワークフロー、プロンプトファイル、指示ファイル、プラグイン

- Claude Code のワークフローは `.claude/workflows/` の JavaScript で、`agent()`、`parallel()`、`pipeline()` を使う [21]。
- Copilot の dynamic workflows（2026-10-01 公開プレビュー）は、拡張機能で `defineWorkflow` を使い、`ctx.agent` などを呼ぶ [14][15]。考え方は似るが、ファイルは共用できない。CLI では `--experimental` が要る [14]。VS Code の対応は未確認。
- プロンプトファイルは Local だけで動く。VS Code はスキルへの変換を案内している。変換で `agent`、`model`、`tools` の指定は失われる [10]。
- CLAUDE.md は、VS Code では Claude ハーネス用の指示ファイルとされる [22]。Copilot CLI では、本体の会話はリポジトリの指示を受け取る（対象の例に CLAUDE.md が挙がる）[13]。CLI は `.claude/rules/` も読む [13]。
- プラグイン：VS Code は Copilot 形式と Claude 形式の両方に対応するが、すべての部品がどのハーネスでも動く保証はない [23]。

### 2.6 一覧：そのまま動くもの、直せば動くもの、動かないもの

| Claude Code の部品 | Copilot（CLI、VS Code の Copilot） |
|---|---|
| 標準の項目だけのスキルと同梱スクリプト | そのまま動く |
| 独自の置換や差し込み、`context: fork` を使うスキル | 直す必要がある |
| `.claude/agents/` のサブエージェント | 読まれる。指示の継承とモデル指定に注意 |
| コマンド型フック | 読まれる。入出力の調整が必要 |
| `agent` 型、モデル判定の `prompt` 型フック | 同じものは無い |
| ワークフロー | 動かない（作り直し） |
| `.claude/commands/` | CLI は読む [13] |

VS Code で「Claude」ハーネスを選べば、Claude の設定と形式がそのまま使われる [6]。ただし、Copilot の企業管理設定があると、管理者が許可しない限り使えない [6]。

## 3. ハーネスへの使い方

### 3.1 構成の方針

1. 品質の手順は `.claude/skills/<名前>/` に置く。SKILL.md の本文は普通の日本語の指示にする。
2. 機械で判定する検査は `scripts/` の Python にする。引数なしか、パスを引数にして、単独で動くようにする。
3. 検査は、まずスキルの手順から呼ぶ。フックは同じスクリプトを呼ぶ「念押し」にする。フックがない環境でも手順が成り立つようにする。
4. サブエージェントは `.claude/agents/` に1つだけ置く。`.github/agents/` に同じものを複製しない（優先順位で片方が隠れる）。
5. Claude Code のワークフローは「あれば速くなる」部品にする。同じ段取りを SKILL.md にも書く。
6. Copilot 対応が要らないと依頼者が決めるなら、この制約は外してよい（先に確認する価値がある）。

### 3.2 スキルに入れる指示文の案

```markdown
## 実行環境について
- このスキルのフォルダーを基準に、ファイルを参照する（例：scripts/check.py）。
- 公開の前に、次を順に実行する。自動で実行される前提を置かない。
  1. `python3 <このスキルのフォルダー>/scripts/check.py docs/`
  2. サブエージェント `jp-reviewer` に、対象ファイルのパスと
     `references/review-criteria.md` のパスを渡して確認させる。
     サブエージェントを使えない場合は、書き手の文脈を引き継がない
     別の会話で確認させる。
```

サブエージェントの本文には、次を入れる。

```markdown
最初に、渡された references/review-criteria.md と対象ファイルを読む。
CLAUDE.md の内容は渡されていないものとして扱う。
```

frontmatter には `include-custom-instructions: true` を足してもよい。ただし Claude Code 側でこの未知の項目がどう扱われるかは未確認。

### 3.3 フックの作り方の基準（評価の基準にも使える）

- イベント名は PascalCase で書く。
- 文脈の注入は、最上位の `additionalContext` と `hookSpecificOutput` の両方を1つの JSON にして出す（2.3 の例）。`PostToolUse` で Claude Code がこの併記を受け付けることは、今回は試していない。
- 指摘を返すのに exit 2 と stderr だけに頼らない。
- 編集されたファイルは `tool_input.file_path` と `tool_input.path` の両方を見るか、`git diff --name-only` と未追跡ファイルで探す。
- 正常時は exit 0。`PreToolUse` のスクリプトは例外を捕まえる（Copilot では落ちるとツールが拒否される）。
- 続行させる `Stop` は `stop_hook_active` を見て1回で止める。
- クラウドエージェントでも使うなら `.github/hooks/*.json` が要る。`.claude/settings.json` と両方に同じフックを書くと二重に走る [5]。

### 3.4 発動と互換の試験

- スキルは明示的に呼ばせる。CLAUDE.md の表のような指定に加え、依頼の定型文に `/study-material` を含める案がある。ある研究では、指示がない場合の SKILL.md の読み込みは平均約48%、明示すると94%だった（読んでも手順を飛ばすことがある）[24]。
- 版の更新ごとに、次を自動で確かめる：(a) `copilot skill list --json` にスキルが出る、(b) 模擬のモデルに送られた内容に、注入した目印の文字列がある。今回この方法は、GitHub の認証なしで動いた（`COPILOT_PROVIDER_BASE_URL` に自作の応答サーバーを指定）[T1][T3]。

## 4. 効かない、注意が要るという証拠

- **スキルは読まれないことがある。** OpenSkillEval では Claude Opus 4.6 の読み込み率は約20%だった [24]。別の研究の条件なので、今の最上位モデルにそのまま当てはまるとは言えない。
- **スキルの効果には幅がある。** SkillsBench では、人が整えたスキルで合格率が 33.9% から 50.5% に上がった。大きな束より、3モジュール以下の絞ったものがよかった [25]。文章の質を測った研究ではない。
- **フックは保証ではない。** Copilot では時間切れは素通りする [11]。VS Code は、指示やフックは権限やサンドボックスの代わりにならないと述べる [5]。
- **移行の道具は意味を保たない。** フックの自動変換はない [10]。
- **動きが速い。** Local の廃止、dynamic workflows の追加など、2026年の後半だけでも大きく変わった [6][14]。
- **両対応の代償。** 独自機能（fork、差し込み、ワークフロー、agent 型フック）を中核に使えなくなる。

## 5. 出典の一覧

すべて 2026-12-31 に取得して開いた。公式文書のうち、日付の表示を確認できなかったものは「日付未確認」とする。信頼度は高・中・低。

| 番号 | 題名／発行元 | URL | 日付 | 開いた範囲 | 信頼度 |
|---|---|---|---|---|---|
| 1 | Specification／agentskills.io | https://agentskills.io/specification | 日付未確認 | 全文 | 高 |
| 2 | agentskills リポジトリ（GOVERNANCE.md） | https://github.com/agentskills/agentskills | 最新コミット 2026-11-04 | 該当箇所 | 高 |
| 3 | Optimizing skill descriptions | https://agentskills.io/skill-creation/optimizing-descriptions | 日付未確認 | 全文 | 高 |
| 4 | Evaluating skill output quality | https://agentskills.io/skill-creation/evaluating-skills | 日付未確認 | 該当箇所 | 高 |
| 5 | Configure agent hooks／VS Code | https://code.visualstudio.com/docs/agent-customization/hooks | 日付未確認 | 全文 | 高 |
| 6 | Choose an agent harness／VS Code | https://code.visualstudio.com/docs/agents/run/agent-harnesses | 日付未確認 | 全文 | 高 |
| 7 | Agent Skills reference／VS Code | https://code.visualstudio.com/docs/agents/reference/agent-skills-reference | 日付未確認 | 全文 | 高 |
| 8 | About agent skills／GitHub | https://docs.github.com/en/copilot/concepts/agents/about-agent-skills | 日付未確認 | 全文 | 高 |
| 9 | Use prompt files／VS Code | https://code.visualstudio.com/docs/agent-customization/prompt-files | 日付未確認 | 大部分 | 高 |
| 10 | Migrate customizations／VS Code | https://code.visualstudio.com/docs/agent-customization/migrate-customizations | 日付未確認 | 該当箇所 | 高 |
| 11 | Hooks reference／GitHub | https://docs.github.com/en/copilot/reference/hooks-reference | 日付未確認 | 該当箇所 | 高（ただし実装との食い違いあり） |
| 12 | Customization cheat sheet／GitHub | https://docs.github.com/en/copilot/reference/customization-cheat-sheet | 日付未確認 | 全文 | 高 |
| 13 | CLI command reference／GitHub | https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference | 日付未確認 | 該当箇所 | 高 |
| 14 | Dynamic workflows／GitHub Changelog | https://github.blog/changelog/2026-10-01-dynamic-workflows-in-copilot-cli-and-the-copilot-app/ | 2026-10-01 | 全文（要約ツール経由） | 高 |
| 15 | workflows.md／github/copilot-sdk | https://github.com/github/copilot-sdk/blob/main/nodejs/docs/workflows.md | 日付未確認 | 全文（要約ツール経由） | 高 |
| 16 | Skills／Claude Code Docs | https://code.claude.com/docs/en/skills | 日付未確認 | 該当箇所 | 高 |
| 17 | Hooks／Claude Code Docs | https://code.claude.com/docs/en/hooks | 日付未確認 | 該当箇所 | 高 |
| 18 | Custom agent file reference／VS Code | https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference | 日付未確認 | 全文 | 高 |
| 19 | Custom agents configuration／GitHub | https://docs.github.com/en/copilot/reference/custom-agents-configuration | 日付未確認 | 前半 | 高 |
| 20 | Use subagents／VS Code | https://code.visualstudio.com/docs/agents/run/subagents | 日付未確認 | 全文 | 高 |
| 21 | Dynamic workflows／Claude Code Docs | https://code.claude.com/docs/en/workflows | 日付未確認 | 該当箇所 | 高 |
| 22 | Custom instructions／VS Code | https://code.visualstudio.com/docs/agent-customization/custom-instructions | 日付未確認 | 該当箇所 | 高 |
| 23 | Agent plugins／VS Code | https://code.visualstudio.com/docs/agent-customization/agent-plugins | 日付未確認 | 該当箇所 | 高 |
| 24 | OpenSkillEval（Ying ほか、査読の有無は未確認） | https://arxiv.org/html/2605.23657v2 | 2026-05-28 | 前半（要約ツール経由） | 中 |
| 25 | SkillsBench | https://arxiv.org/abs/2602.12670 | 2026-02（以後の改訂日は未確認） | 要旨だけ | 中 |

**実測（今回の調査で実行。Copilot CLI 1.0.129、Claude Code 2.1.358、Linux、非対話の `-p`、模擬のモデル）**

| 番号 | 内容 |
|---|---|
| T1 | `.claude` の複製で `copilot skill list --json` を実行。3スキルを認識。追加した `.claude/agents` のエージェントが、モデルに渡る一覧に出た |
| T2 | 試験用スキルを `skill` ツールで呼ばせ、モデルに渡る本文を確認 |
| T3 | `UserPromptSubmit` の出力の形ごとに、目印の文字列がモデルに届くかを確認（Claude Code でも併記の JSON を確認） |
| T4 | ファイル作成の `PreToolUse`／`PostToolUse` の入力と、exit 2、`additionalContext` の届き方を確認（matcher `Write\|Edit` は一致した） |
| T5 | CLI に同梱の changelog.json を検索 |

試験の作業フォルダー：`/tmp/claude-0/s/479490131189/scratchpad/work/S13/`（模擬サーバーは `fake/`）。信頼度は、この版とこの条件に限れば高い。対話モードでは試していない。

## 6. 調べきれなかったこと

- VS Code の画面上での動作（Copilot、Claude、Local の各ハーネス）。今回の実測は CLI だけ。
- Copilot のクラウドエージェント、Windows、対話モードでのフックの動き。
- `apply_patch` を使うモデルでの、フックの引数の形。
- サブエージェントの `model`、`tools`、`skills` などが Copilot で実際にどう効くか。
- VS Code の Claude ハーネスで、ワークフローと `agent` 型フックが使えるか。
- Claude Code での `include-custom-instructions` の扱いと、`PostToolUse`、`PreToolUse` の併記 JSON。
- スキルの発動率の新しい研究（arXiv 2611.23266）は実施前の計画の論文で、結果はまだない。
- 日本語の指示文に固有の互換の問題についての情報は見つけていない（スキルの日本語の説明文は CLI でそのまま渡った）。

## 検証

別の担当が 2026-12-31 に出典を開き直して確かめた。実測（T1〜T5）は、保存されたログの確認と、Copilot CLI 1.0.129 と模擬モデルでの再実行で確かめた。

| # | 主張 | 出典 | 判定 | 補足 |
|---|---|---|---|---|
| 1 | Copilot は `.claude/skills/` を読み、このリポジトリの3スキルを認識する | [13][7][T1] | 確認できた | 文書の読み込み場所の表に記載あり。複製で `copilot skill list --json` を再実行 |
| 2 | `$ARGUMENTS`、`${CLAUDE_SKILL_DIR}`、`` !`cmd` `` は文字のまま渡り、`context: fork` は効かない | [T2] | 確認できた | 保存ログで確認（再実行はしていない）。CLI のスキル項目一覧にも `context` はない |
| 3 | `UserPromptSubmit` で届くのは最上位の `additionalContext` だけ。`cat reminder.md` は何も注入しない | [T3][11][T5] | 確認できた | 平文、入れ子、最上位の3形を再実行し、最上位だけがモデルに届いた。Claude Code に入れ子が届くことは保存ログで確認。文書は「出力は捨てる」、変更履歴 1.0.65 は含めると記載 |
| 4 | ファイル作成の引数は `tool_input.path`。`PostToolUse` の exit 2 の stderr はモデルに届かない | [T4][11][17] | 確認できた | 保存された入力とログで確認。両社の文書の exit 2 の扱いとも一致 |
| 5 | `PreToolUse` はどの非ゼロ終了でも拒否し、時間切れは通す | [11] | 確認できた | 本文に明記 |
| 6 | `.claude/agents/` は読まれるが、サブエージェントには既定で CLAUDE.md などが渡らない。VS Code の SDK 変換では指定が引き渡されない | [13][18] | 確認できた | 本文に明記 |
| 7 | ワークフローは共用できない。Copilot の dynamic workflows は拡張機能で別の API を使う（公開プレビュー） | [14][15][21] | 確認できた | `defineWorkflow` は [15] にある（[14] にはこの語はない） |
| 8 | プロンプトファイルは Copilot ハーネスで動かない。変換で `agent`、`model`、`tools` は失われる | [9][10] | 確認できた | 本文に明記 |
| 9 | 指示なしの SKILL.md の読み込みは平均約48%、明示で94%。Claude Opus 4.6 は約20%。読んでも手順を飛ばす | [24] | 確認できた | ページの前半で確認。各エージェント100件の抽出に基づく値 |
| 10 | SkillsBench で合格率 33.9% → 50.5%。3モジュール以下の絞ったものがよい | [25] | 確認できた | 要旨で確認 |

訂正した主張と、出典にない主張はなかった。対話モード、VS Code の画面上の動作は、今回も確かめていない。
