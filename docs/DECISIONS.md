# DECISIONS.md: LLM Best Practices, Prompt Engineering (append-only)

## 2026-12-12 09:47-12:55 PT · Session 1: Build a reusable prompt library and tracker

### #1 Turn reusable prompts into skills; keep short rules as instructions
- 2026-12-12 · Saved project-kickoff, project-advisor and session-handoff; adopt Anthropic's discernment-nudge; keep P06 to P10 as plain prompts or project instructions.
- Why: a skill costs about 60 to 100 tokens until used, versus pasting the full prompt every session.
- Rule: promote a prompt to a skill once it is reused about 3 times or is long and procedural.

### #2 Tracker is a private interactive page fed by JSON files
- 2026-12-12 · Interactive tracker artifact reads prompts.json, projects.json, repos.json, reminders.json, codes.json.
- Why: CP wanted something interactive, private, and not in the portfolio.
- Rule: JSON is the source of truth; the page is rebuilt from it. Never link the tracker from the portfolio site.

### #3 Reuse the repos' CLAUDE.md, STATE.md, DECISIONS.md instead of PROJECT_LOG.md
- 2026-12-12 · The project hub is built from those three files.
- Why: both of CP's repos already use them well. A new log would duplicate them.
- Rule: new projects copy this three-file pattern. PROJECT_LOG.md only for projects without it.

### #4 A private GitHub repo `llm-primary-advisor` is the future source of truth and backup
- 2026-12-12 · The vault thread owns the files; CP creates the empty repo.
- Why: other projects and new devices can reach it; the artifact alone is a single copy.
- Rule: until the repo exists, the tracker artifact is authoritative. Do not start a second vault.

### #5 Launch codes: alpha1, alpha2, alpha3; variants alpha1a, alpha1b
- 2026-12-12 · OVERTURNS the first proposal (ALPHA-01 zero-padded). alpha1 = project-kickoff, alpha2 = project-advisor, alpha3 = session-handoff.
- Why: CP preferred simpler codes. Padded and spaced spellings are still accepted.
- Rule: the code stays stable; changes go in a separate version field. Never reuse a retired code.

### #6 Banner and clarification rule on every advisor skill
- 2026-12-12 · Each reply starts with `▶ Primary advisor active: <skill> (<code>)`. If the code, project, goal or outcome is unclear, the skill says what it understood and stops to ask.
- Why: CP needs to see that it fired and to catch typos.
- Rule: skills never invent what a variant means.

### #7 Skill updates go as full SKILL.md rewrites
- 2026-12-12 · Edit-style proposals failed with a base-text mismatch; full rewrites worked. A rate limit blocks bursts, so retry once after about 30 minutes.
- Rule: do not send skill proposals from two threads at once.

### #8 Reminders use kanban statuses and never delete
- 2026-12-12 · Backlog, To Do, In Progress, Blocked, Done. Done is an archive view.
- Why: requested kanban terminology and an archive.
- Rule: status changes are edits to reminders.json, made by Claude when CP says a step is done.

### #9 Every record carries a Pacific timestamp to the minute
- 2026-12-12 · created_at and last_changed_at on prompts, projects, repos, codes; added_at and status_changed_at on reminders; a time on changelog entries.
- Why: CP wants to know when each part was created.
- Rule: times come from when the change was made; treat as accurate to about a minute.

### #10 Default to the latest Sonnet; flag when Opus is needed
- 2026-12-12 · Project default model set to Sonnet 5.5.
- Rule: Opus only with a stated reason.

### #11 Chat-only projects stay unconnected for now
- 2026-12-12 · Vibe coding and Interview questions are not wired to the advisor.
- Why: CP said they are less structured and one-time.

### #12 Do not install webapp-testing from here
- 2026-12-12 · It needs scripts, which skills proposals cannot carry. claude-api and skill-creator were already available.
- Rule: install webapp-testing with Claude Code on CP's computer when browser checks are needed.

## 2026-12-12 16:10 PT · Advisor review thread

### #13 Skill methodology: one skill per process family; variants are short sections
- 2026-12-12 · Variants live as short sections inside the family skill (about 3 max). Split a variant into its own skill when its purpose or trigger differs, or its section outgrows the base.
- Why: keeps always-on cost small, avoids rewriting risky skills, avoids one bloated file.
- Rule: codes.json is the map (code, skill, variant_of, version). The repo keeps skills/<name>/SKILL.md as master copy plus changelog lines.

### #14 alpha1a = separate skill quick-task (variant_of alpha1)
- 2026-12-12 · Quick search or add. Steps: understood line, one question max, registry glance, do it on Sonnet with sources, two-line close. Escalates to alpha1/alpha2 for production, money, deletion, outside sends, over 3 steps, or multi-project.
- Why: purpose differs from kickoff; a separate small skill cannot start the interview; avoids rewriting project-kickoff (see #7).
- Rule: shared rules (banner, clarify, Sonnet default, source honesty) are copied from project-kickoff v1.0; update both together. Status: proposed, not yet saved or tested.

### #15 Codes: alpha1a = full process (alpha1 is an alias), alpha1b = quick-task
- 2026-12-15 · OVERTURNS #14's code (quick-task was alpha1a). CP wants 1a = full advisor/kickoff process, 1b = quick launch.
- Why: clearer pairing; plain alpha1 keeps working as an alias so existing habits and preference text do not break.
- Rule: alpha1a was only used in tests (12-12 to 12-15), so it is treated as renamed, not retired. Status: skill rewrites proposed, not yet saved or tested. The earlier project-kickoff rewrite (alpha1a -> quick-task) is superseded.
