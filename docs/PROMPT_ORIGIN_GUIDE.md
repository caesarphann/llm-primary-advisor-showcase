# Recording a prompt's origin and checking it

Every prompt in `prompts.json` has two blocks.

## `origin`
- `type: "user"`: you wrote it. `sources` can be empty. Use `inspired_by` to link anything that influenced it.
- `type: "external"`: based on a webpage, link or repo. It **must** have at least one entry in `sources`:
  - webpage: `kind: "webpage"`, `url`, `title`, `checked_on` (date)
  - repo: `kind: "repo"`, `url`, `repo` (owner/name), `path` (folder or file), `ref` (branch, tag or commit), `checked_on`
  - `content_matches_prompt`: `yes`, `partly` or `not checked`. Be honest; `not checked` is fine.

## `verification`
- `status`: `unverified` (default), `verified` (you opened the sources and the prompt still matches), `outdated` (source changed or prompt is wrong).
- `last_verified`: date of the last check, or null.
- `claims`: optional list of `{claim, url, status}` for assumptions behind the prompt (for example "the tutorial uses Claude 3 Haiku").

## How to fact-check and adopt a better alternative
1. In the tracker, filter **Verified = unverified** and open a row.
2. Click each source link. Ask: does the source still say this? Is it newer or better?
3. If it matches: set `status: "verified"` and today's date.
4. If a better approach exists: bump `version`, move the old text into a new archived entry (`status: "archived"`, `archive_reason`), and set the old one to `outdated`. Do not delete.
5. Run `python3 scripts/validate.py`, commit, push.

New prompts from Claude should arrive with origin and sources filled in; if a source cannot be found, it must say `unverified`, not guess.
