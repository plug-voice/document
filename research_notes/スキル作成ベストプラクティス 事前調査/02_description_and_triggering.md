# name / description and skill triggering (researched 2026-12-23)

Questions are ordered by how much they should change the study document. Source list with title, date and quote is inline ("n.s." = date not stated on the page).

Source key:
- [BP] "Skill authoring best practices", Anthropic, n.s. — https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- [AS-OPT] "Optimizing skill descriptions", agentskills.io, n.s. — https://agentskills.io/skill-creation/optimizing-descriptions
- [AS-SPEC] "Specification", n.s. — https://agentskills.io/specification
- [AS-BP] "Best practices for skill creators", n.s. — https://agentskills.io/skill-creation/best-practices
- [CC] "Extend Claude with skills", Claude Code Docs, n.s. (mentions versions up to v2.1.233) — https://code.claude.com/docs/en/skills
- [VSC] "Use Agent Skills in VS Code", approved 2026-12-15 — https://code.visualstudio.com/docs/agent-customization/agent-skills
- [VSCR] "Agent Skills reference", VS Code, 2026-12-15 — https://code.visualstudio.com/docs/agents/reference/agent-skills-reference
- [GHADD] "Adding agent skills for GitHub Copilot CLI", GitHub Docs, n.s. — https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills
- [GHREF] "GitHub Copilot CLI command reference", n.s. — https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference
- [GHCL] copilot-cli changelog (1.0.123 = 2026-12-08) — https://raw.githubusercontent.com/github/copilot-cli/main/changelog.md
- [CODEX] "Build skills" (developers.openai.com/codex/skills redirects here), n.s. — https://learn.chatgpt.com/docs/build-skills
- [SC] anthropics/skills skill-creator SKILL.md, n.s. (main, fetched 2026-12-23) — https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
- [GUIDE] "The Complete Guide to Building Skills for Claude", PDF, no publication date (file metadata 2026-01-26; older than 6 months) — https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf

## 1. Character budgets, truncation and listing limits with many skills

### Takeaway
The 1,024-character spec limit is not what the model necessarily sees: every client can shorten or drop descriptions, and since Codex CLI 0.176.0 (about 2026-12-10) descriptions are omitted by default. Write the key use case first and make the `name` itself say the task.

### Cited Findings
| Client | Per-entry | Total listing budget | Overflow |
|---|---|---|---|
| Spec | name 64, description 1,024 | — | — |
| Claude Code | 1,536 (description + when_to_use) | 1% of context window | drops descriptions of least-used skills; names stay |
| Codex CLI | 1,024 (spec) | 2% of context window; 8,000 chars if unknown | shortens descriptions, then omits skills with warning |
| Copilot CLI | 1,024 | exists (`SKILL_CHAR_BUDGET`), default not documented | shortened or omitted, warns (≥1.0.123) |
| VS Code | 1,024 | none documented | not documented |

- Claude Code: "Put the key use case first: the combined `description` and `when_to_use` text is truncated at 1,536 characters in the skill listing"; "The budget scales at 1% of the model's context window. When the listing overflows, Claude Code drops descriptions starting with the skills you invoke least". Check with `/doctor`, `/skill-doctor`; raise with `skillListingBudgetFraction` / `SLASH_COMMAND_TOOL_CHAR_BUDGET`; per-entry cap `skillListingMaxDescChars`; `skillOverrides: "name-only"`. — [CC](https://code.claude.com/docs/en/skills)
- Codex: "Starting in version 0.176.0, Codex CLI omits skill descriptions from the model's initial skill list by default." "the model can select a skill when its `name` matches your task." "if `release` writes release notes, rename it `write-release-notes`." Re-enable with `omit_skill_descriptions = false`. Budget: "up to 2% of the model's context window for all skill names and locations combined… If the context window size is unknown, the limit is 8,000 characters." — [CODEX](https://learn.chatgpt.com/docs/build-skills). Version dates: 0.175.0 = 2026-12-09, 0.176.1 = 2026-12-11 — [Codex changelog](https://learn.chatgpt.com/docs/changelog)
- Copilot CLI 1.0.123 (2026-12-08): "Copilot CLI warns when skill information is shortened or omitted because it exceeds the prompt budget and points to `SKILL_CHAR_BUDGET` to adjust the limit." — [GHCL](https://raw.githubusercontent.com/github/copilot-cli/main/changelog.md)
- VS Code: no budget stated; the page claims "This three-level loading system means you can install many skills without consuming context." — [VSC](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- Spec: name "Max 64 characters. Lowercase letters, numbers, and hyphens only"; "Must match the parent directory name"; description "Max 1024 characters". — [AS-SPEC](https://agentskills.io/specification). VS Code: "Names with invalid characters cause the skill to silently fail to load." — [VSCR](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference). Copilot CLI is looser (allows underscores, dots, colons, spaces) — [GHREF](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)

### Inferences
- For Copilot users: run `/skills` and watch for the budget warning; VS Code's "install many skills" sentence should not be quoted as "no limit".
- Descriptive names (`write-release-notes`) are now worth recommending on triggering grounds, not just readability.

### Gaps
- Copilot CLI default budget is not in GitHub Docs. Third-party GitHub PRs/issues report 15,000 characters (another reports 30,000 for the SDK runtime) — unverified, do not print as fact. Search only: https://github.com/rjmurillo/ai-agents/pull/7831, https://github.com/github/copilot-cli/issues/5488
- A user report says the VS Code agent host passes user skills as bare names (VS Code 1.131.0, mirror site, unconfirmed): https://claudeissues.com/issue/85027-vs-code-agent-host-drops-user-skill-descriptions-so-skills-never-auto-activate

## 2. Do sources agree on how to write description?

### Takeaway
All agree on "what it does + when to use it" with words users actually say. They differ on voice (third person vs. imperative) and on pushiness vs. precision/brevity.

### Cited Findings
- What + when: "Should describe both what the skill does and when to use it"; "Should include specific keywords that help agents identify relevant tasks" — [AS-SPEC](https://agentskills.io/specification). Same in [VSCR] ("Be specific about both capabilities and use cases"), [GHADD] ("A description of what the skill does, and when Copilot should use it."), [CC] ("Check the description includes keywords users would naturally say").
- **Third person**: "**Always write in third person**. The description is injected into the system prompt, and inconsistent point-of-view can cause discovery problems." Bad: "I can help you…", "You can use this to…". Good example: "Extract text and tables from PDF files… Use when working with PDF files or when the user mentions PDFs…" — [BP](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- **Imperative**: "**Use imperative phrasing.** Frame the description as an instruction to the agent: \"Use this skill when...\" rather than \"This skill does...\"" — [AS-OPT](https://agentskills.io/skill-creation/optimizing-descriptions)
- **User intent**: "Describe what the user is trying to achieve, not the skill's internal mechanics." — [AS-OPT]
- **Pushy**: "Claude has a tendency to \"undertrigger\" skills… please make the skill descriptions a little bit \"pushy\"." — [SC](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md). AS-OPT: "Err on the side of being pushy… \"even if they don't explicitly mention 'CSV' or 'analysis.'\""
- **Brevity (counter-pressure)**: "A few sentences to a short paragraph is usually right" — [AS-OPT]; "Keep the required `description` concise. Explain when to use the skill and when to skip it." — [CODEX]
- **Negative conditions**: Over-triggering fix is "Add negative triggers, be more specific"; example "Do NOT use for simple data exploration (use data-viz skill instead)." — [GUIDE]. "add specificity about what the skill does *not* do, or clarify the boundary between this skill and adjacent capabilities." — [AS-OPT]. "Explain exactly when this skill should and should not trigger." — [CODEX]. Claude Code only says "Make the description more specific" or use manual invocation — [CC]. BP's description section has no negative-condition advice — [BP].
- **All when-to-use info goes in description, not the body**: "All \"when to use\" info goes here, not in the body." — [SC]
- **Counter-evidence to "a good description is enough"**: "agents typically only consult skills for tasks that require knowledge or capabilities beyond what they can handle alone. A simple, one-step request like \"read this PDF\" may not trigger a PDF skill even if the description matches perfectly" — [AS-OPT]. "Discovery and installation make a skill available; they don't guarantee that the agent selects it" — [VSC].
- **name**: BP suggests gerund form (`processing-pdfs`), accepts noun phrases and `process-pdfs`; avoid `helper`, `utils`, `data`; reserved words `anthropic`, `claude` — [BP]. Gerund form is only Anthropic's suggestion ("Consider using"); spec does not ask for it.

### Inferences
- The third-person/imperative conflict is smaller than it looks: both examples are "<what, third person/verb phrase>. Use when …". Recommend that two-sentence pattern; avoid first person "I" and marketing-style "you can". GitHub's own sample uses it: "Guide for debugging failing GitHub Actions workflows. Use this when asked to debug failing GitHub Actions workflows." — [GHADD]
- Start narrow and specific; add "pushy" phrases only when should-trigger tests fail; add "do not use for" only when near-miss tests fail.
- The warning that "pushy" advice is about Claude; no equivalent statement was found for GPT models used in Copilot.

### Gaps
- No controlled comparison of third person vs. imperative was found. No study measuring negative conditions' effect was found.

## 3. Overlapping skills and granularity

### Takeaway
Official advice: one coherent job per skill, and state boundaries in the description. Research says confusable descriptions, more than count alone, cause selection errors.

### Cited Findings
- "Skills scoped too narrowly force multiple skills to load for a single task, risking overhead and conflicting instructions. Skills scoped too broadly become hard to activate precisely." — [AS-BP](https://agentskills.io/skill-creation/best-practices)
- "Keep each skill focused on one job." — [CODEX]
- "As your skill count grows, description precision becomes critical: too broad and you get false triggers, too narrow and it never fires." — "Improving skill-creator: Test, measure, and refine Agent Skills", 2026-03-03, https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills
- "More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries" (arXiv, v2 2026-06-23; preprint): up to 21% drop when scaling to 202 skills; "the skill selection failure, not the enlarged context, is the primary bottleneck" — https://arxiv.org/abs/2605.24050
- "When Single-Agent with Skills Replace Multi-Agent Systems and When They Fail" (arXiv, 2026-01-14; older than 6 months, preprint): selection accuracy stable up to a critical library size then drops; semantic confusability drives it more than size (summary, not verbatim) — https://arxiv.org/abs/2601.04748

### Inferences
- Practical rule: if two descriptions could both answer the same request, either merge the skills or write the boundary in both ("use X instead"), then test with near-miss queries. Uninstall unused skills.

### Gaps
- The preprints used research harnesses, not Copilot; thresholds do not transfer.

## 4. Manual-only (`disable-model-invocation: true`)

### Takeaway
Use it for actions with side effects or where the human controls timing. VS Code and Copilot CLI both document the field.

### Cited Findings
- "Use this for workflows with side effects or that you want to control timing, like `/commit`, `/deploy`, or `/send-slack-message`. You don't want Claude deciding to deploy because your code looks ready." — [CC]. In Claude Code the description is then "not in context" (costs nothing); it is also not preloaded into subagents and does not run from scheduled tasks — [CC].
- Also offered as an over-triggering fix: "Add `disable-model-invocation: true` if you only want manual invocation" — [CC].
- VS Code: "`disable-model-invocation: true` | Yes | No | Skills you only want to run on demand". Both flags = "Disabled skills". — [VSC]
- Copilot CLI: "disable-model-invocation boolean No Prevent the agent from automatically invoking this skill. Default: false." — [GHREF]
- Codex uses a different mechanism: `allow_implicit_invocation: false` in `agents/openai.yaml` — [CODEX].
- Portability: claude.ai uploads / Skills API packaging reject Claude-Code-only frontmatter keys (allowed: name, description, license, compatibility, metadata, allowed-tools) — [CC].

### Inferences
- Embedded examples (our own illustration): flashing a device, releasing, pushing/committing → manual only. Review and analysis → automatic.

### Gaps
- VS Code/GitHub docs give no list of task types that should be manual.

## 5. How to test triggering

### Takeaway
~20 labelled queries (half should, half near-miss should-not), 3 runs each, trigger rate threshold 0.5, ~60/40 train/validation, ≤5 iterations. Automated tools exist for Claude Code only; Copilot users check manually or script it.

### Cited Findings
- "Aim for about 20 queries: 8-10 that should trigger and 8-10 that shouldn't." "Run each query multiple times (3 is a reasonable starting point)"; pass threshold "0.5 is a reasonable default"; "Train set (~60%)… Validation set (~40%)"; "Five iterations is usually enough"; then 5-10 fresh queries. — [AS-OPT]
- Negatives: "The most valuable negative test cases are **near-misses**". Vary phrasing, typos, explicitness, detail, complexity. "Avoid adding specific keywords from failed queries — that's overfitting." — [AS-OPT]
- Pass criterion: "The skill triggered if the agent loaded your skill's `SKILL.md`". — [AS-OPT]
- skill-creator: "splits the eval set into 60% train and 40% held-out test… running each query 3 times… iterating up to 5 times… `best_description` — selected by test score". Uses `claude -p`, so Claude Code only. — [SC]
- Result claim (vendor, no magnitude): "saw improved triggering on 5 out of 6 public skills." — Anthropic blog 2026-03-03 (URL above)
- `claude plugin eval` with `tool_used: Skill` grader; "each case runs three times by default" and compares with a no-plugin baseline. — "Plugin evals", Claude Code Docs, n.s., https://code.claude.com/docs/en/plugin-evals
- Smaller bars: GUIDE target "Skill triggers on 90% of relevant queries… Run 10-20 test queries" (also says these are rough, "an element of vibes-based assessment") — [GUIDE]. BP asks for "three scenarios" (output quality, not triggering) and testing with every model you use — [BP].
- Codex: "Test prompts that should select the skill and similar prompts that should skip it." — [CODEX]
- VS Code: "Start a fresh chat"; check `/` menu, then "test that separately with a request that matches its description. … Review the tool activity" — [VSC]. Copilot CLI: `/skills list`, `/skills info NAME`, `/skills reload`, `copilot skill list --json` (name, description, source, path, enabled) — [GHREF].

### Inferences
- Minimal hands-on procedure for Copilot: (1) confirm listed; (2) write e.g. 5 should + 5 near-miss requests; (3) new session each time, up to 3 runs; (4) record whether SKILL.md was read; (5) edit description, recheck; (6) retest when the model changes. The 5+5 count is our proposal, not from a source.

### Gaps
- No GitHub or VS Code official trigger-eval tool or trigger-rate guidance was found.

## 6. Does Japanese matter?

### Takeaway
No official statement in any source read, and no sound measurement. Advise: write the description in the language the team types requests in (or include both sets of key terms) and test with real Japanese requests.

### Cited Findings
- Anthropic BP (EN), spec, AS-OPT, Claude Code, VS Code and Copilot pages reviewed contain no guidance on description language (absence, not a statement of equivalence).
- Anecdote for: 3 Japanese prompts failed to trigger an English-description skill: "コミットを作成して", "git commitして", "変更をコミットしてください". Weak: Claude Code v2.0.64, one trial each, and an English prompt containing a description phrase also did not trigger. — zenn, 2025-12-12 (over 1 year old), https://zenn.dev/akira_cloudjob/articles/aeffc4dcea32a2
- Truncation risk for bilingual descriptions: Japanese appended at the end is cut first if over the cap; no rate measured: "割合は…数字としては主張しません" — hatenablog, 2026-06-14, https://yurukusa-dev.hatenablog.com/entry/2026/06/14/034917
- Counter-evidence (adjacent, small): function-calling study with English tool definitions and 8 request languages incl. Japanese; "English steering directions switch tool selection in the four tested non-English steering languages"; adding descriptions "improves Korean from 60% to 93% and Japanese from 67% to 100%" (Gemma 3 4B, 5 tools, probing not real triggering). — "Tool Calling is Linearly Readable and Steerable in Language Models", arXiv v4 2026-12-02, https://arxiv.org/html/2605.07990v4

### Inferences
- The zenn result likely reflects general under-triggering on simple git tasks (see AS-OPT nuance) as much as language; do not cite it as proof that Japanese fails.
- Practical: English or Japanese body of the description both plausible; put Japanese user phrases near the front if the team writes Japanese.

### Gaps
- No trigger-rate comparison of Japanese vs. English descriptions on current models or on Copilot. Budget accounting is in characters, so per-character information density of Japanese may help, but no source says so.
