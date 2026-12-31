# W13 Claude Codeで本人の確認と決まった手順を確実にする仕組み

調査日：2026-12-31。公式ドキュメントは同日に取得した版（ページに更新日の表示はない）。実験はこのクラウドのVM（`CLAUDE_CODE_REMOTE=true`、Claude Code 2.1.358）で行った。[n] は末尾の出典番号。S02、S03、S12で扱った内容（frontmatterの一覧、フックの全イベント、役の分け方など）は繰り返さない。

WebSearchは共有の回数上限のため、ほとんど実行できず、成功は1回だけ（12回以上という指定は満たせていない）。代わりの検索手段は使わず、公式ドキュメント、変更履歴、GitHubの個別ページを直接開いた。

## 1. 要点（ハーネスの設計に使える順）

1. **公開の確認を `ask` だけに頼らない。** 公式の仕様では `ask` は確認画面になる [1][2]。しかし、auto、bypass、VS Codeで確認なしに実行されたという不具合報告が2026年に複数あり、多くは無回答のまま自動で閉じられた [12][13][14][15][16]。修正された例もある [17]。提案：「承認の記録がなければ `deny`」を主にし、GitHub側の制限を重ねる。
2. **スマートフォンからの承認は、利用者が「公開OK」と返信し、UserPromptSubmitフックがそのコミットを記録する形が作りやすい**（提案）。スクリプトは単体で試した。実際のクラウドの画面では未確認。
3. **`claude -p` では `ask` は実行されずに拒否される。** 今回の実験で、default、acceptEdits、auto、dontAskの4つとも拒否だった。defaultとautoでは `--allowedTools "Bash"` を付けても拒否だった [E]。AskUserQuestionは道具の一覧になかった [E][3]。
4. **クラウドで選べるモードは Accept edits、Plan、Auto の3つ** [2]。リポジトリのフックと `ask`・`deny` 規則が効くのは、1つのリポジトリで始めて追加していないセッションだけ。`allow` 規則は効かない [6]。
5. **`Bash(git push *)` の規則は言い換えで抜ける。** 公式が `git -C . push` を例に挙げる [4]。フックで語を解析しても、変数、base64、別のスクリプト経由は抜けた [E]。確実な層はGitHub側に置く。
6. **利用者に質問できるのはメインの会話だけ。** サブエージェント（`context: fork` を含む）ではAskUserQuestionが外され、ワークフローは実行中に入力を受けない [7][8][9]。承認は段の区切りに置く。（検証：会話を引き継ぐfork（`/subtask` などで作るサブエージェント）は例外で、道具の除外を受けず、親と同じ道具一覧を持つ [7]。fork内の質問が利用者に届くかは出典に記載がない。`context: fork` のスキルはこの例外に当たらない [9]。）
7. **設定とフックの変更は、実行中のセッションにもすぐ反映される** [10]。裏返すと、Claude自身が門を書き換えられれば門は外れる。
8. **クラウドの初期化は、SessionStartフックに「クラウドのときだけ、無ければ入れる」を書く** [6]。このVMには mkdocs-material 9.8.3 とChromeが入っていた [E]。
9. **スマートフォン幅の画像は、`google-chrome --window-size=390` では撮れない。** 実測の表示幅は500になった。Playwrightのviewport指定なら390になった [E]。

## 2. わかったこと

### 問い1：PreToolUseの `ask` で確認画面が出る条件

原文は "`"ask"` prompts the user to confirm."（`ask` は利用者に確認を求める）[1]。`deny` と `ask` の規則は、フックの返り値に関係なく評価される。フックが `allow` を返しても、`ask` 規則に一致すれば確認が出る [1][4]。

| 状況 | 公式の仕様 | 反対の報告・実験 |
| --- | --- | --- |
| default（画面の表示名はManual） | 確認が出る [1] | 2.1.215で出なかった報告 [13] |
| acceptEdits | `ask` 規則はどのモードでも自動承認しない [2]。フックの `ask` も確認へ回る [1] | 同上 [13] |
| auto | フックの `ask` は通常、確認画面へ行き、分類器は決めない。保護されたパスへの書き込みなどは、分類器が先に拒否することがある [1] | 確認なしに実行された報告 [12][13][15]。`ask` 規則が効かなくなった報告 [16] |
| bypassPermissions | `ask` 規則は確認が出る [2] | フックの `ask` が素通りした報告。開発者は2.1.233のLinux CLIで確認画面を再現し、修正済みとして閉じた [17] |
| dontAsk | 確認の代わりに拒否する [2] | 実験でもフックの `ask` は拒否 [E] |
| `claude -p` | 答える相手がいなければ拒否し、理由はClaudeに渡る [1] | 4モードで拒否を確認 [E]。VS Codeの非対話では素通りした報告 [14] |
| クラウド（Web、スマートフォン） | フックは動く [1]。モードは Accept edits、Plan、Auto。bypassはなく、設定ファイルの dontAsk は無視される [2] | **フックの `ask` で実際に確認画面が出るかは未確認** |

クラウドで許可の確認画面そのものが使われることは、変更履歴からわかる。クラウドのモードは、画面の選択欄で作成時にも実行中にも選ぶ [5]。claude.aiとモバイルで2つ目の確認にコマンドが表示されない不具合、確認への回答が失われる不具合などが直されている [11]。回答まわりの不具合があったので、「確認画面を出せば必ず止まる」とは考えないほうがよい（提案）。

補足：autoモードは、コネクタの道具を「Needs approval」にしていても確認せずに使う。クラウドで先に聞かせるには、コネクタの設定を「Always ask」にする [2]。

### 問い2：`ask`・`deny` の規則、限界、MCP

そのまま使える例（`.claude/settings.json`）。

```json
{
  "permissions": {
    "ask": [
      "Bash(gh pr merge *)",
      "Bash(gh api *merge*)",
      "Bash(git push * main)",
      "Bash(git push *:main)",
      "mcp__github__merge_pull_request",
      "mcp__github__enable_pr_auto_merge"
    ],
    "deny": [
      "Bash(git push --force *)",
      "Edit(/.git/publish-approved)"
    ]
  }
}
```

- `*` は空白を含む任意の文字に当たる。末尾の ` *` は、`*` が1つだけなら引数なしの形にも当たる（`Bash(git push *)` は `git push` にも当たる）[4]。`git push` すべてに確認を出すと、作業ブランチへのpushでも毎回止まる。
- `deny` と `ask` は、`&&` でつないだコマンドの一部にも当たる。`timeout` や `nohup` などの前置きと、先頭の環境変数の代入は、外してから照合する [4]。
- 抜ける例（公式の表）[4]：

| 規則 | 止まる | 止まらない |
| --- | --- | --- |
| `Bash(git push *)` | `git push origin main` | `git -C . push origin main`、`git -c push.default=current push origin main` |
| `Bash(rm *)` | `rm -rf build/` | `/bin/rm -rf build/`、`bash -c 'rm -rf build/'` |

公式は、こうした規則は "isn't a security boundary"（安全の境界ではない）と書く [4]。
- MCPは、道具の全名 `mcp__<server>__<tool>`、またはサーバー全体の `mcp__<server>__*` で書く [4]。引数で絞る `mcp__github__create_pull_request(repo:acme*)` は `deny`・`ask` で使える（2.1.352以降、公式の例は `deny`）[4][11]。`server` 名はセッションで違うので、`/permissions` やフックの入力の `tool_name` で確かめる。上の `github` は仮の名前。

### 問い3：AskUserQuestion などの選択肢で聞く道具

- 1回に1〜4問、各2〜4択。`header` は12字まで。複数選択と自由記述（Other）ができる [18][3]。選択肢の見本（preview）はSDKの設定で有効にする [18]。
- 既定では、答えるまで待つ。利用者の設定 `askUserQuestionTimeout`（60s、5m、10m）を入れると、無回答で先に進む [3]。承認に使うなら設定しない。
- autoモードは質問を減らす方向に働くが、依頼文かスキルが明示的に求めれば聞く [2]。スキルには「公開の前に、AskUserQuestionで必ず聞く」と書く（提案）。
- サブエージェントでは使えない [7]。`claude -p` では、答えを受ける仕組み（`--permission-prompt-tool` など）がなければ出ない [1]。今回の実験でも一覧になかった [E]。
- フックからは答えを代わりに入れられる（`permissionDecision: "allow"` と `updatedInput` の `answers`）[1]。非対話では `"defer"` でターンを止め、あとで再開できる [1]。
- 過去には、スキルの `allowed-tools` にAskUserQuestionを書くと、空の回答で自動実行される不具合があった（修正済み）[11]。

### 問い4：決まった順に実行させる方法

| 方法 | 順序の保証 | クラウド | 利用者の許可 | 途中の質問 |
| --- | --- | --- | --- | --- |
| メインのスキル＋フックの門 | 門の条件だけ保証 | 使える（フックは1リポジトリ時）[6] | スキル起動は通常不要 | できる |
| 保存したワークフロー `.claude/workflows/` | 強い（コード）[8] | 使える。結果は会話の履歴にも保存される [8] | Autoは初回だけ。Manual・acceptEditsは毎回（省略を選べる）。`-p` は画面なしで権限評価あり [8] | できない。段ごとに分ける [8] |
| `context: fork` のスキル | 1つの子に手順を渡すだけ。子の中の順序は指示次第 | 使える [6] | 不要（子の道具は通常の権限） | できない（AskUserQuestionなし）[7][9] |
| `.claude/agents/` の役 | 呼ぶ順はメインの判断 | 使える [6] | 不要 | できない [7] |
| `claude -p` を呼ぶスクリプト | 強い（シェル） | VM内で実行できた [E] | 確認が要る操作は拒否。`--allowedTools` で許可 [E][19] | できない |

`claude -p` は、信頼していないフォルダでもそのリポジトリのフックを実行する [19]。`--bare` はフックやCLAUDE.mdを読まないが、APIキーが要る [19]。

### 問い5：サブエージェントの定義の全項目 [7]

`name`、`description`（この2つが必須）、`tools`、`disallowedTools`、`model`、`permissionMode`、`maxTurns`、`autoCompactWindow`、`skills`、`mcpServers`、`hooks`、`memory`、`background`、`omitClaudeMd`、`effort`、`isolation`、`color`、`initialPrompt`、`experimental.cacheTtl`。

- CLAUDE.mdを読ませない設定はある。`omitClaudeMd: true`（2.1.271以降）。利用者・プロジェクト・ローカルのCLAUDE.mdを外す。管理者配布の分は残る。子がサブフォルダのファイルを扱うと、そのフォルダのCLAUDE.mdは読み込まれる [7]。
- `disallowedTools` に `Bash(git push *)` のように書くと、Bash全体が外れる [7]。
- autoモードでは、定義の `permissionMode` は無視される [2]。
- 画像：Readは PNG、JPEG、GIF、WebPを画像として返し、大きい画像は縮小されることがある [3]。子も `tools` に `Read` があれば読める（S03で1回実地確認）。

### 問い6：SessionStartでクラウドに道具を入れる

- 使い分け [6]：セットアップスクリプトは環境の設定画面に置き、Claudeの起動前に動く。約5分以内なら結果がキャッシュされる（約2日で作り直し）。SessionStartフックはリポジトリに置き、起動と再開のたびに動き、クラウドと手元の両方で動く。
- クラウドだけにするには `CLAUDE_CODE_REMOTE` が `true` かを見る [6]。
- 注意 [1][6]：複数リポジトリのセッションとプロジェクトのスレッドでは動かない。ネットワークが「None」だと失敗する。起動が遅くなる。コマンドフックは既定600秒で打ち切り。SessionStartはセッションを止められない。
- クラウドの標準の道具に、Python、Node、Chrome（`/usr/bin/google-chrome`）は含まれる。mkdocsは表にない [6]。このVMに入っていた理由（セットアップスクリプトか）は未確認。

### 問い7：変更はいつから効くか

| 変えたもの | 効く時点 |
| --- | --- |
| settings.jsonの `permissions`、`hooks` | 実行中のセッションにも反映（ファイル監視）[10]。反映されないときは再起動 [20] |
| 起動時に1回だけ読むキー | 次のセッション [10] |
| `.claude/skills/` の SKILL.md | 同じセッションで反映 [9] |
| `.claude/agents/` の定義 | 数秒で反映し、次の委任から使う（`--add-dir` 先は再起動）[7] |
| 呼び出し済みのスキル本文 | 会話に残り、読み直さない（S02） |
| セットアップスクリプト | 次にコンテナを作り直すとき。再開では動かない [6] |

`ConfigChange` フックは、設定の再読み込みを `block` で止められる [1]。実行中のセッションでの反映は、今回は実験していない。

## 3. ハーネスへの使い方（提案）

### 3.1 公開の門（3層）

1. **フック（主）**：承認の記録がないマージと main への push を `deny` する。`ask` の不具合を報告した人は、同じ環境で `deny` は効いたと書き、回避策にも使っている [12][13][14]。
2. **`ask` 規則（補助）**：問い2の例。出れば二重の確認になる。
3. **GitHub側**：このリポジトリは main へのpushでGitHub Pagesに公開され、deployジョブは環境 `github-pages` を使う（`.github/workflows/deploy-pages.yml` を読んで確認）。この環境に「Required reviewers」を付けると、承認するまでデプロイが待つ [21]。Free、Pro、Teamでは公開リポジトリだけで使える。管理者は既定で飛ばせるので、その設定を切る [21]。Claudeが使う認証で承認できないことも確かめる（未確認）。main のブランチ保護はS02を参照。

`.claude/settings.json`（既存のUserPromptSubmitフックは残して足す）。

```json
{
  "hooks": {
    "UserPromptSubmit": [
      { "hooks": [ { "type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/record_ok.py\"" } ] }
    ],
    "PreToolUse": [
      { "matcher": "Bash|mcp__.*",
        "hooks": [ { "type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/publish_gate.py\"", "onFailure": "block" } ] }
    ],
    "SessionStart": [
      { "matcher": "startup|resume",
        "hooks": [ { "type": "command", "command": "bash \"$CLAUDE_PROJECT_DIR/.claude/hooks/session_start.sh\"" } ] }
    ]
  }
}
```

`onFailure: "block"` がないと、スクリプトの失敗や時間切れでは素通りする [1]。

`record_ok.py`

```python
#!/usr/bin/env python3
"""UserPromptSubmit: 利用者が「公開OK」とだけ送ったら、今のコミットを承認済みにする。"""
import json, os, pathlib, subprocess, sys

d = json.load(sys.stdin)
if d.get("prompt", "").strip() in ("公開OK", "公開ok", "公開ＯＫ"):
    root = pathlib.Path(os.environ["CLAUDE_PROJECT_DIR"])
    head = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
    f = root / ".git" / "publish-approved"
    f.write_text(head)
    print("利用者がコミット %s の公開を承認した。" % head[:8])
```

`publish_gate.py`（作業フォルダで単体の入力を与えて確認。実際のセッションには組み込んでいない）

```python
#!/usr/bin/env python3
"""PreToolUse: マージと main への push に利用者の承認を必須にする。判定に迷う場合も確認する。"""
import json, os, pathlib, re, subprocess, sys

PROTECTED = "main"
MCP = re.compile(r"^mcp__.+__(merge_pull_request|enable_pr_auto_merge|push_files|create_or_update_file|delete_file)$")

def approved():
    root = pathlib.Path(os.environ["CLAUDE_PROJECT_DIR"])
    try:
        ok = (root / ".git" / "publish-approved").read_text().strip()
    except OSError:
        return False
    head = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
    return ok == head

def ask(why):
    if approved():
        sys.exit(0)
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": "利用者の承認がありません（%s）。変更点を3行で報告し、「公開OK」と返信してもらうまで待ってください。" % why}}, ensure_ascii=False))
    sys.exit(0)

def branch(cwd):
    r = subprocess.run(["git", "-C", cwd, "branch", "--show-current"], capture_output=True, text=True)
    return r.stdout.strip()

def main():
    d = json.load(sys.stdin)
    name, inp = d.get("tool_name", ""), d.get("tool_input", {})
    if MCP.match(name):
        if name.endswith(("merge_pull_request", "enable_pr_auto_merge")):
            ask("プルリクエストのマージ")
        if inp.get("branch", PROTECTED) == PROTECTED:
            ask("main への直接の書き込み")
        return
    cmd = inp.get("command", "").replace("\\\n", " ")
    cmd = re.sub(r"[\"']", "", cmd)
    if "publish-approved" in cmd:
        print("承認の記録はコマンドで触れない。", file=sys.stderr)
        sys.exit(2)
    for part in re.split(r"[;&|\n()`]+", cmd):
        w = part.split()
        if re.search(r"\bgh\b.*\bpr\s+merge\b", part) or re.search(r"/pulls/[^/\s]+/merge\b|/merges\b|mergePullRequest", part):
            ask("マージ")
        if "git" in (x.rsplit("/", 1)[-1] for x in w) and "push" in w:
            args = [x for x in w[w.index("push") + 1:] if not x.startswith("-")]
            refs = args[1:]
            if any(f in w for f in ("--all", "--mirror")):
                ask("全ブランチの push")
            if not refs:
                if branch(d.get("cwd", ".")) in (PROTECTED, ""):
                    ask("main への push")
                continue
            for r in refs:
                dst = r.lstrip("+").split(":")[-1].replace("refs/heads/", "")
                if dst == "HEAD":
                    dst = branch(d.get("cwd", "."))
                if dst == PROTECTED or "$" in dst or "*" in dst or not dst:
                    ask("main への push")

main()
```

`session_start.sh`（このVMで終了コード0を確認。インストールの分岐は通っていない）

```bash
#!/bin/bash
# クラウドのセッションだけで動く。失敗してもセッションは止めず、事実を Claude に伝える。
[ "$CLAUDE_CODE_REMOTE" = "true" ] || exit 0
if ! python3 -c 'import material' 2>/dev/null; then
  pip install -q 'mkdocs-material==9.8.3' >&2 || echo "mkdocs-material のインストールに失敗した。ビルドは確認できない。"
fi
[ -x "${CHROME_PATH:-/usr/bin/google-chrome}" ] || echo "Chrome がない。図と画面は確認できない。"
NODE_PATH="$(npm root -g)" node -e 'require("playwright")' 2>/dev/null || echo "playwright がない。スマートフォン幅の撮影はできない。"
exit 0
```

このゲートの穴と対策（すべて提案）：

- Claudeがスクリプトを書いて実行する、変数で言い換える、などで抜けられる。だからGitHub側の層を外さない。
- 承認は手元のHEADに結び付く。MCPのマージはPRの先端をマージするので、PRの先端とHEADが違うと、承認していない内容が入る。PRの先端のSHAをCIかフックで照合する改良が要る。
- **利用者の発言に見える経路がある。** このクラウドのセッションには、自分へ後でメッセージを送る道具（`send_later` など）があった [E]。それがUserPromptSubmitをどんな形で通るかは未確認。`permissions.deny` でそれらを止めるか、実地で確かめる。
- 門のファイルと設定は、Claudeが編集できる。`Edit(/.claude/hooks/**)` を `deny` にするとハーネスの改良も止まるので、CODEOWNERSやCIで差分を見るほうがよい。

### 3.2 スキルに書く手順の文面案

```text
## 公開の前
1. ビルドと検査を実行し、変更をコミットする。
2. 利用者に次の3行を送り、ここでターンを終える。
   変えた点：（1行）
   確認する場所：（URLかファイル）
   よければ「公開OK」と返信してください。
3. 「公開OK」が届いたら公開する。それ以外の返信は修正の依頼として扱う。
門に拒否されたら、言い換えたコマンドや別の道具を試さず、2に戻る。
```

悪い返信の例：「問題なければマージしますので、ご確認のほどよろしくお願いいたします。」（何を確認するか、どう返事するかがない）
良い返信の例：「3章の図を差し替えました。`docs/chapter3.md` を見てください。よければ「公開OK」と返信してください。」

依頼1回で公開まで進めたい場合でも、この1回の返信は残す。現状分析8（依頼者が読むのは公開の後）への対策になる。

### 3.3 工程の固定

- 通常の作成は、メインのスキルで進め、承認はメインが聞く。順序を守らせたい段だけ、S02の「成果物がないと次を書けないフック」を使う。
- 章ごとの一斉検査など、質問が要らない段は保存したワークフローにする。承認を挟むなら、ワークフローを2本に分ける [8]。
- 読者役と図の検査役には `tools: Read` と `omitClaudeMd: true` を付ける [7]（定義の文面はS03の3.2）。

### 3.4 図の確認

`google-chrome --window-size` ではなく、Playwrightで幅390の画面を作って撮る。このVMで確かめた形（`NODE_PATH="$(npm root -g)" node shot.js`）。

```js
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome' });
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  await p.goto(process.argv[2]);
  await p.screenshot({ path: 'phone.png', fullPage: true });
  await b.close();
})();
```

撮った画像は、長いと縮小されて字が読めなくなるので、図ごとに切り出して読ませる [3]。

### 3.5 ハーネスの受け入れ試験（導入時に1回）

クラウドの実際のセッションをスマートフォンから開き、次を確かめる。(1) `ask` 規則とフックの `ask` で確認画面が出るか（Accept editsとAutoの両方）。(2) 「公開OK」がフックに届くか。(3) 承認前のマージがBashとMCPの両方で拒否されるか。試験のコマンドは、実行されても害のないもの（`touch` など）にする。

## 4. 効かない、注意が要るという証拠

- **`ask` の不具合報告** [12]〜[16]。[12]は2026-08-25に開かれ、2.1.312（10月）でも再現の追記があり、12-09に無回答で自動終了。[13]は `ask` 規則も出なかった報告。これらは個々の利用者の報告で、開発者が原因を確認していない。環境はWindows、VS Code、macOSが中心で、クラウドの報告は見つけていない（検索がほぼできなかったので、無いとは言えない）。
- 反対に、直された例もある。autoがフックの `ask` を上書きする不具合、`deny` より `ask` が優先される不具合、複合コマンドで `ask` 規則が抜ける不具合は、変更履歴で修正されている [11]。[17]も修正済み。版を上げるたびに3.5の試験をやり直す（提案）。
- autoモードは、会話で言った「pushしないで」も止める材料にするが、規則として保存されず、圧縮で失われることがある [2]。指示文は門の代わりにならない。
- 公式は、インストールしたmodが、管理設定のない環境ではフックの拒否を覆せる場合があると書く [4]。
- `deny` の副作用：利用者はその場で「はい」と押せず、返信の往復が1回増える。承認のあとにコミットが1つ増えると、承認し直しになる。

## 5. 出典の一覧

| 番号 | 題名（発行元） | URL | 日付 | 開いたか | 信頼度 |
| --- | --- | --- | --- | --- | --- |
| 1 | Hooks reference（Anthropic） | https://code.claude.com/docs/en/hooks.md | 取得日版 | 該当の節 | 高 |
| 2 | Permission modes（同） | https://code.claude.com/docs/en/permission-modes.md | 同 | 該当の節 | 高 |
| 3 | Tools reference（同） | https://code.claude.com/docs/en/tools-reference.md | 同 | 該当の節 | 高 |
| 4 | Permissions（同） | https://code.claude.com/docs/en/permissions.md | 同 | 該当の節 | 高 |
| 5 | Claude Code on the web（同） | https://code.claude.com/docs/en/claude-code-on-the-web.md | 同 | 該当の節 | 高 |
| 6 | Cloud environments（同） | https://code.claude.com/docs/en/cloud-environments.md | 同 | 該当の節 | 高 |
| 7 | Subagents（同） | https://code.claude.com/docs/en/sub-agents.md | 同 | 該当の節 | 高 |
| 8 | Workflows（同） | https://code.claude.com/docs/en/workflows.md | 同 | 該当の節 | 高 |
| 9 | Skills（同） | https://code.claude.com/docs/en/skills.md | 同 | 該当の節 | 高 |
| 10 | Settings（同） | https://code.claude.com/docs/en/settings.md | 同 | 該当の節 | 高 |
| 11 | Changelog（同） | https://code.claude.com/docs/en/changelog.md | 最新 2.1.358（2026-12-24） | 該当の行を語で抽出 | 高 |
| 12 | issue #89561 | https://github.com/anthropics/claude-code/issues/89561 | 2026-08-25〜12-09 | 開いた（取得ツールの要約） | 中 |
| 13 | issue #79356 | https://github.com/anthropics/claude-code/issues/79356 | 2026-07-20〜11-21 | 同 | 中 |
| 14 | issue #86754 | https://github.com/anthropics/claude-code/issues/86754 | 2026-08-14〜11-28 | 同 | 中〜低 |
| 15 | issue #51255 | https://github.com/anthropics/claude-code/issues/51255 | 2026-04-20〜08-11 | 同 | 中〜低（古い版） |
| 16 | issue #88604 | https://github.com/anthropics/claude-code/issues/88604 | 2026-08-21〜12-05 | 同 | 中〜低 |
| 17 | issue #77212 | https://github.com/anthropics/claude-code/issues/77212 | 2026-07-13〜08-17 | 同 | 中（開発者の回答あり） |
| 18 | Handle approvals and user input（Anthropic） | https://code.claude.com/docs/en/agent-sdk/user-input.md | 取得日版 | 該当の節 | 高 |
| 19 | Run Claude Code programmatically（同） | https://code.claude.com/docs/en/headless.md | 同 | 該当の節 | 高 |
| 20 | Hooks guide（同） | https://code.claude.com/docs/en/hooks-guide.md | 同 | 該当の行 | 高 |
| 21 | Deployments and environments（GitHub） | https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments | 日付の表示なし | 開いた（取得ツールの要約） | 高 |
| E | 今回の実験（このクラウドVM） | 作業フォルダ `/tmp/claude-0/s/479490131189/scratchpad/work/W13/`（`exp/`、`gate/`） | 2026-12-31 | 実行した | 中（各条件1回、haiku） |

## 6. 調べきれなかったこと

- 対話のクラウドセッション（Web、スマートフォン）で、フックの `ask` と `ask` 規則が確認画面を出すか。承認の結果を人が押して確かめる実験はできない。
- bypassPermissionsでの実験（rootでは使えず、制限を外す実行はしなかった）。
- 対話モードでの実験。`ask` の実験は `claude -p` だけ。
- AskUserQuestionの回答がPostToolUseの入力にどんな形で入るか（回答を承認の記録にする方式は、このため採らなかった）。
- 自分宛ての予約メッセージや他のセッションからのメッセージが、UserPromptSubmitをどう通るか。
- クラウドの組み込みGitHubの道具の正確な名前。このリポジトリが公開か非公開か、GitHubの契約。
- 定期実行（routines）で確認が必要になったときの動き。
- 公開の事例（ブログなど）と日本語の報告。検索がほぼできず、集められなかった。

## 検証

2026-12-31に出典を開き直した。[n] は出典の一覧の番号。

| 主張 | 出典 | 判定 | 補足 |
| --- | --- | --- | --- |
| `ask` は確認画面になる。autoでもフックの `ask` は通常、確認画面へ行く | [1][2] | 確認できた | 保護されたパスなどは分類器が先に拒否することがある |
| `ask` が確認なしに実行された報告が複数あり、多くは自動で閉じられた。修正例もある。同じ環境で `deny` は効いた | [12]〜[17] | 確認できた | #89561、#79356、#86754、#88604、#51255はbotが自動で閉じた。#77212は修正済み |
| `claude -p` ではフックの `ask` は4モードとも拒否。AskUserQuestionは一覧にない | [E] | 確認できた | 再実行はせず、保存された出力を読んだ |
| クラウドのモードは3つ。フックと `ask`・`deny` は1リポジトリのセッションで効き、`allow` は効かない | [2][6] | 確認できた | Claude Tag、プロジェクトのスレッドなどは例外（問い6に一部記載） |
| `Bash(git push *)` は言い換えで抜ける。フックの語の解析も抜ける | [4][E] | 確認できた | 報告の `publish_gate.py` を作業用の場所で実行。base64、`bash x.sh`、`git $C origin main` は通過した（`git push origin $B` は拒否） |
| 質問できるのはメインの会話だけ | [7][9] | 一部だけ確認できた | 通常のサブエージェントと `context: fork` は正しい。会話を引き継ぐforkは道具の除外を受けない |
| ワークフローは実行中に入力を受けない。段ごとに分ける | [8] | 確認できた | 権限の確認と使用上限の待ちでは止まる |
| 設定の `permissions` と `hooks` の変更は実行中のセッションに反映される | [10] | 確認できた | 「most edits」という書き方 |
| `onFailure: "block"` がないと、フックの失敗や時間切れでは素通りする | [1] | 確認できた | 終了コード2は指定がなくても拒否。`onFailure` は2.1.295以降 |
| 環境の「Required reviewers」でデプロイを待たせられる。Free、Pro、Teamは公開リポジトリのみ。管理者は既定で飛ばせる | [21] | 確認できた | deploy-pages.ymlが `github-pages` を使うことも確認 |

表のほかに、要点9（`--window-size=390` は表示幅500、Playwrightは390）も再実行で一致した。

設計で注意する点（今回の実行と、コードの読み取りで見つけたもの。`publish_gate.py` の穴）：

- `git checkout main && git push` は通過した（実行して確認）。ブランチの判定がコマンドの実行前に行われるため。
- 承認の後の `git commit ... && git push origin main` は、実行前のHEADで照合するので、承認していないコミットが入る（コードの読み取り）。
- 承認の後のMCPの `push_files` などは手元のHEADを変えないので、承認が有効なまま任意の内容を書ける（コードの読み取り）。
