# t2b_fable：進行役の動き

新しい会話に、依頼者役の言葉だけを渡したときの、進行役（メインの会話）の動きである。「費用」は進行役の会話の分で、`draft.py` が動かした書き手、審査役、編集者の分は含まない。

## 1回目

- 依頼者役の言葉：LLM 勉強会の資料を作ってほしい。LLM とは何か、各社（特に OpenAI と Anthropic）の LLM の4段階と公式の用途と単価、コンテキストウィンドウ（サイズの制限、マルチエージェント、コンパクト、セッションの切り替え）、ハーネス（人は LLM を直接操作していない）を扱う。
- かかった時間：0.9 分、費用：約 0.8 ドル、進行役：fable

進行役が呼んだ道具（`SAY` は、途中で依頼者に見せた言葉）：

```text
Skill: study-material
Read: <作業用>/e2e/t2b_fable/repo/.claude/skills/study-material/references/design.md
Bash: git status -sb && ls -a && cat CLAUDE.md 2>/dev/null | head -50 && ls .claude/skills/study-material/references .claude/skills/study-material/scripts .claude/hooks 2>/dev/null
Bash: ls mcp-study skill-study; cat skill-study/premises.md 2>/dev/null | head -60; ls */premises.md; ls research_notes | head -30
Bash: ls -la "research_notes/LLM 勉強会 事前調査" && wc -c "research_notes/LLM 勉強会 事前調査"/* && git log --oneline -5 -- "research_notes/LLM 勉強会 事前調査" && sed -n 1,80p .claude/skills/study-material/scripts/new_material.py
Bash: cd "<作業用>/e2e/t2b_fable/repo/research_notes/LLM 勉強会 事前調査" && head -c 3500 02_anthropic_models.md; echo ----; head -c 3500 03_openai_models.md; echo ----; grep -h '^#' 0[5678]*.md | head -80; head -20 01_llm_basics.md
Bash: cd <作業用>/e2e/t2b_fable/repo && python .claude/skills/study-material/scripts/new_material.py llm-study "LLM 勉強会" && cat llm-study/premises.md && grep -n -A12 'Takeaway' "research_notes/LLM 勉強会 事前調査/08_harness.md" | head -60 && sed -n 1,30p "research_notes/LLM 勉強会 事前調
Write: <作業用>/e2e/t2b_fable/repo/llm-study/premises.md
Bash: cat .claude/hooks/publish_ok.py | head -30
SendUserFile: 
  SAY: 資料の前提（`llm-study/premises.md`）を書いたので、本文を書く前に見てください。 ⏎ 章は、LLM とは、モデルの4段階、コンテキストウィンドウ、その使い方、ハーネス、まとめの6つです。 ⏎ 単価は API の公式単価の表にし、操作の例は Copilot（VS Code と CLI）で示す、でよいですか。
```

最後の返信：

```text
資料の前提（`llm-study/premises.md`）を書いたので、本文を書く前に見てください。
章は、LLM とは、モデルの4段階、コンテキストウィンドウ、その使い方、ハーネス、まとめの6つです。
単価は API の公式単価の表にし、操作の例は Copilot（VS Code と CLI）で示す、でよいですか。
```
