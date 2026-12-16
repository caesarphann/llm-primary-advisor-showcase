# LLM Advisor: prompt library, launch codes and skills

A personal system for getting more out of LLMs: a versioned prompt library, launch codes that load saved advisor skills, a reference-repo map, and an interactive tracker. Built and maintained with Claude.

**Never commit secrets** (passwords, API keys, tokens, recovery codes, `.env` files). A secret only belongs in a password manager.

## What is in here
| Path | What it is |
|---|---|
| `prompts.json` | Source of truth for all prompts. Each has an origin, source links and a verification status |
| `projects.json` | Registry of your projects and how they depend on each other |
| `reminders.json` | Reminders, long-term goals and fixes shown on the tracker's Reminders tab |
| `codes.json` | Launch codes (ALPHA-NN): saved advisor configurations shown on the Codes tab |
| `sessions.json`, `chat_only_handoffs.json` | Session list and chat-only handoffs shown on their tracker tabs |
| `repos.json` | The 7 reference repos, ranked, with links |
| `contexts/` | Fallback copy of each project's `CLAUDE_CONTEXT.md`. The real one should live in that project's own code repo; `projects.json` fields `repo` and `context_file` point to it (null until set) |
| `tracker/index.html` | The interactive tracker. It reads the JSON files above, so it can always be rebuilt |
| `scripts/validate.py` | Checks the JSON before you commit |
| `docs/` | Recovery steps, standing instructions, how to record a prompt's origin, kickoff prompt, hub spec, project instructions, repo map |

**Not backed up on purpose:** chat/session history and project logs.

## Key terms
- **Repo (repository):** a folder tracked by git, hosted on GitHub.
- **Commit:** a saved snapshot with a message. **Push:** upload commits to GitHub.
- **Source of truth:** the one file that wins if copies disagree (`prompts.json`).

See `docs/RECOVERY.md` to restore and `docs/PROMPT_ORIGIN_GUIDE.md` to add or fact-check prompts.
