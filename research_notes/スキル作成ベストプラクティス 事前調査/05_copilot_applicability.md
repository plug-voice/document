# Which of Anthropic's skill authoring best practices carry over to GitHub Copilot (VS Code, Copilot CLI) — checked 2026-12-23

Source keys (URL, title, date and quotes are listed under each finding or in "Source register" below): VS-A, VS-B, VS-C, VS-D, GH-A … GH-F, CL, AC (community), GHB (GitHub changelog).

## What should change in what we write?

### Takeaway
GitHub and VS Code official docs publish very little authoring advice (name/description rules, "what and when", relative `/` paths, script pre-approval, verify in a fresh chat). Most of Anthropic's page is **not documented** for Copilot: present it as Anthropic's advice (or general Agent Skills advice), not as Copilot's.

### Cited Findings
Points that would change the document:

1. **MCP tool naming: do not carry over `ServerName:tool_name`.** Copilot CLI: "a server named `my-server` produces tool names like `my-server-fetch`" and "The combined name (`serverName-toolName`) is capped at 64 characters." Permission syntax is a third form: "`MyMCP(create_issue)`, `MyMCP`". GitHub's and VS Code's own sample skills use bare tool names ("Use the `list_workflow_runs` tool"). — [GH-D](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference), [GH-B](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
2. **There IS a skill-listing budget in Copilot CLI**, so "install many skills freely" is not safe. CL 1.0.123 (2026-12-08): "Copilot CLI warns when skill information is shortened or omitted because it exceeds the prompt budget and points to `SKILL_CHAR_BUDGET` to adjust the limit." The default value is not documented. VS Code says the opposite-sounding "This three-level loading system means you can install many skills without consuming context." — [CL](https://github.com/github/copilot-cli/blob/main/changelog.md), [VS-A](https://code.visualstudio.com/docs/agent-customization/agent-skills)
3. **`name` rules differ between surfaces.** VS Code: "Only lowercase letters, numbers, and hyphens… Must match the parent directory name. Maximum 64 characters. Names with invalid characters cause the skill to silently fail to load." CLI reference: "contain only letters, numbers, hyphens, underscores, dots, colons, and spaces. Max 64 characters." GitHub how-to: "Typically, this matches the name of the skill's directory." Safe advice for both: lowercase-hyphen, same as folder name. — [VS-B](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference), [GH-D](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference), [GH-B](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
4. **A skill does not guarantee behavior.** "Loading instructions or invoking a skill doesn't guarantee that the model follows every rule, completes every step, or runs a bundled script." — [VS-D](https://code.visualstudio.com/docs/agents/concepts/customization)
5. **`/create-skill` needs care.** It was introduced in VS Code 1.110 (2026-03-04): "`/create-skill`: extract a multi-step workflow into a skill package". The current Agent Skills page (approved 2026-12-15) and the current Copilot-harness slash-command table no longer list it; they describe asking the agent in natural language, or **New Skill** in the Agent Customizations editor. The "Local harness" was retired (GHB title, Nov 16: "VS Code retires the Local harness"). — [VS 1.110](https://code.visualstudio.com/updates/v1_110), [VS-A](https://code.visualstudio.com/docs/agent-customization/agent-skills), [cheat sheet](https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet)
6. **Skill evaluation tooling now exists** (Anthropic's page says there is no built-in way): "GitHub Copilot Evals is now in public preview" (2026-11-17): "After changing a skill, agent, or MCP in your Copilot setup, rerun the same eval… use the /eval command". VS Code extension or CLI plugin; engine is Vally. — [GHB Evals](https://github.blog/changelog/2026-11-17-github-copilot-evals-is-now-in-public-preview/)
7. **`allowed-tools` pre-approval is a risk, and omitting a tool does not guarantee a prompt in CLI.** "Only pre-approve the `shell` or `bash` tools if you have reviewed this skill and any referenced scripts…" / "In Copilot CLI, omitting a tool from `allowed-tools` does not guarantee a permission prompt." VS-B's field table does not list `allowed-tools`. — [GH-B](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills), [VS-B](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)

### Recommendation-by-recommendation table
Verdicts: **As is** = official Copilot/VS Code docs say the same. **Differs** = valid with a difference. **Claude-only**. **Not documented** = no official GitHub/VS Code statement found (may still be good general practice).

| Anthropic recommendation | Verdict | Evidence (verbatim) |
|---|---|---|
| Concise is key; loading in 3 levels | As is (mechanism). "Only add what the model doesn't know" is community only | VS-A: "Skills load content progressively to keep your context efficient." AC: "Do not include information Copilot already knows from its training data" |
| Degrees of freedom | Not documented (community only) | AC: "Use numbered steps only for concrete, repeatable procedures (build, deploy, environment setup) where the sequence genuinely matters." |
| Test with all models (Haiku/Sonnet/Opus) | Claude-only as written; multi-model testing not documented for skills | — |
| `name` max 64, lowercase/numbers/hyphens | Differs by surface (point 3) | VS-B, GH-D |
| No reserved words / XML tags | Claude-only (not in Copilot docs) | — |
| `description` non-empty, max 1,024 | As is | GH-D: "What the skill does and when to use it. Max 1024 characters." VS-B: "Maximum 1024 characters." |
| Description says what and when; be specific | As is | VS-B: "what the skill does **and when to use it**. Be specific about both capabilities and use cases" |
| Include key terms | Not documented officially (community only) | AC: "Verbose descriptions… reduce visibility… aim for the shortest text that still communicates WHAT, WHEN, and relevant KEYWORDS." |
| Write description in third person | Not documented. Samples use imperative / "Guide for…" | VS-A: "Run relevant project tests and report the results. Use when validating a code change." |
| Gerund naming | Not documented | GH-B: "Skill subdirectory names should be lowercase and use hyphens for spaces." |
| SKILL.md under 500 lines | Not documented officially. Community file says ~200 | AC: "If your SKILL.md exceeds ~200 lines, consider splitting detailed content into subdirectories." |
| Progressive disclosure into extra files | As is, with a condition | VS-A: "only when it references them. If a file isn't referenced in the instructions, it won't be loaded." |
| References one level deep; TOC for >100 lines | Not documented (partial-read behavior is Claude-specific wording) | — |
| Workflows with steps / checklists | Steps: As is. Checklist: community only | VS-B: "Step-by-step procedures to follow". AC: "create a TODO list where each step references the relevant documentation" |
| Feedback loops (validate → fix → repeat) | Not documented as authoring advice | (GitHub sample only: "verify the fix before committing changes") |
| No time-sensitive info; consistent terminology | Not documented | — |
| Template / examples patterns | As is for examples; template not stated as advice | VS-B: "Examples of the expected input and output" |
| Build evaluations first (≥3) | Differs: eval tools exist; "first" and "three" not documented | GHB Evals; VS-C: "File analysis complements, but doesn't replace, testing the customization on a representative task." |
| Develop iteratively (Claude A creates, Claude B tests) | Differs: AI generation + fresh-chat test documented | VS-A: "You can also ask the agent to turn a process from the current conversation into a skill"; "Start a fresh chat with the intended harness and workspace." |
| Observe how the model navigates the skill | As is (weaker form) | VS-A: "Review the tool activity and result to confirm that it uses the expected instructions and resources." |
| Forward slashes, not Windows paths | As is | VS-B: "Use Unix-style `/` path separators to keep skills portable across operating systems." |
| Offer a default, not many options | Not documented | — |
| Scripts: solve, don't defer; no magic numbers | Not documented officially (community: error handling only) | AC: "Handle errors gracefully with clear messages" |
| Provide utility scripts; say run vs. read | Scripts: As is. Run/read distinction: not stated, but "describe when and how to run" | GH-B: "describe when and how to run the script." |
| Visual analysis; plan-validate-execute | Not documented | — |
| claude.ai / Claude API package limits | Claude-only; omit | — |
| List dependencies; don't assume installed | Differs: docs ask to check them when adapting a skill; community has a Prerequisites section | VS-A: "Check commands, file paths, dependencies, and assumptions about the project." |
| MCP `ServerName:tool_name` | Does not apply (point 1) | GH-D |

### Inferences
- "Not documented" ≠ "false in Copilot". Items about writing clarity are model-independent in nature, but no Copilot source confirms them.
- For Windows users: CLI runs on PowerShell, so a skill that ships only `.sh` scripts may not run; AC suggests Python/pwsh/Node. The install page lists "(On Windows) **PowerShell**." ([install](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli))

### Gaps
- Default value of `SKILL_CHAR_BUDGET`, and any VS Code limit on number of skills: not found. No documented body-size limit for either.
- Whether Copilot CLI adds a `ServerName:tool_name`-style resolution: not tested; docs only show the hyphen form.

## What do GitHub Docs and VS Code Docs themselves recommend?

### Takeaway
Official advice is short. The only long "best practices" text is a community-contributed instructions file in GitHub's `github/awesome-copilot`, which should be labelled as such.

### Cited Findings
- VS-A/VS-B: what+when description; keep `name` = folder; "Write clear, specific instructions that describe: What the skill helps accomplish / When to use / Step-by-step procedures / Examples of expected input and output / References to any included scripts or resources"; reference files by Markdown link or `#file:` relative to SKILL.md; review and verify; "Only reuse skills you trust." [VS-A](https://code.visualstudio.com/docs/agent-customization/agent-skills), [VS-B](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- VS-A: test manual and automatic invocation separately: "Discovery and installation make a skill available; they don't guarantee that the agent selects it for every relevant request." [VS-A](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- GH-B: skills vs instructions: "We recommend using **custom instructions** for simple instructions relevant to almost every task…, and **skills** for more detailed instructions that Copilot should only access when relevant." [GH-B](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
- GH-F: use a skill for "A repeatable workflow… A consistent output format… A workflow you sometimes need, but not always." For external systems "Use an MCP server to provide the tools, which a skill can then describe how to use." [GH-F](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations)
- GH-C (code review only): "use a review-focused skill directory name such as `code-review`." [GH-C](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
- AC (community): also recommends a `## Gotchas` section ("consistently the most valuable part of any skill"), imperative mood, decision criteria for open-ended tasks, `--help` in scripts, no stored credentials. [AC](https://github.com/github/awesome-copilot/blob/main/instructions/agent-skills.instructions.md)

### Inferences
- The GitHub `get-started/best-practices` and `cli-best-practices` pages contain no skill-authoring section (only incidental mentions).

### Gaps
- No GitHub Blog article specifically on writing skills was found.

## Which frontmatter fields are supported?

### Takeaway
Common to both: `name`, `description`, `argument-hint`, `user-invocable`, `disable-model-invocation`.

### Cited Findings
| Field | VS Code (VS-B) | Copilot CLI (GH-D) |
|---|---|---|
| name, description | required | required |
| argument-hint, user-invocable, disable-model-invocation | yes | yes |
| allowed-tools | not listed | yes: "string or string[]… automatically allowed when the skill is active" |
| context: fork | yes; "enable the `github.copilot.chat.skillTool.enabled` setting" | not listed |
| license | not listed | not in GH-D table; GH-B lists "**license** (optional)" |
| model | not listed | not listed |

- CLI 1.0.129 (2026-12-18): "Load Agent Plugins skills that use Copilot-specific frontmatter fields, and warn about unknown fields instead of skipping the skill." — [CL](https://github.com/github/copilot-cli/blob/main/changelog.md)
- `gh skill publish` validates against agentskills.io and requires "allowed-tools is a string, not an array", "Each skill name matches its directory name". — [gh manual](https://cli.github.com/manual/gh_skill_publish)

### Inferences
- Plugin skills get a namespace automatically in VS Code ("Do not manually add namespace prefixes"), while GH-D allows colons; do not write prefixes.

### Gaps
- `compatibility` / `metadata` (agentskills.io fields) are not described in the Copilot docs checked.

## How are skills loaded, and what limits exist?

### Takeaway
Metadata → body → referenced files, invoked automatically by description or manually by `/name`.

### Cited Findings
- "Discovery: Copilot reads the skill's `name` and `description`… Instructions loading… Resource access". — [VS-A](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- "When invoked (via `/SKILL-NAME` or automatically by the agent), the skill's content is injected into the conversation." — [GH-D](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
- "Copilot automatically discovers all of the files in the skill's directory and makes them available alongside the skill's instructions." — [GH-B](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
- CLI has a `dynamicRetrieval` setting: "embeddings-based dynamic instruction retrieval. Set `skills` to `false` to disable retrieval for skills." — [GH-E](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference)
- CL 1.0.48 (2026-05-14): "Skill content injected to the model no longer includes YAML frontmatter metadata". — [CL](https://github.com/github/copilot-cli/blob/main/changelog.md)
- Locations: `.github/skills/`, `.claude/skills/`, `.agents/skills/` (project); `~/.copilot/skills/`, `~/.agents/skills/` (personal). — [GH-A](https://docs.github.com/en/copilot/concepts/customizations/agent-skills). VS-B's table lists only `.github/skills/` and `~/.copilot/skills/` as "a supported location" for the Copilot harness.

## Script execution, approval, dependencies

### Cited Findings
- CLI: "run the `convert-svg-to-png.sh` script from this skill's base directory" (sample wording for SKILL.md). — [GH-B](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
- VS Code: "Skills can include scripts that run tools or interact with external systems. Review security considerations before using them." — [VS-A](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- `gh skill` warning: "Skills are not verified by GitHub and may contain prompt injections, hidden instructions, or malicious scripts." — [GH-C](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)

### Gaps
- No documented VS Code rule for how script paths inside a skill are resolved at execution time (only link paths relative to SKILL.md).

## AI-assisted creation, validation, debugging

### Cited Findings
| Feature | Exact name / how | Version / date |
|---|---|---|
| VS Code generate | `/create-skill` ([1.110](https://code.visualstudio.com/updates/v1_110)); now "Generate a skill with AI" by asking the agent ([VS-A](https://code.visualstudio.com/docs/agent-customization/agent-skills)) | 1.110, 2026-03-04; page 2026-12-15 |
| VS Code editor | **Chat: Open Customizations** → Skills → **New Skill**; **Browse** marketplace (Preview) ([VS-A](https://code.visualstudio.com/docs/agent-customization/agent-skills)) | date of introduction not checked |
| VS Code analysis | "Chat Customizations Evaluations" extension ("ambiguity, contradictions, and overly complex rules"), skill evals with Waza ([VS-C](https://code.visualstudio.com/docs/agent-customization/overview)) | Preview; date not stated |
| Debug | response **References** section, Agent Debug Logs ([VS-C](https://code.visualstudio.com/docs/agent-customization/overview)) | — |
| CLI manage | `/skills list|info|add|remove|reload`, `copilot skill list/add/remove/enable/disable` ([GH-D](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)); `copilot skill` enable/disable added 1.0.85 (2026-09-16) ([CL](https://github.com/github/copilot-cli/blob/main/changelog.md)) | — |
| CLI draft from usage | `/chronicle skills create|review|status`: "draft, review, and track the status of repository skill proposals generated from observed usage" ([GH-D](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)); `review` added 1.0.66 (2026-06-30) ([CL](https://github.com/github/copilot-cli/blob/main/changelog.md)) | — |
| `gh skill` | search / preview / install / update / publish; "`gh skill` is in public preview… version 2.90.0 or later"; `gh skill publish --dry-run` validates against the spec ([GH-C](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills), [GHB](https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/)) | 2026-04-16 |
| Evals | `/eval`, GitHub Copilot Evals ([GHB](https://github.blog/changelog/2026-11-17-github-copilot-evals-is-now-in-public-preview/)) | preview, 2026-11-17 |

### Gaps
- Whether `/create-skill` still works in the VS Code Copilot harness today was not verified in a running product. Do not state it without checking.
- The how-to says `/skills get SKILL-NAME`; the command reference says `/skills info NAME`. CL 1.0.111 (2026-11-13) says the usage text names "the get and remove verbs instead of the retired info and delete", so use `get`.

## What changed in the last 3 months (from 2026-09-23)?

### Cited Findings
- VS Code 1.147 (2026-11-18): "Skills over MCP (SEP-2640) is now enabled by default"; built-in `/html-preview` and `/vscode-ui` skills. ([1.147](https://code.visualstudio.com/updates/v1_147)) — contradicted by VS-A (2026-12-15): `chat.agentHost.mcpSkills.enabled` "is off by default".
- VS Code 1.148 (2026-11-25): "Support for representing SEP-2640 Skills over MCP". 1.149–1.151 notes (Dec 2–15) have no mention of "skill". ([1.148](https://code.visualstudio.com/updates/v1_148))
- CLI changelog ([CL](https://github.com/github/copilot-cli/blob/main/changelog.md)): 1.0.100 (10-19) `allowed-tools` comma parsing; 1.0.106/107 (11-05/06) "A top-level SKILL.md in a skills directory now produces a warning"; 1.0.108 (11-09) disabled-skill names case-insensitive; 1.0.115 (11-23) rewinding a skill turn keeps instructions removed; 1.0.123 (12-08) skill budget warning; 1.0.126 (12-14) sandbox can read plugin skills' reference files; 1.0.129 (12-18) loads `.copilot/skills/` project skills, warns on unknown fields.
- GitHub changelog: Copilot Evals preview (11-17); "VS Code retires the Local harness" (11-16, seen as a related-post title only; the article itself was not opened).

### Gaps
- The GitHub changelog was not exhaustively paged through for Oct–Dec; only targeted searches.
- 1.0.129 adds `.copilot/skills/` as a project location, which GH-A/GH-D do not yet list.

## Source register

### Cited Findings
| Key | Title | URL | Date | Quote |
|---|---|---|---|---|
| VS-A | Use Agent Skills in VS Code | https://code.visualstudio.com/docs/agent-customization/agent-skills | 2026-12-15 | "Skills load content progressively to keep your context efficient." |
| VS-B | Agent Skills reference | https://code.visualstudio.com/docs/agents/reference/agent-skills-reference | 2026-12-15 | "Names with invalid characters cause the skill to silently fail to load." |
| VS-C | Customize agents for your workflow (overview page) | https://code.visualstudio.com/docs/agent-customization/overview | 2026-12-15 | "analyzes skills, custom agents, instructions, and prompt files for ambiguity" |
| VS-D | Customization concepts | https://code.visualstudio.com/docs/agents/concepts/customization | not stated | "Model-driven guidance." |
| GH-A | Agent skills | https://docs.github.com/en/copilot/concepts/customizations/agent-skills | not stated | "IDE support depends on the version you use." |
| GH-B | Adding agent skills for GitHub Copilot CLI | https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills | not stated | "Skill files must be named `SKILL.md`." |
| GH-C | Adding agent skills for GitHub Copilot | https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills | not stated | "`gh skill` is in public preview and subject to change." |
| GH-D | GitHub Copilot CLI command reference | https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference | not stated | "Max 1024 characters." |
| GH-E | GitHub Copilot CLI configuration directory | https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference | not stated | "Skill names to disable." |
| GH-F | Comparing Copilot customization features | https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations | not stated | "Avoid filling the context window with instructions unrelated to the current task." |
| CL | copilot-cli changelog | https://github.com/github/copilot-cli/blob/main/changelog.md | latest entry 1.0.129, 2026-12-18 | "warn about unknown fields instead of skipping the skill" |
| AC | Agent Skills File Guidelines (community repo github/awesome-copilot) | https://github.com/github/awesome-copilot/blob/main/instructions/agent-skills.instructions.md | not stated | "Guidelines for creating high-quality Agent Skills for GitHub Copilot" |
| GHB | Manage agent skills with GitHub CLI | https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/ | 2026-04-16 | "Today we're launching gh skill" |
| GHB | GitHub Copilot Evals is now in public preview | https://github.blog/changelog/2026-11-17-github-copilot-evals-is-now-in-public-preview/ | 2026-11-17 | "An eval is a repeatable test for AI behavior." |

### Inferences
- GitHub docs pages show no date; they were fetched on 2026-12-23 and reflect the current published text.

### Gaps
- Japanese versions of the GitHub/VS Code pages were not checked (terminology for the Japanese document should be checked separately).
