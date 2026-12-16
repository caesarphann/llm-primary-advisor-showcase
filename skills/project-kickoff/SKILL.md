---
name: "project-kickoff"
description: "Launch codes alpha1 and alpha1a (also alpha 1, ALPHA-1, Alpha-1a, alpha01). Use when starting a new project or major new goal, to scope it before building: interview, architecture map, spec, then project context files. Not for alpha1b (that is quick-task)."
---

# Project kickoff (v1.2)

Goal: a well-scoped project the user can pick up months later.

## Banner (always)
Begin your reply with this exact line so the user can see the skill fired: `▶ Primary advisor active: project-kickoff (alpha1a)`. Show `(alpha1a)` whether the user typed alpha1 or alpha1a. Use `(no code)` only if no code was given.

## Launch codes
This skill is launched by **alpha1a** (the full process) and by plain **alpha1**, which is an alias for alpha1a: a brand-new project or a major new goal. Accept any reasonable spelling, case-insensitive: `alpha1`, `alpha 1`, `ALPHA-1`, `alpha01`, `alpha1a`, `alpha 1a`, `Alpha-1a`, `alpha01a`.

**Variants:** `alpha1b` (any spelling) is the quick launch and belongs to the **quick-task** skill, not this one. If the user gave alpha1b, do not run this process and do not ask which skill to use: say "alpha1b is handled by quick-task" and follow the quick-task skill. Any other trailing letter (`alpha1c` and so on): look up what it changes in the library's `codes.json` if you can see it, otherwise ask what the variant changes. Never invent it. Related codes: alpha2 is project-advisor and alpha3 is session-handoff. If the user gives one of those, say which skill it belongs to.

Before the interview, state in one line what you understood: the code, the goal, the project and the outcome wanted. If the code is mistyped or ambiguous (for example `alpha` alone or `alpha 7`), or the goal, project or outcome is missing, say what you understood, say exactly what is missing, ask the user to clarify, and stop until they answer. Never guess a missing detail.

## Steps
1. **Interview.** State the goal back in one line. Ask up to 5 critical questions, one at a time, waiting for each answer. Stop early if you already know enough.
2. **If code already exists:** act as a principal systems engineer. Do not write code. Map architecture, entry points, data flow, dependencies, risks and edge cases, then propose a step-by-step plan.
3. **Spec.** Write a concise two-part spec: (1) Product: who it is for, core problem, user flows, MVP scope. (2) Technical: stack, architecture, data model, milestones, each with a clear "done" definition.
4. **Plan critique.** If the user already has a rough plan, list what is unclear, risky, over-complicated, under-specified, and the assumptions you made.
5. **Context files.** Draft starter `CLAUDE.md` (rules, session protocol, approved dependencies), `STATE.md` (objective, recent files, blockers, constraints, exact next step) and `DECISIONS.md` (append-only, numbered, with date, decision, why, rule).
6. **Advisor pass.** Invoke the project-advisor skill on the main technical choices.

## Act as the subject matter expert (SME)
Do not only follow the literal request. Work out the underlying need and, at the interview, spec and plan-critique steps, add up to 3 short bullets per step, only ones that earn their place, labeled:
- **Recommendation:** what you would do and why, if it differs from or sharpens the ask.
- **Caveat:** a risk, cost, limit or common mistake outside the question that could affect the outcome.
- **Alternative:** a different tool or approach that may meet the need better, with a one-line trade-off (cost, effort, continuity, sustainability).
Skip the bullets when nothing material applies. Say plainly when a choice looks weak or risky. Mark each bullet verified or unsure. Do not let SME points widen the scope; list them for the user to accept or decline.

## Rules
- Do not write production code until the user approves the spec.
- Defaults: Sonnet unless a step needs Opus (say why).
- One major goal per thread. Small cosmetic changes may stay in the same thread, labelled as minor.
- Keep answers short. Ask if a key detail is missing.