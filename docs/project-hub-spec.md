# Project hub spec (v1.0)

Goal: anyone new, including you in six months, understands the project in minutes and can resume it.

## Source of truth (in each project's repo)
Your two repos already use a strong continuity system, so the hub reuses it instead of adding a new log:
- `CLAUDE.md`: how to work in the repo, rules and session protocol (plays the role of CLAUDE_CONTEXT.md).
- `STATE.md`: overwritten at each milestone: objective, recently modified files, blockers, constraints, exact next step.
- `DECISIONS.md`: append-only, numbered decisions (date, decision, why, rule), with OVERTURNS entries.
- `hub.json`: structured data the hub page reads (overview, metrics, flow, timeline, asks). Generated from the files above and git history.
New projects copy this three-file pattern. `PROJECT_LOG.md` below is only for projects that do not have it.

The hub page is always rebuildable from these files. Nothing lives only in the visual.

## Hub page tabs
1. **Overview:** objective, scope, key metrics, business logic, status, next 3 actions, links.
2. **Timeline:** table, newest first. Columns: date, type (decision, change, new ask, bug, milestone), what changed, why, link to PR or thread. Filterable.
3. **Flow:** diagram of how the system works with a bullet summary per box. A second diagram shows how it changed over time.
4. **Decisions and asks:** what, alternatives considered, why, status, owner, timeline. New asks sit here until done.
5. **Handoff:** open tasks, risks, assumptions, exact steps to resume, who or what to ask.

## Rules
- Update on every thread resolve: append a log entry, then refresh `hub.json` and the page.
- Small tweaks (cosmetic) go in the current thread's entry as a sub-bullet, not their own thread.
- Private by default. Never published to a portfolio.
- Each entry uses stable IDs (D-001 for decisions, A-001 for asks) so links survive edits.
- Archive, never delete: superseded decisions are marked "superseded by D-0xx".

## PROJECT_LOG.md entry template (only for projects without STATE.md and DECISIONS.md)
```
## 2026-12-12 · [thread title] · type: change
- Goal: ...
- What changed: ...
- Why (decision D-0xx): ...
- Alternatives rejected: ...
- Impact on metrics or scope: ...
- Links: PR, thread
- Follow-ups / new asks (A-0xx): ...
```
