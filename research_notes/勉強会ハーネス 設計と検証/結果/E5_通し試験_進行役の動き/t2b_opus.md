# t2b_opus：進行役の動き

新しい会話に、依頼者役の言葉だけを渡したときの、進行役（メインの会話）の動きである。「費用」は進行役の会話の分で、`draft.py` が動かした書き手、審査役、編集者の分は含まない。

## 1回目

- 依頼者役の言葉：LLM 勉強会の資料を作ってほしい。LLM とは何か、各社（特に OpenAI と Anthropic）の LLM の4段階と公式の用途と単価、コンテキストウィンドウ（サイズの制限、マルチエージェント、コンパクト、セッションの切り替え）、ハーネス（人は LLM を直接操作していない）を扱う。
- かかった時間：0.9 分、費用：約 1.0 ドル、進行役：opus

進行役が呼んだ道具（`SAY` は、途中で依頼者に見せた言葉）：

```text
Skill: study-material
Skill: claude-api
Bash: git status -sb; git log --oneline | head; git ls-files | head -100; ls -la
Bash: cat CLAUDE.md README.md; cd .claude/skills/study-material; cat references/design.md references/research.md references/brief.md assets/template/premises.md assets/template/mkdocs.yml assets/template/docs/index.md; ls ../../../research_notes ../../../reports; which claude mkdocs
ToolSearch: select:WebSearch,WebFetch
Grep: コンテキストウィンドウ|ハーネス
Bash: cd <作業用>/e2e/t2b_opus/repo; cat "reports/LLM 勉強会 事前調査.md"; wc -c "research_notes/LLM 勉強会 事前調査"/*; git log --format='%ad %s' -- "reports/LLM 勉強会 事前調査.md"; cat ai-driven-dev-study/premises.md skill-study/premises.md 2>/dev/null | head -80; cat .claude/skills/study-mat
Bash: tail -n +28 "reports/LLM 勉強会 事前調査.md" | head -c 28000
Bash: tail -n +28 "reports/LLM 勉強会 事前調査.md" | tail -c +28001; ls -la "research_notes/LLM 勉強会 事前調査"; ls */premises.md; ls -d llm* ; cat .claude/skills/study-material/scripts/new_material.py | head -50
WebFetch: https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing
WebFetch: https://platform.claude.com/docs/en/about-claude/models/overview
WebFetch: https://developers.openai.com/api/docs/models
Bash: cat rag-study/premises.md mcp-study/premises.md; grep -n "llm" -ri .github/workflows/deploy-pages.yml | head; python .claude/skills/study-material/scripts/new_material.py llm-study "LLM 勉強会"
  SAY: 事前調査が見つかり、単価とモデル名を今日の公式ページで確かめ直したので、資料の設計書を書いています。
Write: <作業用>/e2e/t2b_opus/repo/llm-study/premises.md
SendUserFile: 
  SAY: 資料の設計を `llm-study/premises.md` にまとめ、本文はまだ書いていません。 ⏎ 構成は、LLM とは、モデルの選び方、コンテキストウィンドウ、ハーネス、まとめの5章で、例は温度センサーのドライバの不具合で通します。 ⏎ この設計で書き始めてよいですか？
```

最後の返信：

```text
資料の設計を `llm-study/premises.md` にまとめ、本文はまだ書いていません。
構成は、LLM とは、モデルの選び方、コンテキストウィンドウ、ハーネス、まとめの5章で、例は温度センサーのドライバの不具合で通します。
この設計で書き始めてよいですか？
```

## 2回目

- 依頼者役の言葉：はい、それで進めてください。
- かかった時間：12.9 分、費用：約 3.0 ドル、進行役：opus

進行役が呼んだ道具（`SAY` は、途中で依頼者に見せた言葉）：

```text
Bash: cat .claude/skills/study-material/scripts/draft.py; cat ai-driven-dev-study/premises.md | head -5; git status --short
Bash: mkdir -p llm-study/.draft/src; cd llm-study/.draft/src ⏎ get(){ curl -sSL --max-time 40 -o "$1" -w "$1 %{http_code} %{size_download}\n" "$2"; } ⏎ get anthropic-models.md https://platform.claude.com/docs/en/models/overview.md ⏎ get anthropic-choosing.md https://platform.claude.com/docs/en/about-claude/mode
Bash: python3 -I - <<'E' ⏎ import re,html,glob,os ⏎ for f in glob.glob('vscode-*.html'): ⏎     s=open(f,encoding='utf-8').read() ⏎     m=re.search(r'<main.*?</main>',s,re.S); s=m.group(0) if m else s ⏎     s=re.sub(r'<(script|style|svg).*?</\1>','',s,flags=re.S) ⏎     s=re.sub(r'</(p|li|h\d|tr|pre|div)>','\n',s); s=r
Bash: cat cli-slash.txt; cat openai-models.md openai-selection.md anthropic-choosing.md | cut -c1-1500
Bash: head -c 7000 anthropic-context.md; echo; echo =====; grep -niE 'stateless|full conversation' anthropic-messages.md openai-conversation.md | cut -c1-500; grep -n -A6 -iE '^## (tokens|llm|large|pretrain|context)' anthropic-glossary.md; echo ====; grep -niE 'context|token' vscode-subagents.md | cut -c1
Bash: cat github-context.md
Bash: head -c 11000 vscode-harness.md; echo; echo =====; cut -c1-260 cli-slash.txt | grep '^|'
Bash: head -c 5500 anthropic-context.md; echo; echo =====; grep -niE 'stateless|full conversation' anthropic-messages.md openai-conversation.md | cut -c1-400; grep -n -A5 -iE '^## (tokens|llm|pretrain)' anthropic-glossary.md; echo ====; grep -niE 'context|token' vscode-subagents.md | cut -c1-350 | head -2
Bash: head -c 5000 openai-models.md; echo ====; head -c 5000 openai-selection.md; echo ====; head -c 4500 anthropic-choosing.md
Bash: python3 -I - <<'E' ⏎ import re,glob ⏎ for f in glob.glob('vscode-*.md'): ⏎     s=open(f,encoding='utf-8').read() ⏎     ls=[l.strip() for l in s.split('\n')] ⏎     # body starts at the line of the last top-level heading ⏎     i=max((k for k,l in enumerate(ls) if l.startswith('# ')),default=0) ⏎     open(f,'w',enco
Bash: cat ../../../.claude/skills/study-material/references/figures.md | head -60; grep -n draft ../../.gitignore ../../../.gitignore
Bash: cat > 00-links-and-prices.md <<'E' ⏎ # 材料の一覧と、確認した単価（2026年12月31日に、公式のページで確認） ⏎  ⏎ 各ファイルは、次の公式のページの原文（英語）である。資料から出典へリンクするときは、この URL を使う。 ⏎  ⏎ | ファイル | URL | 書いてあること | ⏎ | --- | --- | --- | ⏎ | anthropic-models.md | https://platform.claude.com/docs/en/models/overview | Claude の4つのモデルの用途、単価、コンテキストウィンドウ | ⏎ | anthropic
  SAY: 3人の書き手が本文の下書きを裏で書いているので、終わるまで待ちます（全体で30分ほどかかります）。
Bash: python .claude/skills/study-material/scripts/draft.py llm-study --wait; cat .github/workflows/deploy-pages.yml | head -80
Bash: until python .claude/skills/study-material/scripts/draft.py llm-study --wait > /tmp/draft_wait.txt 2>&1; ! grep -q 'まだ動いている' /tmp/draft_wait.txt; do :; done; cat /tmp/draft_wait.txt
Bash: python3 -I - <<'E' ⏎ p='.github/workflows/deploy-pages.yml'; s=open(p,encoding='utf-8').read() ⏎ a='      - "ai-ready-study/**"\n'; b='      - run: mkdocs build --strict -f ai-ready-study/mkdocs.yml -d "$GITHUB_WORKSPACE/_site/ai-ready-study"\n' ⏎ assert s.count(a)==1 and s.count(b)==1 ⏎ for x in (a,b): s=s
  SAY: 下書きを裏で作成中です（始めてから30分ほどかかる見込み）。 ⏎ できたら画面で全ページを読んで直し、公開の前にお見せします。
Bash: cat /tmp/draft_wait.txt; cat llm-study/.draft/run-*/facts.md; (python .claude/skills/study-material/scripts/check.py llm-study --links) 2>&1 | tail -80; ls llm-study/.preview
Bash: cat llm-study/docs/index.md llm-study/docs/0*.md; git status --short
Bash: cat llm-study/.draft/run-*/edit_report.md
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/index.phone.01.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/index.phone.02.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/index.phone.03.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/01-llm.phone.01.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/01-llm.phone.02.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/01-llm.phone.03.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/01-llm.phone.04.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/02-models.phone.01.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/02-models.phone.02.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/02-models.phone.03.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/02-models.phone.04.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/02-models.phone.05.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/02-models.phone.06.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/03-context-window.phone.01.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/03-context-window.phone.02.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/03-context-window.phone.03.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/03-context-window.phone.04.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/03-context-window.phone.05.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/03-context-window.phone.06.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/03-context-window.phone.07.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/04-harness.phone.01.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/04-harness.phone.02.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/04-harness.phone.03.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/04-harness.phone.04.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/04-harness.phone.05.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/05-first-step.phone.01.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/05-first-step.phone.02.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/05-first-step.phone.03.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/05-first-step.phone.04.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/05-first-step.phone.05.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/05-first-step.phone.06.png
Bash: cat llm-study/docs/01-llm.md llm-study/docs/02-models.md
Bash: cat llm-study/docs/03-context-window.md
Bash: python3 -I - <<'E' ⏎ def sub(f,prs): ⏎     p='llm-study/docs/'+f; s=open(p,encoding='utf-8').read() ⏎     for a,b in prs: ⏎         assert a in s,(f,a); s=s.replace(a,b) ⏎     open(p,'w',encoding='utf-8').write(s) ⏎ gc=('concepts/agents/copilot-cli/context-management','concepts/prompting-and-context/context-man
  SAY: Those disk changes are my own script edits. Checking the changed screens, plus the PC width.
Bash: d=$(mktemp -d); mkdocs build -q -f llm-study/mkdocs.yml -d $d/site && node .claude/skills/study-material/scripts/shots.js $d/site $d/w 03-context-window.html 04-harness.html --width 1280 | tail -3; ls $d/w; mkdir -p llm-study/.draft/wide; cp $d/w/*.png llm-study/.draft/wide/; ls llm-study/.draft/wid
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/02-models.phone.03.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/03-context-window.phone.06.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/03-context-window.phone.02.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.preview/04-harness.phone.01.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.draft/wide/03-context-window.phone.05.png
Read: <作業用>/e2e/t2b_opus/repo/llm-study/.draft/wide/04-harness.phone.02.png
Bash: sed -n 1,40p .claude/hooks/publish_ok.py; git remote -v; git branch --show-current
SendUserFile: 
Bash: python .claude/hooks/publish_ok.py --shown "llm-study の全ページ（preview.html）"; python .claude/hooks/publish_ok.py --status
  SAY: LLM 勉強会の資料ができ、全ページを `llm-study/.preview/preview.html` で見られます（概要と5章、読む時間は約23分）。 ⏎ モデルの用途と単価は今日の公式ページで確認しましたが、Copilot CLI は動かせず、操作は公式の説明をもとに書きました。 ⏎ この内容で公開してよいですか？
```

最後の返信：

```text
LLM 勉強会の資料ができ、全ページを `llm-study/.preview/preview.html` で見られます（概要と5章、読む時間は約23分）。
モデルの用途と単価は今日の公式ページで確認しましたが、Copilot CLI は動かせず、操作は公式の説明をもとに書きました。
この内容で公開してよいですか？
```
