# Repo map (first pass, from the repos' READMEs and folder layout)

Ranked by how much each helps the goal: faster, better prompts and cheaper, well-run Claude projects.

| Rank | Repo | What it is | What to take from it | Apply to |
|---|---|---|---|---|
| 1 | prompt-eng-interactive-tutorial | 9-chapter course plus appendix (chaining, tool use, retrieval) | Core prompt structure: clear/direct, roles, separate data from instructions, output format, step-by-step thinking, few-shot, avoiding hallucination | The prompt library templates; your 10 recurring prompts |
| 2 | skills | Anthropic's official Agent Skills (SKILL.md folders), plus spec and template. Includes skill-creator, claude-api, mcp-builder, doc/xlsx/pptx/pdf skills | Turn recurring prompts into skills that load only when needed (saves tokens). skill-creator to build and test them | Turning the top prompts into reusable skills |
| 3 | claude-code-playground | Anthropic DevRel's real Claude Code setups: hooks, CLAUDE.md examples, settings, workflows, launch demos. Self-described as "what we did", not best-practice canon | CLAUDE.md and settings patterns, hooks, workflow commentary | CLAUDE_CONTEXT.md template; per-project settings |
| 4 | claude-plugins-official | Anthropic's own plugins marketplace (43 plugins, 14 external). Includes code-review, feature-dev, claude-md-management, hookify, plugin-dev, ralph-loop, session-report | Ready-made workflows to install instead of writing your own prompts; session-report may help with cost tracking | Day-to-day coding projects |
| 5 | claude-quickstarts | Working example apps: agents, customer-support agent, computer use, browser use, autonomous coding, managed agents, PR-review crew | Reference architectures and patterns for building agent projects | When you build an app on the Claude API |
| 6 | knowledge-work-plugins | Role-based plugins (sales, legal, finance, marketing, product, productivity...) for Cowork and Claude Code | Examples of how to package role context, commands and connectors | Non-coding professional work |
| 7 | launch-your-agent | Skill that interviews you, scopes a v0, launches a Claude Managed Agent, grades and iterates. Notes it is token-heavy by design | The interview, scope, grade, iterate loop; a model for the "scope the project first" kickoff prompt | Only if you build a Managed Agent |

## Caveats
- The tutorial uses Claude 3 Haiku and older model names; the technique is still valid, the model advice is dated. Mark that in the tracker.
- playground says outright it is not best-practice canon and entries may break.
- Several repos say they are reference or unmaintained. Track repo update dates before relying on them.

- All 7 repos you listed exist under github.com/anthropics.

## Next
Use this to decide what goes in the prompt library's "technique" column, then rebuild the 10 prompts (needs your list, see thread).
