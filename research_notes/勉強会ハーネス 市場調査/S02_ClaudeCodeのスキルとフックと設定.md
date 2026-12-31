# S02 ClaudeCodeのスキルとフックと設定

調査日：2026-12-31。公式ドキュメントは同日に取得した版（ページに更新日の表示はない）。この環境の Claude Code は 2.1.358（クラウド実行）。[n] は末尾の出典番号。

## 1. 要点（ハーネスの設計に使える順）

1. **例外のない決まりは、文章ではなくコマンド型フックに移す。** CLAUDE.md、スキル、output style は「守ろうとする指示」で、強制ではない。プロンプト型・エージェント型フックも別のモデルの判断なので、決定的ではない [4][5][6]。
2. **公開の門は3層にする。** (ア) PreToolUse フック、(イ) 記録ファイルの書き込み禁止、(ウ) GitHub のブランチ保護と必須チェック。(ア)(イ) はコマンドの書き方を変えれば抜けられるので、境界にはならない（今回の試作でも抜けた）。確実に止めるのは (ウ) [8][9][12]。（検証：[12] によると、ブランチ保護の制限は、既定ではリポジトリの管理者権限を持つ人には適用されない。(ウ) で確実に止めるには、管理者にも適用する設定を有効にし、エージェントが使う認証に、保護を回避・変更できる権限がないことを確かめる必要がある。）
3. **フックはリポジトリの `.claude/settings.json` に置く。** クラウドでは、ユーザー側の設定は読まれない。リポジトリのフックは「1つのリポジトリで始め、後から追加していないセッション」でしか動かない。プロジェクトのクラウドスレッドでは動かない [10][9]。
4. **合格の記録は「資料の内容の指紋（ハッシュ）」に結び付け、書き手ではなくスクリプトか SubagentStop フックが書く。** 公開のあとに直した、古い合格を使い回した、を機械的に防げる（本報告の提案）。
5. **返信3行は Stop フックの `last_assistant_message` で調べられる。** transcript は形式が非公開で版ごとに変わり、書き込みも遅れるので読まない [1][13]。ただし、長い返信は一度画面に出た後で書き直される。
6. **スキルの「必ず守る」部分は先頭に置き、短くする。** 圧縮（compaction）後に残るのは、スキルごとに先頭5,000トークン、合計25,000トークンまで [3]。このリポジトリの `study-material/SKILL.md` は9,393字あり、後ろが落ちる可能性がある（トークン数は未測定）。
7. **CLAUDE.md は200行未満が公式の目安。** 長いほど守られにくい [4]。指示の数が増えると守る率が下がるという研究もある [15]。約8万字の禁止一覧を読ませる方式が効かなかったことと合う。
8. **評価者は書き手と分ける。ただし分けるだけでは足りない。** Anthropic の実践でも、評価役の Claude は問題を見つけた後で自分を説得して合格にすることがあり、人の判断と比べながら指示を何度も直した [14]。
9. **スキルの自動起動に頼らない。** Vercel の評価では56%の事例でスキルが呼ばれなかった [17]。公開や手順の切り替えは、利用者が `/名前` で起動するか、フックで扱う。
10. **ハーネスは、あり・なしの比較で評価する。** 公式の仕組みとして `claude plugin eval` と skill-creator がある [3][11]。

## 2. わかったこと

### 問い1：スキルの frontmatter [3]

すべて任意。推奨は `description` だけ。**未知の項目名は、エラーなしで無視される**（綴り間違いに気づけない）。YAML が壊れると、本文だけが読み込まれ、項目はすべて未設定になる。`claude plugin validate .claude/skills` で調べられる。

| 項目 | 意味 |
| --- | --- |
| `name` | `/` メニューの名前。省略時はフォルダ名 |
| `description` | 何をするか、いつ使うか。自動起動の判断材料。`when_to_use` と合わせて一覧では1,536字で切れる |
| `when_to_use` | 起動の言い回しの例など |
| `argument-hint` | 補完で出る引数のヒント |
| `arguments` | 位置引数に名前を付ける（`$name` で参照） |
| `disable-model-invocation` | `true` で Claude は自分から起動できない。説明もコンテキストに載らない。サブエージェントへの事前読み込みもできない |
| `user-invocable` | `false` で `/` メニューから隠し、利用者は起動できない（Claude は起動できる） |
| `allowed-tools` | 起動中、許可の確認なしで使えるツール。制限ではない。次の利用者の発言で消える |
| `disallowed-tools` | 起動中、拒否するツール（fork でなければ、そのターンの終わりまで） |
| `model` | `/名前` で起動したターンのモデル。**Claude が自分で起動した場合は、セッションのモデルのまま**。fork では子のモデル |
| `effort` | `low`〜`max`。そのターンの残り（fork では子） |
| `context: fork` | 会話の履歴を持たないサブエージェントで実行する。SKILL.md の本文が指示文になる |
| `agent` | fork で使う型（既定は `general-purpose`。`Explore`、`Plan`、独自の型） |
| `background` | fork の既定は背景実行。`false` で結果を待つ |
| `hooks` | スキルに付くフック。起動するまで登録されない。`once` はここだけで有効 |
| `paths` | このパスのファイルを扱うときに有効になる glob |
| `shell` | `bash` / `powershell` |
| `metadata`、`license`、`compatibility` | 記録用。Claude Code は動作に使わない |

claude.ai へのアップロードや Skills API では、`name`、`description`、`license`、`compatibility`、`metadata`、`allowed-tools` の6項目以外はエラーになる [3]。

**引数と差し込み**
- `$ARGUMENTS`、`$ARGUMENTS[N]`、`$N`（0始まり）、`$name`、`${CLAUDE_SKILL_DIR}`、`${CLAUDE_PROJECT_DIR}`、`${CLAUDE_SESSION_ID}`、`${CLAUDE_EFFORT}` など。本文に置き場所がなければ、末尾に `ARGUMENTS: …` が付く。
- 動的な差し込みは ``!`コマンド` ``（行頭か空白の直後）と ```` ```! ```` のブロック。**コマンドが1つ失敗すると、スキル全体の起動が中止される。** 検査スクリプトのように1で終わるものには `|| true` を付ける。
- 差し込みコマンドには PreToolUse フックが効かない（`PreSkillShellCommand` を使う）。

**読み込みの寿命**：起動すると本文は会話に残り、以後のターンでファイルを読み直さない。原文は "write guidance that should apply throughout a task as standing instructions rather than one-time steps"（一度きりの手順ではなく、作業全体に当てはまる形で書く）[3]。

**Anthropic のスキル作成の指針** [7]：本文は500行未満。参照ファイルは SKILL.md から1段だけ。壊れやすい操作は「自由度を低く」（指定のスクリプトをそのまま実行）。検査して直して繰り返す流れと、機械で検証できる中間成果物。文書を書き込む前に、評価を3件以上作る。

### 問い2：フック [1][2]

**種類**は5つ：`command`、`http`、`mcp_tool`、`prompt`（1回のモデル判定）、`agent`（ツールを使って最大50ターン調べる。実験的で、本番には command が推奨）。

**全イベント**
- セッション：`SessionStart`（`startup`/`resume`/`clear`/`compact`/`fork`。command と mcp_tool のみ）、`Setup`、`SessionEnd`、`InstructionsLoaded`、`ConfigChange`、`CwdChanged`、`DirectoryAdded`、`FileChanged`
- ターン：`UserPromptSubmit`、`UserPromptExpansion`（手打ちの `/名前`）、`Stop`、`StopFailure`、`Interrupt`
- ツール：`PreToolUse`、`PermissionRequest`、`PermissionDenied`、`PostToolUse`、`PostToolUseFailure`、`PostToolBatch`、`PreSkillShellCommand`
- 子と課題：`SubagentStart`、`SubagentStop`、`TaskCreated`、`TaskCompleted`、`TeammateIdle`
- その他：`PreCompact`、`PostCompact`、`PreModelSwitch`、`PostModelSwitch`、`Notification`、`MessageDisplay`、`Elicitation`、`ElicitationResult`、`WorktreeCreate`、`WorktreeRemove`

**入力**（標準入力の JSON）：共通は `session_id`、`transcript_path`、`cwd`、`permission_mode`、`hook_event_name` など。子の中では `agent_id`、`agent_type` が付く。

| イベント | 固有の入力 | 止める・やり直させる方法 |
| --- | --- | --- |
| PreToolUse | `tool_name`、`tool_input` | `hookSpecificOutput.permissionDecision: "deny"`＋理由（Claude に届く）。または exit 2 |
| PostToolUse | 上に加えて `tool_response` | 実行済みなので取り消せない。`decision:"block"`＋`reason` か exit 2 で直させる |
| UserPromptSubmit | `prompt` | `decision:"block"` で発言を拒否。`additionalContext` で指示を追加（発言の書き換えは不可）。既定の制限時間30秒 |
| Stop | `stop_hook_active`、`last_assistant_message`、`background_tasks` | `decision:"block"`＋`reason`、exit 2、または `additionalContext` で続けさせる |
| SubagentStop | 上に加えて `agent_type`、`agent_transcript_path` | 同じ（子が続ける） |
| SessionStart | `source` | 止められない。`additionalContext` を足す |
| PreCompact | `trigger`、`custom_instructions` | exit 2 か `decision:"block"`。標準出力は要約への指示になる |

**終了コードの落とし穴**：止まるのは **exit 2** だけ。exit 1 は「失敗したが続行」。スクリプトのパス違いやクラッシュでも素通りする。PreToolUse などには `"onFailure": "block"`（2.1.295以降）を付ける。Stop と SubagentStop には効かない [1]。
**繰り返しの上限**：Stop フックが、ツール呼び出しを挟まず8回続けて止めると、上書きして終了する。`stop_hook_active` を見て抜ける [1][2]。
**プロンプト型**：`{"ok": false, "reason": "…"}` を返す。Stop では理由が Claude に戻る。PreToolUse では既定でターンが終わるので、直させるには `continueOnBlock: true`。既定のモデルは背景処理用のもの（`model` で指定できる）[1]。
**出力の上限**：`additionalContext` などは各10,000字。超えるとファイルに保存され、先頭2,000字の抜粋になる。注入する文は、命令調ではなく事実として書くことが推奨されている（命令調は、注入攻撃と扱われることがある）[1]。
**子にも効く**：設定ファイルのフックは、サブエージェントのツール呼び出しにも効く [1][8b]。

### 問い3：3つの実装

下のスクリプトは、作業フォルダでサンプル JSON を流して動作を確かめた（Python 3.13）。**実際の Claude Code セッションに組み込んだ動作は未確認。** 置き場所は `.claude/hooks/`、記録は `.harness/records/`、手順の成果物は `work/`（どれも提案の名前）。

**設定（`.claude/settings.json`）**。このリポジトリには、ルールを再注入する UserPromptSubmit フックがすでにあるので、残して足す。

```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Bash|mcp__.*__(merge_pull_request|push_files|create_or_update_file|enable_pr_auto_merge)",
        "hooks": [{ "type": "command", "command": "python3",
          "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/publish_gate.py"], "onFailure": "block" }] },
      { "matcher": "Write|Edit",
        "hooks": [{ "type": "command", "command": "python3",
          "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/phase_gate.py"], "onFailure": "block" }] }
    ],
    "SubagentStop": [
      { "matcher": "reviewer",
        "hooks": [{ "type": "command", "command": "python3",
          "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/record_review.py"] }] }
    ],
    "Stop": [
      { "hooks": [{ "type": "command", "command": "python3",
          "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/reply_length.py"] }] }
    ]
  },
  "permissions": { "deny": ["Edit(/.harness/**)"] }
}
```

**共通部品 `common.py`**

```python
import hashlib, json, sys

def read_input():
    return json.load(sys.stdin)

def digest(root, patterns=("docs/**/*.md", "docs/**/*.svg", "mkdocs.yml")):
    """検査の対象の内容から作る指紋。1文字でも変わると別の値になる。"""
    h = hashlib.sha256()
    files = sorted({p for pat in patterns for p in root.glob(pat) if p.is_file()})
    for p in files:
        h.update(str(p.relative_to(root)).encode() + b"\0" + p.read_bytes() + b"\0")
    return h.hexdigest()
```

このリポジトリは資料ごとのフォルダなので、`patterns` は `*/docs/**/*.md` などに変える。

**(a) 公開を止める `publish_gate.py`**

```python
import json, os, pathlib, re, sys
from common import read_input, digest

REQUIRED = ["checks", "review"]          # .harness/records/<名前>.json
PUBLISH = [
    r"\bgit\b[^;&|\n]*\bpush\b",
    r"\bgh\b[^;&|\n]*\bpr\s+merge\b",
    r"\bgh\s+api\b[^;&|\n]*pulls/[^\s/]+/merge\b",
    r"\bgh\s+api\b[^;&|\n]*/merges\b",
    r"\bcurl\b[^;&|\n]*api\.github\.com[^\s]*/(pulls/\d+/merge|merges)\b",
]
MCP_PUBLISH = r"^mcp__.*__(merge_pull_request|push_files|create_or_update_file|enable_pr_auto_merge)$"

def deny(reason):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
          "permissionDecision": "deny", "permissionDecisionReason": reason}}, ensure_ascii=False))
    sys.exit(0)

data = read_input()
name = data.get("tool_name", "")
cmd = data.get("tool_input", {}).get("command", "")
if not (re.match(MCP_PUBLISH, name) or any(re.search(p, cmd) for p in PUBLISH)):
    sys.exit(0)
root = pathlib.Path(os.environ["CLAUDE_PROJECT_DIR"])
now, bad = digest(root), []
for key in REQUIRED:
    try:
        rec = json.loads((root / ".harness/records" / f"{key}.json").read_text())
    except (OSError, ValueError):
        bad.append(f"{key}: 記録がない"); continue
    if rec.get("result") != "pass":
        bad.append(f"{key}: 不合格")
    elif rec.get("digest") != now:
        bad.append(f"{key}: 記録のあとで資料が変わった")
if bad:
    deny("公開を止めた。" + " / ".join(bad) + "。検査とレビューをやり直してから公開する。記録を手で書かない。")
```

`checks.json` は、検査をまとめて実行するスクリプト（例 `scripts/run_checks.py`）が最後に `{"result": …, "digest": digest(root)}` を書く。`review.json` は次のフックが書く。

**`record_review.py`（SubagentStop）**

```python
import json, os, pathlib, re, sys
from common import read_input, digest

data = read_input()
m = re.search(r"^VERDICT:\s*(pass|fail)\s*$", data.get("last_assistant_message", ""), re.M)
if not m:
    if not data.get("stop_hook_active"):
        print(json.dumps({"decision": "block",
              "reason": "最後の行に VERDICT: pass か VERDICT: fail を書く。"}, ensure_ascii=False))
    sys.exit(0)
root = pathlib.Path(os.environ["CLAUDE_PROJECT_DIR"])
d = root / ".harness/records"; d.mkdir(parents=True, exist_ok=True)
(d / "review.json").write_text(json.dumps({"result": m[1], "digest": digest(root),
                                           "agent_id": data.get("agent_id")}))
```

注意：auto モードの子は `SubagentHandback` ツールで報告することがあり、その場合 `last_assistant_message` は報告本文ではない。そのときは `SubagentHandback` に PreToolUse/PostToolUse を掛けて `tool_input.message` を読む [1]。

試作で確かめた結果：記録なし→拒否、`git -C . push`・`gh api …/merge`・MCP のマージ→拒否、記録が揃う→通過、その後に資料を1行足す→拒否。**`G=push; git $G origin main` は素通りした。** 公式も、Bash の文字列の規則は別の書き方を捕まえず、境界ではないと書いている [8]。

**確実な層（GitHub 側）**：このリポジトリは main への push で GitHub Pages に公開される。main を保護し、PR を必須にし、必須の status check で「検査の実行」と「記録の指紋の一致」を CI で確かめる [12]。（検証：[12] では、管理者は既定でこの制限を回避できる。管理者にも適用する設定が別に必要。）クラウドの GitHub プロキシは、どのブランチへの push も制限しないので、公式もブランチ保護を勧めている [9]。

**(b) 返信が3行を超えたら書き直させる `reply_length.py`**

```python
import json, sys, unicodedata
from common import read_input

MAX_LINES, MAX_WIDTH = 3, 240   # 全角=2、半角=1。1行に詰め込む抜け道をふさぐ

data = read_input()
if data.get("stop_hook_active"):
    sys.exit(0)
msg = (data.get("last_assistant_message") or "").strip()
lines = [l for l in msg.splitlines() if l.strip()]
width = sum(2 if unicodedata.east_asian_width(c) in "WFA" else 1 for c in msg)
if len(lines) > MAX_LINES or width > MAX_WIDTH:
    print(json.dumps({"decision": "block", "reason":
        f"最後の返信が長い（{len(lines)}行、幅{width}）。結論を先に、{MAX_LINES}行以内で書き直す。"
        "前の返信への言及、おわび、経緯は書かない。作業は追加しない。"}, ensure_ascii=False))
```

限界：
- 調べられるのは最後の返信だけ。ツール呼び出しの前に書いた文は対象外。
- 長い返信は画面に残り、短い版が後に続く。`MessageDisplay` は表示の差し替えだけで、transcript と Claude の見る内容は変わらない [1]。
- 「詳しく説明して」と頼まれた返信も止まる。UserPromptSubmit で `詳しく|一覧|説明して` を見つけたら印のファイルを置き、Stop で印があれば通す、などの例外が要る。
- 240という幅は根拠のない仮の値。実際の返信で調整する。

transcript を読む場合（非推奨）：`transcript_path` は JSONL で、`type == "assistant"` の行の `message.content` にある `text` を読む形になる。ただし公式は "The entry format is internal to Claude Code and changes between versions"（形式は内部のもので版ごとに変わる）と明記し [13]、書き込みの遅れで最後の発言がないこともある [1]。

悪い返信の例（5行。経緯が先で、結論が最後）：
> ご指摘ありがとうございます。まず図を確認しました。
> 次に、凡例の位置を調べました。
> その結果、重なりがあることがわかりました。
> 修正を行い、ビルドも確認しました。
> 以上により、問題は解消されたと考えられます。

良い返信の例（2行）：
> 3章の図の、凡例と矢印の重なりを直しました。
> ビルドは通っています。公開はまだです。

**(c) 成果物がないと次へ進めない `phase_gate.py`**

```python
import json, os, pathlib, sys
from common import read_input

RULES = [  # (書こうとするパスの先頭, 先に要るファイル, 説明)
    ("work/outline.md", ["work/brief.md"], "依頼の読み取り（読む人、目的、形式）"),
    ("docs/", ["work/brief.md", "work/outline.md", "work/outline.approved"], "承認した構成案"),
    ("work/release.md", ["work/reader-test.md"], "読者テストの結果"),
]
data = read_input()
root = pathlib.Path(os.environ["CLAUDE_PROJECT_DIR"]).resolve()
path = pathlib.Path(data.get("tool_input", {}).get("file_path", "")).resolve()
if not path.is_relative_to(root):
    sys.exit(0)
rel = path.relative_to(root).as_posix()
for prefix, needed, label in RULES:
    if rel.startswith(prefix):
        missing = [n for n in needed if not (root / n).is_file()
                   or (not n.endswith(".approved") and (root / n).stat().st_size < 200)]
        if missing:
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                "permissionDecision": "deny", "permissionDecisionReason":
                f"{rel} はまだ書けない。先に{label}を作る。足りないファイル: {', '.join(missing)}"}},
                ensure_ascii=False))
        break
```

限界：Bash のリダイレクトで書けば抜ける。「ファイルがある」は「中身が良い」を意味しない（空のファイルを作るだけで通る検査は、評価の研究でも問題にされている [21]）。`outline.approved` は利用者の承認を表すので、UserPromptSubmit フックが利用者の特定の発言を見て作る形にする。短い依頼1回で最後まで作らせたい場合は、承認を必須にせず、読者役のサブエージェントの判定に置き換える。`TaskCompleted` フックで、課題の完了を条件付きにする方法もある [1]。

### 問い4：クラウド（Claude Code on the web）[9][10]

| もの | クラウドで使えるか |
| --- | --- |
| リポジトリの CLAUDE.md、`.claude/rules/`、skills、agents | 使える（クローンされる） |
| リポジトリの settings.json のフック、deny・ask の規則 | **1リポジトリで開始し、追加していないセッションだけ** |
| 同 `allow` 規則 | 使えない（ワークスペースの信頼がない状態で始まる） |
| `~/.claude/` の設定、CLAUDE.md、skills、ユーザー設定のプラグイン | 使えない（claude.ai で有効にしたスキルは読み込まれる） |
| プロジェクトのクラウドスレッド | settings.json のフックと権限規則が適用されない |

- クラウドかどうかは `CLAUDE_CODE_REMOTE=true` で判定する。セットアップスクリプトは Claude の起動前（結果はキャッシュされ、約5分以内が条件）、SessionStart フックは起動のたび（再開を含む）。
- `gh` のうち GraphQL を使う `gh pr`、`gh issue` は拒否される。`gh api`（REST）を使う。**組み込みの GitHub ツール（MCP）は Bash を通らないので、門の matcher に含める。**
- **推測（未確認）**：プロジェクトのサブエージェントの frontmatter に書いたフックは、信頼の確認を承認したときだけ動く（`-p` は承認扱いにならない）[8b]。クラウドは信頼なしで始まるので、動かない可能性がある。門や記録のフックは settings.json に書く。
- 起動時に `/hooks` 相当の確認をし、フックが動く条件（単一リポジトリ）を満たさなければ、CI の層だけが残ると考えて設計する。

### 問い5：返信の形と守られやすさ [4][5][6]

- **output style**：システム側の指示として毎回送られる。組み込みの `Concise` は「結果を先に、前置き・経過の実況・締めのまとめを省く」。独自の形式は `.claude/output-styles/*.md`。コーディングの既定指示を残すには `keep-coding-instructions: true`。設定は `"outputStyle": "名前"`。公式は "It's an instruction Claude follows, so nothing enforces it."（指示にすぎず、強制はされない）と書いている [6]。サブエージェントには効かない。
- **CLAUDE.md**：システムプロンプトの後の利用者メッセージとして渡る。厳密な遵守の保証はない。200行未満が目安。検証できる具体性で書く。矛盾があると、どちらかが任意に選ばれる。`@` の取り込みは、読み込み量を減らさない [4]。
- 1ファイルが大きすぎる場合の警告は、200K の窓で40,000字から [4]。
- 強調（IMPORTANT、大文字）を足しても直らない。今のモデルは平易な一文に従い、強調を重ねると適用しすぎる。守られない行は、ファイルが長いか、フックに移すべき行 [5]。
- 対象が小さい型（例外なし＝フック、毎回の調子＝output style、事実と規約＝CLAUDE.md、特定作業の手順＝スキル）で分ける [6]。

指示の書き方の例：
- 悪い：「返信は簡潔にすること。冗長な表現は避けること。」
- 良い：「人への返信は3行以内で書く。1行目に、何をしたか、または答えを書く。」

## 3. ハーネスへの使い方

**置き場所の割り振り**

| 決まり | 置き場所 |
| --- | --- |
| 公開の条件、手順の順番、返信の行数 | settings.json のコマンド型フック |
| 記録ファイルの保護 | `permissions.deny` と CI での再計算 |
| 返信の調子 | output style（またはCLAUDE.md の2〜3行） |
| 作成の手順 | 短い SKILL.md（先頭に必須事項） |
| 調査、レビュー、読者テスト | 別々のサブエージェント（`context: fork` か agents） |

**スキルの構成案**
- `study-material`：利用者の短い依頼で起動する。本文は「順番、成果物のファイル名、各段の担当」だけ。文章の決まりは担当の指示文へ移す。
- `publish`：`disable-model-invocation: true` にして、利用者が `/publish` で起動する。または、フックの門があれば自動起動でもよい。
- 調査は fork か子で行い、本文の書き手には要約だけを渡す（調査の分類がそのまま章立てになる問題への対策案）。

**SKILL.md の先頭に置く文面案**
> この作業は次の順で進める。前の成果物がないと、次のファイルは書けない（フックが拒否する）。
> 1. `work/brief.md`：誰が読むか、読んで何ができるようになるか、形式、時間を書く。依頼から読み取れない項目は、推定と書く。
> 2. `work/outline.md`：章ごとに「読者の問い」と「答えの1文」を書く。
> 3. 本文。
> 4. `work/reader-test.md`：読者役に本文だけを渡した結果を書く。
> 5. `scripts/run_checks.py` と reviewer で記録を作る。記録ファイルは自分で書かない。

**reviewer（編集役）への指示文案**
> あなたは、この資料を初めて読む組み込み開発者である。書いた経緯や決まりは知らない。指摘は、引用した文、何がわからないか、直した文の3つを1組にする。次の場合は必ず不合格にする。(1) 誰が何をするのかわからない文がある。(2) 説明のない語がある。(3) 最初のページだけでは「これは何か、なぜ要るのか、どう始めるのか」に答えられない。問題を見つけた後で、軽いと考え直して合格にしない。最後の行に VERDICT: pass か VERDICT: fail を書く。

指摘の形の例：
- 元の文：「設定の反映確認の実施が必要」
- 直した文：「設定を変えたら、`/hooks` を開いて、フックが一覧に出ることを確かめます」

**評価の基準**：機械で判定できるもの（ビルド、リンク、記録の指紋、行数）だけを門にする。日本語の自然さは数値の合否にせず、reviewer の指摘と依頼者の直しの履歴で較正する（例を few-shot にする [14]）。「図1枚あたり約200字」のような比率は、門にも目標にもしない（現状分析2の失敗。公式も評価基準の言い回しが出力を引っ張ると報告 [14]）。

**ハーネス自体の評価**：過去の依頼を3〜5件固定し、ハーネスあり・なしで作らせ、比較する。固定の観点は、依頼者が指摘しそうな箇所の数。プラグイン化すれば `claude plugin eval`（正規表現、ツール呼び出し、ルーブリックの採点）で回せる [11]。モデルを替えたら、部品を1つずつ外して、まだ必要かを確かめる [14]。

**block の理由文**：Claude が次に何をすればよいかを書く。
- 悪い：「品質基準を満たしていません。」
- 良い：「公開を止めた。review の記録のあとで `docs/index.md` が変わった。reviewer をもう一度実行する。」

**図**：この調査のテーマ外。仕組みとしては、スキルから画像化スクリプトを実行し、画像を Read で開いて確かめる手順を置ける（公式の指針にも "Use visual analysis" がある [7]）。

## 4. 効かない、注意が要るという証拠

- **指示の量**：IFScale では、指示500個で最良のモデルでも約69%。先に書いた指示ほど守られ、密度が高いと「抜け落ち」が増える [15]。ただし課題は「キーワードを入れる」だけで、英語の報告書に限られる。2026年末の最新モデルは含まれない。
- **文脈ファイル**：AGENTS.md の研究（2026年2月、9月改訂）では、文脈ファイルは一般に成功率を上げず、推論の費用は平均20%超増えた。指示自体はよく守られ、リポジトリの概要の記述は役に立たなかった [16]。コーディング課題の結果で、文書作成への当てはまりは未確認。
- **スキルの不起動**：Vercel では、既定で53%（文書なしと同じ）、明示の指示ありで79%、AGENTS.md の索引で100%。指示の言い回しで結果が変わった。自社の Next.js の評価で、件数とばらつきは非公開 [17]。
- **HumanLayer**（2025年11月）：モデルが安定して守れる指示は約150〜200個という研究を引き、CLAUDE.md を短くするよう勧める（根拠は二次引用）[18]。
- **Stop フックの不具合報告**：システムの通知が挟まると `stop_hook_active` が false のまま何度も発火する、という報告（2.1.121、2026年4月）。修正の回答がないまま、自動処理で閉じられた [19]。現行版で直ったかは未確認。回数の記録か時間の間隔でも抜けられるようにする。
- **評価者の甘さ**：分離した評価者も LLM の出力に甘い。深い所の不具合を見落とす。費用は、単独20分・9ドルに対して、全部入りのハーネスが6時間・200ドルという例 [14]。
- **フックの限界**：文字列の照合は抜けられる。フックの失敗は既定で素通り。フックは増やしすぎない（公式も "keep the enforced set small" と書く。40個もあれば大半は好みの話）[5]。
- **門の副作用**：合格条件を書き手が満たそうとする。記録を自分で作る、検査の対象を狭める、などの抜け道がありうる。テストを書き換えて通す行動は、Claude Code を含む評価で観察されている [20]（検索の抜粋のみ）。記録は CI で作り直せる形にする。
- **長さの指定**：長さの指示への追従を測った研究 LIFEBench がある（短い目標はおおむね守れる、と抜粋にある。本文は未読）[22]。

## 5. 出典の一覧

| 番号 | 題名／発行元 | URL | 日付 | 開いたか | 信頼度 |
| --- | --- | --- | --- | --- | --- |
| 1 | Hooks reference／Anthropic | https://code.claude.com/docs/en/hooks.md | 取得2026-12-31 | 主要な節 | 高 |
| 2 | Automate actions with hooks／Anthropic | https://code.claude.com/docs/en/hooks-guide.md | 同 | 一部の節 | 高 |
| 3 | Extend Claude with skills／Anthropic | https://code.claude.com/docs/en/skills.md | 同 | 主要な節 | 高 |
| 4 | How Claude remembers your project／Anthropic | https://code.claude.com/docs/en/memory.md | 同 | 該当の節 | 高 |
| 5 | Best practices for Claude Code／Anthropic | https://code.claude.com/docs/en/best-practices.md | 同 | 該当の行 | 高 |
| 6 | Output styles／Anthropic | https://code.claude.com/docs/en/output-styles.md | 同 | 全体 | 高 |
| 7 | Skill authoring best practices／Anthropic | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | 同 | 全体 | 高 |
| 8 | Configure permissions／Anthropic | https://code.claude.com/docs/en/permissions.md | 同 | 該当の行 | 高 |
| 8b | Create custom subagents／Anthropic | https://code.claude.com/docs/en/sub-agents.md | 同 | 該当の節 | 高 |
| 9 | Configure cloud environments、Use Claude Code in the cloud／Anthropic | https://code.claude.com/docs/en/cloud-environments.md 、 https://code.claude.com/docs/en/claude-code-on-the-web.md | 同 | 該当の節 | 高 |
| 10 | Settings files and precedence／Anthropic | https://code.claude.com/docs/en/settings.md | 同 | 該当の節 | 高 |
| 11 | Test plugins with evals、Plugins overview／Anthropic | https://code.claude.com/docs/en/plugin-evals.md 、 https://code.claude.com/docs/en/plugins/overview.md | 同 | 冒頭のみ | 高 |
| 12 | About protected branches／GitHub | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches | 同 | 該当の節 | 高 |
| 13 | Manage sessions／Anthropic | https://code.claude.com/docs/en/sessions.md | 同 | 該当の節 | 高 |
| 14 | Harness design for long-running apps／Anthropic（P. Rajasekaran） | https://www.anthropic.com/engineering/harness-design-long-running-apps | 2026-03-24 | 開いた（要約取得） | 高（1事例） |
| 15 | How Many Instructions Can LLMs Follow at Once?／Jaroslawicz ほか | https://arxiv.org/html/2507.11538v1 | 2025-07 | 開いた（要約取得） | 中〜高 |
| 16 | Evaluating AGENTS.md／Gloaguen ほか | https://arxiv.org/abs/2602.11988 | 2026-02-12、改訂09-29 | 要旨のみ | 中〜高 |
| 17 | AGENTS.md outperforms skills in our agent evals／Vercel | https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals | 2026-01-27 | 開いた | 中 |
| 18 | Writing a good CLAUDE.md／HumanLayer | https://www.humanlayer.dev/blog/writing-a-good-claude-md | 2025-11-25 | 開いた | 中 |
| 19 | Stop hook fires repeatedly…（#54360）／利用者の報告 | https://github.com/anthropics/claude-code/issues/54360 | 2026-04-28 | 開いた | 中（1件の報告） |
| 20 | EvilGenie: A Reward Hacking Benchmark | https://arxiv.org/html/2511.21654v1 | 2025-11 | 検索の抜粋のみ | 低〜中 |
| 21 | CUA-Gym | https://arxiv.org/pdf/2605.25624 | 2026-05 | 検索の抜粋のみ | 低 |
| 22 | LIFEBench | https://arxiv.org/abs/2505.16234 | 2025-05 | 検索の抜粋のみ | 低〜中 |

## 6. 調べきれなかったこと

- フックを実際のセッション（特にこのクラウド環境）に組み込んだ動作確認。試したのはスクリプト単体だけ。
- クラウドで、サブエージェントやスキルの frontmatter のフックが動くかどうか。
- 組み込みの GitHub ツールの正確なツール名の一覧。matcher は実際の名前に合わせて確認が必要。
- 日本語の文章の品質を、プロンプト型・エージェント型フックで判定できるかの実測。根拠になる研究は探していない。
- 返信の行数を Stop フックで直させた場合の、効果や副作用の報告。見つからなかった（検索は日本語・英語で各1〜2回）。
- hooks の全文（約30万字）のうち、HTTP・MCP 型、非同期フック、worktree などは読んでいない。
- [15][16] を、2026年後半の最上位モデルで追試した結果。

## 検証

検証日：2026-12-31。要点と「ハーネスへの使い方」の根拠から10件を選び、出典を開き直した。ほかの主張、スクリプトの動作、このリポジトリに関する記述は確かめていない。

| 主張 | 出典 | 判定 | 補足 |
| --- | --- | --- | --- |
| 例外のない決まりはコマンド型フックへ。CLAUDE.md・スキル・output style は強制ではなく、prompt・agent 型フックも決定的でない（要点1） | [4][5][6] | 確認できた | best-practices、memory、output-styles に明記。 |
| PreToolUse と書き込み禁止は抜けられる。確実に止めるのはブランチ保護と必須チェック（要点2） | [8][9][12] | 一部だけ確認できた | 抜けられる点と、プロキシが push 先を制限しない点は明記あり。ブランチ保護は既定で管理者に適用されないため、「確実」には条件が要る。試作で抜けた結果は再現していない。 |
| クラウドではユーザー側の設定は読まれず、リポジトリのフックは単一リポジトリで追加のないセッションだけで動く。プロジェクトのスレッドでは動かない（要点3） | [9][10] | 確認できた | Claude Tag のセッションも例外。組織のサーバー管理設定はクラウドにも届く。 |
| 返信は Stop の last_assistant_message で調べる。transcript は形式が内部仕様で、書き込みが遅れる（要点5） | [1][13] | 確認できた | 引用文も一致。 |
| 圧縮後に残るスキルは各5,000トークン、合計25,000トークンまで（要点6） | [3] | 確認できた | 対象は圧縮後の再添付。このリポジトリの SKILL.md の字数は確認の対象外。 |
| CLAUDE.md は200行未満が目安。指示が増えると守る率が下がる（要点7） | [4][15] | 確認できた | 500指示で最良68%（付表の個別値は68.9%）。課題はキーワードを含む業務報告書。 |
| 分離した評価役も甘く、自分を説得して合格にする。人の判断と比べて指示を直した（要点8、reviewer 指示の根拠） | [14] | 確認できた | 深い階層の不具合の見落とし、few-shot による較正、部品を1つずつ外す手順、費用の数字も一致。 |
| Vercel の評価で56%の事例はスキルが呼ばれなかった（要点9） | [17] | 確認できた | 53%、53%、79%、100%も一致。 |
| claude plugin eval と skill-creator であり・なしの比較ができる（要点10） | [3][11] | 確認できた | [3] のページで確認。[11] は開き直していない。 |
| 止まるのは exit 2。onFailure は2.1.295以降で Stop には効かない。Stop の連続ブロックは8回が上限（要点1・3章の前提） | [1][2] | 確認できた | 上限はツール呼び出しで数え直され、環境変数で変更できる。 |
