# SKILL.md body and file structure (researched 2026-12-23)

Short names used below (URL, title, date):
- BP = [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), date not stated (local copy)
- AS = [agentskills.io Best practices for skill creators](https://agentskills.io/skill-creation/best-practices), date not stated. Spec = [Specification](https://agentskills.io/specification), date not stated. AS is the open standard that Anthropic originated ([Anthropic engineering post](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)), so BP + AS agreement is **not two independent sources**
- CC = [Claude Code Docs: skills](https://code.claude.com/docs/en/skills), date not stated
- MS-CS = [Copilot Studio: Structure a skill so it loads efficiently](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-structure), 2026-11-24
- VSC = [VS Code: Use Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills), 2026-12-15
- Rethink = [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/), Anthropic, 2026-12-16
- Unhobble = [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/), Anthropic, 2026-12-08
- Lessons = [Lessons from building Claude Code: How we use skills](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/), Thariq Shihipar, 2026-06-03 (claude.com/blog URL redirects here)

## 1. What newer sources (mainly Sept–Dec 2026) change about the advice

### Takeaway
The BP page is partly behind Anthropic's own December 2026 guidance on newer models: drop capital-letter MUST/ALWAYS, give goal + reason + completion criteria instead of scripted steps, and remove outdated rules on each model change. Add three things BP lacks or underplays: a Gotchas section, compaction behaviour (put key instructions at the top), and "tell the agent when to read each file".

### Cited Findings
**MUST / strong language (contradicts BP)**
- BP suggests, when a rule is missed, "using stronger language such as “MUST filter” instead of “always filter,”", and its strict template says "ALWAYS use this exact template structure:" — [BP](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- "IMPORTANT and MUST in all caps | Claude applies those too widely. Keep the rule, just write it as a normal sentence" — [Rethink](https://claude.dev/blog/rethinking-claude-code-best-practices/) (table about CLAUDE.md; the post's /doctor prompt-audit "checks your CLAUDE.md and skills against the model you're running it on")
- "Avoid boosters (IMPORTANT, MUST, CRITICAL) and scripted reasoning." — [Unhobble](https://claude.dev/blog/unhobbling-agent-harnesses/)

**Explain why**
- "Explain the why. Reasoning-based instructions (\"Do X because Y tends to cause Z\") work better than rigid directives (\"ALWAYS do X, NEVER do Y\")." — [agentskills.io Evaluating skills](https://agentskills.io/skill-creation/evaluating-skills)
- "If you find yourself writing ALWAYS or NEVER in all caps, or using super rigid structures, that’s a yellow flag" — [anthropics/skills skill-creator SKILL.md](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md), date not stated
- "For the rules you keep, say when they apply and why." — [Unhobble](https://claude.dev/blog/unhobbling-agent-harnesses/)
- Apparent counter-advice: "State what to do rather than narrating how or why" — [CC](https://code.claude.com/docs/en/skills)
- BP itself has no "explain why" rule for instructions (it only asks to justify constants in scripts) — [BP](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

**Over-constraining newer models**
- "Give Claude the goal, the reasons behind it, and completion criteria. Avoid prescribing steps unless their order or completeness matters. Remove outdated rules." — [Unhobble](https://claude.dev/blog/unhobbling-agent-harnesses/)
- "Avoid redundant verification instructions or intermediate quality review steps." — [Unhobble](https://claude.dev/blog/unhobbling-agent-harnesses/) (same post keeps "Run checks on finished work against clear completion criteria"). This qualifies BP's feedback-loop/checklist advice: keep real validators, drop "double-check your work" lines.
- "Step-by-step instructions | Claude can pick the steps if it knows the goal. A real procedure, like a release, fits better in a skill" — [Rethink](https://claude.dev/blog/rethinking-claude-code-best-practices/) (so ordered procedures in skills stay valid)
- "some instructions and interventions designed for earlier models raised cost, caused side effects, or no longer had an effect"; "delete cautions whose reason no longer holds, and rewrite absolute rules with their scope and reason." — [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2), date not stated (current model)
- "Claude will generally try to stick to your instructions ... be careful of being too specific"; figure caption "State the goal and the constraints, not every step." — [Lessons](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- "If pass rates plateau despite adding more rules, the skill may be over-constrained — try removing instructions" — [agentskills.io Evaluating skills](https://agentskills.io/skill-creation/evaluating-skills)

**Gotchas section (missing from BP; the word does not appear)**
- "The highest-signal content in any skill is the Gotchas section. These sections should be built up from common failure points" — [Lessons](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- "The highest-value content in many skills is a list of gotchas — environment-specific facts that defy reasonable assumptions." / "Keep gotchas in `SKILL.md` where the agent reads them before encountering the situation." / "When an agent makes a mistake you have to correct, add the correction to the gotchas section." — [AS](https://agentskills.io/skill-creation/best-practices)
- Similar, different name: "Edge cases and how to handle them." — [MS-CS](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-structure)

**Compaction and lifetime (missing from BP)**
- "the rendered `SKILL.md` content enters the conversation as a single message and stays there across later turns ... write guidance that should apply throughout a task as standing instructions rather than one-time steps." — [CC](https://code.claude.com/docs/en/skills)
- After auto-compaction Claude Code re-attaches the latest invocation of each skill, "keeping the first 5,000 tokens of each. Re-attached skills share a combined budget of 25,000 tokens"; "put the most important instructions near the top of `SKILL.md`." — [CC](https://code.claude.com/docs/en/skills)

**Hard rules**
- "if it really can't be broken, it should be a deny rule, a hook or a CI check." — [Rethink](https://claude.dev/blog/rethinking-claude-code-best-practices/); same in [CC](https://code.claude.com/docs/en/skills) ("Claude skipped a rule that must hold every time: move the rule into a hook")

**When to load files (BP underplays)**
- "\"Read `references/api-errors.md` if the API returns a non-200 status code\" is more useful than a generic \"see references/ for details.\"" — [AS](https://agentskills.io/skill-creation/best-practices)
- "If a file isn't referenced in the instructions, it won't be loaded." — [VSC](https://code.visualstudio.com/docs/agent-customization/agent-skills)

### Inferences
- "Explain why" vs CC's "rather than narrating how or why" reconcile as: one short clause of reason for a non-obvious rule; no long background narration. This is our reading, not stated by any source.
- The December anti-MUST advice is Claude-specific. Copilot users may run GPT models; treat as "write normal sentences + reason", which no source contradicts.

### Gaps
- No primary source found on what VS Code / Copilot CLI do with a loaded skill at compaction. The 5,000/25,000 numbers are Claude Code only.
- Claude Opus 5.6 blog (2026-12-21) had no skill-authoring content in a keyword check.

## 2. Which BP recommendations have support elsewhere

### Takeaway
Conciseness, progressive disclosure, under 500 lines, degrees of freedom are broadly supported (including Microsoft). Consistent terminology, the "old patterns" section, and partial-read behaviour rest essentially on BP alone.

### Cited Findings
| BP recommendation | Other primary support (a) | Additions / contradictions (b, c) | Dec 2026 status (d) |
|---|---|---|---|
| Concise; only what the model doesn't know | [AS](https://agentskills.io/skill-creation/best-practices): "Would the agent get this wrong without this instruction?"; [CC](https://code.claude.com/docs/en/skills): "every line is a recurring token cost"; [MS-CS](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-structure): "If the agent wouldn't get it wrong without the instruction, cut the instruction."; [Lessons](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/): "Don’t state the obvious" | see §4 evidence | Valid, strongest |
| Degrees of freedom | [AS](https://agentskills.io/skill-creation/best-practices): "Match the specificity of your instructions to the fragility of the task."; [MS-CS](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-structure): "be prescriptive when the steps are fragile" | AS adds: "Favor procedures over declarations" | Valid; default leans to more freedom |
| Default + escape hatch, not many options | [AS](https://agentskills.io/skill-creation/best-practices): "Provide defaults, not menus"; unclear defaults waste time | none found against | Valid (Anthropic/AS only) |
| Templates | [AS](https://agentskills.io/skill-creation/best-practices): "agents pattern-match well against concrete structures"; [Lessons](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/) (template file in assets/); [Gemini CLI](https://geminicli.com/docs/cli/skills-best-practices/) (2026-04-30): "Provide templates: Include common file headers or boilerplate code in the assets/ folder" | AS adds: long/conditional templates go in assets/ | Valid; avoid "ALWAYS use this exact" wording |
| Input/output examples | [AS](https://agentskills.io/skill-creation/best-practices): "stepwise guidance with a working example"; [MS-CS](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-structure): "Worked examples of the expected input and output." | Partial counter: "anti-pattern rules outperform example-heavy content" ([arXiv 2608.23067](https://arxiv.org/abs/2608.23067)) | Valid for few, targeted examples |
| Workflows / checklists / validate loop / plan-validate-execute | [AS](https://agentskills.io/skill-creation/best-practices) has all four; [Codex](https://learn.chatgpt.com/docs/build-skills): "Write imperative steps with explicit inputs and outputs."; [MS-CS](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-structure): "Steps the agent should follow, in order." | Unhobble: no redundant verification or unnecessary step scripting | Valid where order/validation matters |
| Progressive disclosure | [Spec](https://agentskills.io/specification), [VSC](https://code.visualstudio.com/docs/agent-customization/agent-skills), [Codex](https://learn.chatgpt.com/docs/build-skills), [GitHub Docs](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills), [MS-CS](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-structure), [engineering post](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) (2025-10-16) | AS adds "when to load" | Valid |
| Coherent scope (not in BP body; add) | [AS](https://agentskills.io/skill-creation/best-practices) "Design coherent units"; [Codex](https://learn.chatgpt.com/docs/build-skills): "Keep each skill focused on one job."; [MS-CS](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-structure) lists "Mega-skills" as anti-pattern | — | Valid |
| Scripts for deterministic work | [Codex](https://learn.chatgpt.com/docs/build-skills): "Prefer instructions over scripts unless you need deterministic behavior or external tooling."; [AS](https://agentskills.io/skill-creation/best-practices): bundle a script when the agent reinvents it each run | Codex framing is instructions-first (nuance vs BP "Even if Claude could write a script...") | Valid |
| Consistent terminology | No other skill-authoring source found (only Fable 5.2 prose-output advice "consistently using the same word") | — | BP only |
| Time-sensitive info / "old patterns" | No other source found for the "old patterns" device. Related: "Remove outdated rules." ([Unhobble](https://claude.dev/blog/unhobbling-agent-harnesses/)) | — | BP only |
| Forward slashes | Not checked elsewhere (relative paths from skill root: [Spec](https://agentskills.io/specification)) | — | — |

### Inferences
- "Microsoft docs" support is partly derivative (MS-CS wording closely follows AS), so agreement shows adoption more than independent testing.
- [GitHub Docs](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) gives no body-writing guidance beyond "A Markdown body, with the instructions, examples and guidelines"; VS Code likewise gives no length limit. So the study document should cite the standard/Anthropic for body advice.
- One Copilot-relevant note: GitHub recommends "custom instructions for simple instructions relevant to almost every task ... and skills for more detailed instructions that Copilot should only access when relevant." ([GitHub Docs](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills))

### Gaps
- Visual Studio's [skills page](https://learn.microsoft.com/en-us/visualstudio/ide/copilot-agent-skills?view=visualstudio) (2026-09-04) repeats only the 500-line rule; nothing else checked there.

## 3. 500 lines, one level deep, table of contents: wording elsewhere

### Takeaway
500 lines is stated almost everywhere; "one level deep" in Spec and Microsoft; the 100-line TOC threshold only in BP, and Anthropic's skill-creator says 300.

### Cited Findings
**Size**
- BP: "Keep the `SKILL.md` body under 500 lines for optimal performance." — [BP](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- "Instructions (< 5000 tokens recommended)... Keep your main `SKILL.md` under 500 lines." — [Spec](https://agentskills.io/specification)
- "recommends keeping `SKILL.md` under 500 lines and 5,000 tokens — just the core instructions the agent needs on every run." — [AS](https://agentskills.io/skill-creation/best-practices)
- "Keep `SKILL.md` under 500 lines. Move detailed reference material to separate files." — [CC](https://code.claude.com/docs/en/skills)
- "Keep the body lean. Aim for fewer than 500 lines" — [MS-CS](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-structure); [Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/skills) (2026-11-13) same
- "SKILL.md body under 500 lines (<500 lines ideal)" / "Keep SKILL.md under 500 lines; if you're approaching this limit, add an additional layer of hierarchy" — [skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)
- Different unit: "SKILL.md body: Loaded only after the skill triggers (<5k words)." — [Gemini CLI](https://geminicli.com/docs/cli/skills-best-practices/)
- Codex and VS Code/GitHub pages checked state no body limit (Codex limits only the skill list: 2% of context) — [Codex](https://learn.chatgpt.com/docs/build-skills)

**Depth**
- "Keep references one level deep from `SKILL.md`." — [BP]; "Keep file references one level deep from `SKILL.md`. Avoid deeply nested reference chains." — [Spec](https://agentskills.io/specification); "Keep file references one level deep. Avoid chains in which one resource points to another resource." — [MS-CS](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-structure)
- Looser: the Oct 2025 engineering post calls linked files "the third level (and beyond) of detail, which Claude can choose to navigate" — [post](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- BP's reason (partial reads with `head -100`) was found in no other source.

**Table of contents**
- BP: "For reference files longer than 100 lines, include a table of contents at the top."
- **Conflict**: "For large reference files (>300 lines), include a table of contents" — [skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)
- Not found in Spec, AS, CC, VSC, MS-CS, Codex pages checked.

### Inferences
- Write 500 lines / ~5,000 tokens as a guideline (Japanese text uses more tokens per line, so tokens matter; our inference, unmeasured here). The 5,000 figure also equals Claude Code's post-compaction keep size.
- Present TOC as "long reference files get a TOC", with threshold as a guide, not a rule.

### Gaps
- No experiment found testing 500 lines, depth, or TOC thresholds. Whether Copilot partially reads nested files: unknown.

## 4. Measured evidence: focused vs comprehensive

### Takeaway
There is real but limited evidence: SkillsBench shows the "comprehensive" bucket gaining almost nothing (+0.7pp, only 5 tasks). Other 2026 studies show a skill can have no effect or hurt, so "test with and without" matters more than any length rule.

### Cited Findings
- SkillsBench v4 ([arXiv 2602.12670](https://arxiv.org/abs/2602.12670), v1 2026-02-13, v4 2026-06-14; 87 tasks, 8 domains, 18 model-harness configurations; metric = task pass rate): "Curated Skills raise the average pass rate from 33.9% to 50.5% (+16.6 percentage points...)"; "Focused Skills with at most three modules outperform larger or exhaustive bundles". Gains by SKILL.md length bucket (25th/50th/95th percentile cuts): Compact +19.0pp (22 tasks), Standard +21.5 (22), Detailed +14.5 (38), Comprehensive +0.7 (5). Skills per task: 1 → +18.0, 2–3 → +19.0, ≥4 → +10.1 — [v4 HTML](https://arxiv.org/html/2602.12670v4)
- Do not cite v1's "comprehensive −2.9pp" (86 tasks; detailed +18.8, compact +17.1): superseded — [v1](https://arxiv.org/html/2602.12670v1)
- SkillsBench also: self-generated skills scored below no-skill (−8.1 to −11.5pp) while curated added +18.2 to +24.8pp on the same three configurations; 13 of 87 tasks had negative deltas, patterns include "heavyweight pipeline" — [v4](https://arxiv.org/html/2602.12670v4)
- WebDev-Skills-Bench ([arXiv 2608.23067](https://arxiv.org/abs/2608.23067), 2026-08-24; 31 public skills, 1,000 tasks, 4 models): skill injection "reduces mean Pass@2 by 1.3% to 4.2%... and increases token cost by 72% to 394%"; some models are "length-distracted", others "content-misled"
- Ablation ([arXiv 2612.12725](https://arxiv.org/abs/2612.12725), 2026-12-08; Haiku 4.5, Sonnet 5; 1,728 runs): on SWE-bench Lite a skill raised resolved rate 30.6%→88.9% (Haiku) and 80.6%→100% (Sonnet 5); on 12 seeded repos no measurable effect; removing one section (procedure, examples, validation, recovery) changed pass rate by at most 6.9 points (not resolvable with 12 tasks); procedure mattered most on trajectory measures. Caveat: 10 of 12 SWE-bench skills stated the required change (oracle-like), skills 426–822 words
- Static analysis ([arXiv 2608.08453](https://arxiv.org/abs/2608.08453), 2026-08-09; 138,133 public SKILL.md): "skills over 500 lines average 4.76 defects, compared with 1.48 for skills under 50 lines". Defects are rule checks, **not task performance**, and the authors say so
- Rule changes ([arXiv 2610.04832](https://arxiv.org/abs/2610.04832), 2026-10-04): an added checkable rule raised the rate of the required action by +0.23 across four agents; "The gain comes mainly from rules that name a command or path the old Skill did not mention." Only about half the gain remained when the body was loaded on demand

### Inferences
- Safe wording: "In one benchmark, long, exhaustive skills gave almost no gain (+0.7pp vs about +19–22pp for short/standard ones; only 5 tasks)". The buckets are observational across different tasks, not a controlled length experiment.
- 2610.04832 supports "write the concrete command/path the model cannot guess".

### Gaps
- No controlled experiment varying only skill length on the same task found. No benchmark on embedded/C skills or on Copilot specifically (not searched exhaustively).
