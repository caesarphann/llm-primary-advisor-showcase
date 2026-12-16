# Recovery and backup routine

## Setup once (about 15 minutes)
1. Turn on **2-step verification** (2FA: a second proof of identity, like a code from an authenticator app) for GitHub and claude.ai. GitHub: Settings > Password and authentication.
2. Download the GitHub **recovery codes** (one-time codes for when you lose your phone). Save them in your password manager. Never put them in this repo.
3. Confirm this repo is **Private**: GitHub > repo > Settings > General > Danger Zone shows "Change visibility" with Private.

## Monthly export (first of the month, 10 minutes)
1. In the tracker, confirm `prompts.json` is current (the header shows the updated date).
2. Copy the latest `prompts.json`, `projects.json`, `repos.json`, `reminders.json`, `codes.json`, `sessions.json`, `chat_only_handoffs.json` and any new `contexts/*.md` into your local clone of this repo (ask Claude in the project: "export the vault files").
3. In a terminal inside the clone: `python3 scripts/validate.py` and expect `OK`.
4. `git add -A`, then `git commit -m "Monthly export YYYY-MM"`, then `git push`.
5. Open the repo on github.com and check the commit date is today.

## Rebuild the tracker on a new device
1. Sign in to your password manager, then GitHub.
2. Install git and Python 3. Clone: `git clone <your private repo URL>` and `cd` into it.
3. Run `python3 -m http.server 8000` in the repo folder.
4. Open `http://localhost:8000/tracker/index.html`. You should see all 25 prompts with Origin and Verified columns, and the Reminders tab filled from `reminders.json` and the Codes tab from `codes.json`.
5. To put it back in Claude: ask Claude in the project to "republish the tracker from the vault", attaching `tracker/index.html` and the JSON files.

## Test the backup (twice a year)
Do the rebuild steps in a fresh folder. If the prompt count matches, the backup works.
