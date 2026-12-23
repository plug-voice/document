# Evaluating and iteratively improving Agent Skills (researched 2026-12-23)

Findings that would change what we write:

1. Anthropic's page still says there is no built-in way to run its evaluations, but this is outdated as a general statement. Claude Code has `claude plugin eval` and skill-creator; **GitHub Copilot has had "GitHub Copilot Evals" (public preview) since 2026-11-17**, for both VS Code and Copilot CLI, including with/without-skill comparison. Do not copy that sentence into the Japanese document.
2. "Skills help" is true on average, not per task. SkillsBench: curated skills +16.6 pp, but 13 of 87 tasks got worse. Comparing with and without the skill is therefore necessary.
3. "Let the AI write the skill" needs a condition. Skills an agent wrote *before solving the task* scored below no-skill (−8.1 to −11.5 pp). Studies of skills distilled from verified execution report gains. This supports "do the real task first, then extract, then test".
4. Anthropic's "Claude A / Claude B" and navigation observation translate to Copilot: ask the agent to create a skill from the conversation; test in a fresh session; read Agent Debug Logs (VS Code) or the timeline (CLI).

## Q1. Is there still no built-in way to run skill evaluations?

### Takeaway
No. Several tools run skill evals as of December 2026. The Copilot-native one is GitHub Copilot Evals (preview). `gh skill` has no eval subcommand in its manual.

### Cited Findings
- The sentence is still on the live page (date not stated): "There is not currently a built-in way to run these evaluations. You can create your own evaluation system." — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- GitHub Changelog, 2026-11-17: "Ask Copilot in your own words or use the /eval command to: Create an eval for a skill, custom agent, or MCP tool in your project." / "Compare runs from before and after a customization change to see whether it helped." / "public preview for Copilot Individual, Copilot Business, and Copilot Enterprise plans". Install: VS Code extension "GitHub Copilot Evals", or a Copilot CLI plugin. Engine is Vally. — [GitHub Copilot Evals is now in public preview](https://blog.github.com/changelog/2026-11-17-github-copilot-evals-is-now-in-public-preview/)
- README (date not stated): "run the same task with and without a skill, or test your edited skill against its last committed version." CLI install: `copilot plugin marketplace add github/evals`, then `copilot plugin install eval@github-copilot-evals`; `/eval` commands need `/settings experimental on` (plain-language requests work without it). Commands: `/eval create|review|improve|run|compare|setup`. Prerequisites: Node.js 24.0.0 (CLI plugin) / 22.15.0 (VS Code), `@microsoft/vally-cli` 0.22.0, Copilot CLI 1.0.85 (listed for custom-agent and MCP execution), Git 2.28.0. "Plugin telemetry is enabled by default". License is source-available, "not open-source". — [github/evals README](https://raw.githubusercontent.com/github/evals/main/README.md)
- Cost and safety warning (date not stated): "Copilot drafting and eval runs can consume uncapped Copilot credits; runs follow your run-approval setting and execute outside an OS or network sandbox." — [Evals getting started](https://github.github.com/evals/getting-started/)
- Claude Code docs (date not stated): "Two tools automate the baseline comparison" — `claude plugin eval` (for plugins) and the skill-creator plugin; "The two formats aren't interchangeable." — [Extend Claude with skills](https://code.claude.com/docs/en/skills)
- `claude plugin eval` (date not stated; requires Claude Code v2.1.269+): "Each case runs three times with your plugin and three times without it". — [Test plugins with evals](https://code.claude.com/docs/en/plugin-evals)
- Anthropic blog, 2026-03-03: skill-creator "helps you write evals, run benchmarks, and keep your skills working as models evolve", "without requiring anyone to write code". — [Improving skill-creator](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills)
- Microsoft Waza is a separate open-source CLI; its README shows `waza compare results-gpt4.json results-sonnet.json` and `waza run ... --agent copilot-cli` (date not stated). — [microsoft/waza](https://github.com/microsoft/waza)
- `gh skill` manual lists install, preview, publish, search, update; no eval (date not stated). — [gh skill manual](https://cli.github.com/manual/gh_skill)
- OpenAI, 2026-01-22 (older than 6 months): "a prompt → a captured run (trace + artifacts) → a small set of checks → a score you can compare over time." Uses `codex exec --json`. — [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)

### Inferences
- For our readers, name Copilot Evals as the tool and keep the manual with/without comparison as the method that works everywhere. Whether a company's Copilot policy allows the plugin/extension must be checked.

### Gaps
- Copilot Evals was not installed or run. Its documentation site has no fetchable sub-pages beyond Getting started. No GA date found.
- The December 2026 Waza blog returned 403; not cited.

## Q2. Does evidence show skills help? When do they hurt? AI-generated vs. human-curated?

### Takeaway
Curated, focused skills raise success on average; a real share of tasks get worse. Model-written skills without execution grounding do not help.

### Cited Findings
- SkillsBench (arXiv v1 2026-02-13, v4 2026-06-14): "Curated Skills raise the average pass rate from 33.9% to 50.5% (+16.6 percentage points...), with configuration-level gains ranging from +4.1 to +25.7 pp. Focused Skills with at most three modules outperform larger or exhaustive bundles, and smaller models with Skills can match larger models without them." 87 tasks, 18 model–harness configurations (no Copilot harness among the four: OpenHands, Gemini CLI, Claude Code, Codex CLI). — [SkillsBench](https://arxiv.org/abs/2602.12670)
- Same paper: Software Engineering +11.6 pp (Natural Science +28.8). "13 of 87 tasks show negative Skills deltas"; causes: "the Skill prescribes an unnecessarily heavyweight pipeline, displaces a stronger default strategy, or points the agent at a solver it cannot debug." Skill length: compact +19.0, standard +21.5, detailed +14.5, "comprehensive documentation (+0.7 pp)". By count: 1 skill +18.0, 2–3 +19.0, ≥4 +10.1 pp. — [SkillsBench full text](https://arxiv.org/html/2602.12670)
- Self-generated: "the agent first authors skill packs with Anthropic's skill-creator, then solves each task with only those packs... Self-generated Skills land below the no-Skills baseline on all three configurations (−8.1 pp on Claude Code + Opus 4.7, −11.3 pp on Codex + GPT-5.5, −11.5 pp on Gemini CLI + Gemini 3.1 Pro), while curated Skills add +18.2 to +24.8 pp". Caveat by the authors: the deficit "mixes content quality with skill-discovery and creator/solver interference effects." The creator was told not to solve the task. — [same](https://arxiv.org/html/2602.12670)
- (Older versions report +16.2 pp / 84 tasks; SkillAxe, 2026-06-10, repeats "human-authored skills improve pass rates by 16.2 percentage points, while LLM-authored skills provide no measurable gain", and reports refinement "closes 47–67% of the gap". Cite v4 numbers.) — [SkillAxe](https://arxiv.org/abs/2606.10546)
- 2026-10-06 (v2 10-08): "The same Skills help some configurations and hurt others on 36.78% of tasks, with trajectories showing that recommended procedures can become an execution burden." — [Agent Skills' Downstream Utility](https://arxiv.org/abs/2610.08875)
- 2026-08-12: "seemingly relevant skills often make the agent incorrectly implement or omit task-required implementation elements"; "skills often turn validation checklists and construction recipes into mandatory work." — [Agent Skills Can Be Harmful](https://arxiv.org/abs/2608.11888)
- 2026-07-24: "a skill changes an agent's behavior simply by being present in context, even when it is never invoked". — [The Regression Tax](https://arxiv.org/abs/2607.22520)
- 2026-04-06: "performance gains degrade consistently as settings become more realistic, with pass rates approaching no-skill baselines" (agent must pick from 34k skills). — [Skills in the Wild](https://arxiv.org/abs/2604.04323)
- **Counter-evidence on AI-made skills.** SPARK (v2 2026-06-03): "SPARK-generated skills consistently surpass no-skill baselines and outperform human-written skills on student models" (skills distilled from environment-verified trajectories; 86 tasks). Same abstract: methods relying on prior plans often yield "negligible or even degraded gains". — [Evidence Over Plans](https://arxiv.org/abs/2605.09192)
- MUSE (v2 2026-07-03): "self-created skills surpass human-authored skills on the successfully covered subset (85.24% vs. 81.17%)" — only the covered subset. — [MUSE-Autoskill](https://arxiv.org/abs/2605.27366)

### Inferences
- Safe wording for the document: "AI が実行の経験や専門知識なしに書いたスキルは効果がないという結果がある。実際の作業で確かめた内容から作り、比較して確かめる". Not safe: "AI が生成したスキルは効果がない".

### Gaps
- No study measured skills on GitHub Copilot, on embedded C work, or skills extracted by a developer from a chat and reviewed by them.
- All papers are arXiv preprints as far as checked (a NeurIPS 2026 listing for SkillsBench appeared in search but was not opened).

## Q3. What is the simplest recommended evaluation procedure?

### Takeaway
A few realistic prompts, each run in a fresh session with and without the skill; then check written expectations and have a person read the results. Sources differ on the number: 2–3 or 3 for output quality, 10–20 or about 20 for triggering.

### Cited Findings
- Anthropic (date not stated): "1. Identify gaps: Run Claude on representative tasks without a Skill... 2. Create evaluations: Build three scenarios... 3. Establish baseline... 4. Write minimal instructions... 5. Iterate". Also "Create evaluations BEFORE writing extensive documentation." Checklist: "At least three evaluations created". — [best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- agentskills.io (date not stated): "Start with 2-3 test cases." / "run each test case twice: once with the skill and once without it (or with a previous version)" / "Add [assertions] after you see your first round of outputs" / "Require concrete evidence for a PASS." / "Remove or replace assertions that always pass in both configurations." Human review and reading execution transcripts are part of the loop. Note the order differs from Anthropic: assertions come after the first run. — [Evaluating skill output quality](https://agentskills.io/skill-creation/evaluating-skills)
- Claude Code: "Seeing a skill trigger tells you Claude found it, not that it did what you intended." / "A fresh session matters because leftover context from authoring the skill will mask gaps in the written instructions." — [skills docs](https://code.claude.com/docs/en/skills)
- skill-creator (date not stated): "come up with 2-3 realistic test prompts"; "The human review loop is usually sufficient." (about skipping blind comparison). — [skill-creator SKILL.md](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)
- Trigger test: "Aim for about 20 queries: 8-10 that should trigger and 8-10 that shouldn't." / "Run each query multiple times (3 is a reasonable starting point)"; split train/validation. — [Optimizing descriptions](https://agentskills.io/skill-creation/optimizing-descriptions)
- OpenAI (2026-01-22): "a small set of 10–20 prompts is enough to surface regressions", including "should_trigger=false" cases. — [OpenAI blog](https://developers.openai.com/blog/eval-skills)
- GitHub (2026-11-17): "AI output can change from one run to the next, so one good answer doesn't tell you whether a customization works well for you." — [Changelog](https://blog.github.com/changelog/2026-11-17-github-copilot-evals-is-now-in-public-preview/)
- Copilot CLI can turn a skill off for the baseline: "copilot skill disable SKILL-NAME and copilot skill enable SKILL-NAME to turn a skill off and back on" (date not stated). — [Adding agent skills for Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
- VS Code (2026-12-15): "Start a fresh chat with the intended harness and workspace... run the skill yourself... Review the tool activity and result"; "test [automatic selection] separately". — [Use Agent Skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills)

### Inferences
- Minimal Copilot procedure (our synthesis, not an official one): 3 prompts → disable skill, run each in a new session → enable, run again → check 3–5 expectations per prompt → read outputs → fix → rerun; separately check that it fires on should-trigger prompts and not on near-miss ones. A `code-review`-style skill is easy to test with a sample containing a planted defect.
- File formats differ (Anthropic's `query/expected_behavior`, agentskills' `evals/evals.json`, plugin-eval directories, Vally). Do not present one JSON as a standard.

### Gaps
- No official source states a minimum number of repeated runs for output-quality evals in Copilot.

## Q4. How to see which files the agent read and what it did

### Takeaway
VS Code: Agent Debug Logs panel (Preview). Copilot CLI: expand the timeline, or read the session files.

### Cited Findings
- What to watch (Anthropic): "Unexpected exploration paths", "Missed connections", "Overreliance on certain sections", "Ignored content". — [best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- agentskills.io: "Read agent execution traces, not just final outputs." — [Best practices for skill creators](https://agentskills.io/skill-creation/best-practices)
- VS Code (2026-12-15): "The Agent Debug Logs panel is in Preview." Open via "... menu in the Chat view, and then select Show Agent Debug Logs" or "Developer: Open Agent Debug Logs". Enable `chat.agentHost.agentDebugLog.enabled` first ("Capture is not retroactive"); Local harness uses `github.copilot.chat.agentDebugLog.fileLogging.enabled`. Views: Logs view ("Expand an event to inspect details such as the system prompt... or the input and output for a tool call"; filters include "discovery"), Summary view, Agent Flow Chart, Cache Explorer. Also "Chat Debug view" and `/troubleshoot`. "Check Discovery events... to see whether a customization was loaded, skipped, or rejected." "The response's References section, where available, is another inclusion check." (said about instructions/prompt files). Logs can contain source code and secrets. — [Debug chat interactions](https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view)
- Copilot CLI (date not stated): Ctrl+O "expands recent items in Copilot's response timeline to show more details", Ctrl+E expands all; `/context` shows token usage; `/skills list`, `/skills info NAME`; `/env` shows loaded skills; `/share file` exports the session; `--output-format=json`; skills are invoked through a tool named `skill`. — [CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
- "Copilot CLI and the GitHub Copilot app store the complete record of each session under ~/.copilot/session-state/." — [About session data](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/session-data)

### Inferences
- Do not tell readers that "References" shows skill files; the doc does not say that. Use tool calls in the debug log / timeline.

### Gaps
- Exactly how a skill load and reference-file reads are labelled in the VS Code log and CLI timeline was not confirmed on screen. Verify by hands-on before writing screen details.

## Q5. Extracting a skill from a real task (Claude A / Claude B)

### Takeaway
Official support exists in Copilot: ask in chat to turn the conversation's process into a skill. Then review and test in a new session.

### Cited Findings
- Anthropic: "Complete a task without a Skill... Ask Claude A to create a Skill... Test on similar tasks: Use the Skill with Claude B (a fresh instance with the Skill loaded)... Iterate based on observation". — [best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- VS Code (2026-12-15): "You can also ask the agent to turn a process from the current conversation into a skill, such as \"create a skill from how we just debugged that.\" Review the generated instructions, file locations, and supporting resources, then verify the skill." Section name "Generate a skill with AI". — [Agent Skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- VS Code 1.110 release notes (2026-03-04): "/create-skill: extract a multi-step workflow into a skill package"; "after debugging an issue over several turns, use /create-skill to capture the procedure as a reusable skill". — [VS Code 1.110](https://code.visualstudio.com/updates/v1_110). `/create-skill` still appears on a learn page dated 2026-11-25: [Introduction to agent skills](https://code.visualstudio.com/learn/customizations/3-skills). The current skills doc does not mention the command.
- Copilot CLI: `/chronicle skills create|skills review|skills status` — "draft, review, and track the status of repository skill proposals generated from observed usage." — [CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
- agentskills.io: "Complete a real task in conversation with an agent, providing context, corrections, and preferences along the way. Then extract the reusable pattern into a skill." — [Best practices](https://agentskills.io/skill-creation/best-practices)
- skill-creator: "they say \"turn this into a skill\"... extract answers from the conversation history first — the tools used, the sequence of steps, corrections the user made". — [SKILL.md](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)

### Inferences
- Lead with the natural-language request (documented for the current VS Code, tool-independent). Mention `/create-skill` only after confirming it in the current UI and harness. "Claude A / Claude B" can be written as 作成するセッションと、使う新しいセッション.

### Gaps
- Whether `/create-skill` works in the Copilot harness (vs. only the deprecated Local harness) is not stated in any page fetched.

## Q6. Testing across models, and retiring skills

### Takeaway
Test with every model you will use. Re-run with/without after model changes; if the model passes without the skill, remove or trim it.

### Cited Findings
- "Skills act as additions to models, so effectiveness depends on the underlying model. Test your Skill with all the models you plan to use it with." / "What works perfectly for Opus might need more detail for Haiku." — [best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- Copilot Evals: "use experiments to compare a skill or model side by side." — [README](https://raw.githubusercontent.com/github/evals/main/README.md)
- Blog (2026-03-03): "Capability uplift skills may become less necessary as models improve. Evals tell you when that's happened." / "If the base model starts passing your evals without the skill loaded, that's a signal the skill's techniques may have been incorporated into the model's default behavior. The skill isn't broken; it's just no longer necessary." Contrast: "Encoded preference skills are more durable, but only as valuable as their fidelity to your actual workflow." — [skill-creator announcement](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills)
- agentskills.io: "if the agent already handles the entire task well without the skill, the skill may not be adding value." — [Best practices](https://agentskills.io/skill-creation/best-practices)
- "Skills developed for prior models are often too prescriptive for Claude Fable 5 and can degrade output quality. Review and consider removing older instructions if default performance is better." (date not stated) — [Prompting Claude Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5). The Fable 5.2 page likewise: "some instructions and interventions designed for earlier models raised cost, caused side effects, or no longer had an effect." — [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
- Claude Code has `/skill-doctor` (cost and usage per skill, to decide what to turn off) and `/doctor prompt-audit` (outdated or conflicting instructions). — [skills docs](https://code.claude.com/docs/en/skills)

### Inferences
- The capability-uplift / encoded-preference split is useful for embedded teams: team procedures (review viewpoints, report format) are "encoded preference" and stay longer; "how to use tool X" skills are retirement candidates.
- Remove/disable check for Copilot: the same `copilot skill disable` comparison from Q3.

### Gaps
- No GitHub or VS Code page found that gives guidance on retiring skills, and no Copilot usage-per-skill report equivalent to `/skill-doctor` was found.
- No quantitative evidence on how often a skill becomes unnecessary after a model upgrade.
