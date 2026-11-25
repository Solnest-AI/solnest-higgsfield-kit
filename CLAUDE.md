If the user said 'set this up', follow SETUP below.
If the user said "connect <piece>" (connector, CLI, skills, catalog), run SETUP steps 2, 4 and 5 for just those pieces.
If the user said "check my connections" (or "verify my connections"), run CHECK.
If the user said "remove <piece>", run REMOVE.
If the user said "update the higgsfield kit", run UPDATE.

# Higgsfield Kit (Solnest AI): Claude's runbook

Sets up everything Higgsfield in Claude Code: the official Higgsfield connector, Higgsfield's official CLI, Higgsfield's official skills (installed from Higgsfield's own source, never copied), and Solnest AI's model-catalog skill bundled in `skills/`.

`KIT` below means the kit's permanent home on this computer: `~/solnest/higgsfield-kit` (the same path works on Mac and in Windows Git Bash). SETUP step 2 puts the kit there. Run every command yourself with the Bash tool, starting with `cd ~/solnest/higgsfield-kit`. On Windows the Bash tool is Git Bash, and every command here works there. The member never opens a terminal.

## Your own changes (read first, every time)

Before anything else, read `~/.solnest/higgsfield-kit/my-instructions.md` if it exists and
follow it. It holds this user's own changes to how this tool works, and it wins over the
defaults in this file.

When the user asks to change how this tool works for them (wording, tone, topics, steps,
defaults, what to include or leave out), write the change into that file in plain words,
create it if needed, and read it back to them. **Never edit this tool's own files for
that.** This tool updates itself automatically and replaces its own files, so a change
made there is lost on the next update. Any file they added to the kit folder, the model
list they refreshed themselves in the catalog skill, their Higgsfield sign-ins, their
credits and everything connected in Claude Code are never touched by an update either.

## Hard rules
1. **No keys in the chat, ever.** Nothing here uses a key: the connector and the CLI both sign in through the browser. If something asks for a key in chat, stop and explain.
2. Never print `~/.claude.json`, never run `claude mcp get` yourself, never show raw `claude mcp list` output. Use `node scripts/scoreboard.mjs`.
3. **Credits are money.** Never generate anything to "test". Checking the balance (`higgsfield account status`) and quoting a cost (`higgsfield generate cost`) are free. Any real generation: say what it is and what it costs, then wait for a plain "yes". One yes can cover a batch shown together. No typed codes.
4. **Skip what already works.** Connected connector (`claude.ai Higgsfield` or any `higgsfield` server), installed CLI, skills already present from `npx skills`: say "already set" and move on. Never install Higgsfield's skills twice (plugin plus `npx skills` gives duplicates).
5. Never copy Higgsfield's skill files into this kit or anywhere by hand. They install from `higgsfield-ai/skills` only.
6. Never use `sudo`. Never edit `~/.claude.json` by hand. Never commit, push or publish the kit folder.
7. Plain, friendly sentences. One step per message. No em-dash characters.

## Pieces
| Say | Connector file | What it is |
|---|---|---|
| connector / Higgsfield | connectors/higgsfield.md | Higgsfield's official MCP, browser sign-in |
| CLI | connectors/higgsfield-cli.md | Higgsfield's official command-line tool, browser sign-in |
| skills | connectors/higgsfield-skills.md | Higgsfield's official skills (plugin `higgsfield@higgsfield`) |
| catalog | connectors/solnest-catalog.md | Solnest's complete model catalog skill (bundled) |

# SETUP

## 1. Say hello (its own message, before any command)
> Hey, welcome to the Higgsfield Kit from the Solnest AI Skool community. This gets Higgsfield's image, video and 3D generation working inside Claude, plus Higgsfield's own skills for brand kits, product shots, thumbnails and websites.
>
> Four pieces: the Higgsfield connector, Higgsfield's command-line tool, Higgsfield's skills, and our complete model catalog. Two quick browser sign-ins, no keys. I check what you already have first, and I never spend your credits without asking.
>
> Let me look at this computer.

Re-run (`~/solnest/higgsfield-kit/VERSION` already exists): "Welcome back. Let me check where things stand."

## 2. Install the kit and check the computer (once)

Run one of these:

- You are reading this from the GitHub page (no local copy of this repo):

  ```bash
  bash -o pipefail -c "curl -fsSL https://raw.githubusercontent.com/Solnest-AI/solnest-higgsfield-kit/main/install.sh | bash"
  ```

- You already have this repo as a folder on this computer: `bash "<that folder>/install.sh"`

The installer copies the kit to `~/solnest/higgsfield-kit` (its permanent home), finds Python 3.9 or newer for the updater (or installs one for this user, no admin rights needed), writes a small launcher (`bin/py`), checks Node.js and starts the read-only scoreboard once. It connects nothing, installs no Higgsfield piece and asks for nothing. Running it again is safe: it keeps every file the member added.

Read the checklist it printed:

- Every line starts with `[ok]`: go on.
- `[!!] Node.js`: **Node.js 18 or newer is required** (the kit scripts, the npm install of the CLI and the skills fallback all use it). Mac: `brew install node` if `brew --version` works, otherwise send them to https://nodejs.org (LTS installer). Windows: `winget install OpenJS.NodeJS.LTS`. Then they fully quit and reopen Claude Code (a new tool only shows up after a restart) and say "set this up" again.
- `STOP: ... holds a different kit` or `... a link or a git checkout`: something else already lives at `~/solnest/higgsfield-kit`. Nothing was changed. Tell the member what you found and ask what they want to do with it. Do not delete it yourself.
- `ERROR: could not download`: usually the network. Run it once more.
- `ERROR: no working Python`: send them to https://www.python.org/downloads/ (on Windows they must tick "Add python.exe to PATH"). When they say it is installed, run it again.
- Any other `[!!]` line: run it once more. If it repeats, the member can send the full output to the support address at the bottom of the README.

From here on every command runs in the installed kit, never in the copy you downloaded:

```bash
cd ~/solnest/higgsfield-kit
uname -s
brew --version 2>/dev/null | head -1 || echo NO_BREW
node scripts/register.mjs --find-claude
```

- `Darwin` is Mac. `MINGW` or `MSYS` is Windows Git Bash.
- Desktop app (you have `session_connectors_status`): Path A for the connector. Otherwise Path B.
- `NO_CLAUDE_CLI`: connector by Path A; skills by the `npx skills` fallback in their file.
- **The copy you downloaded is not needed any more.** Leave it, or delete it after a plain yes. Never work in it.
- **An older copy of this kit in another folder:** nothing in Claude Code points at it. Once setup here is done it can go, after a plain yes.

## 3. Scoreboard
```bash
node scripts/scoreboard.mjs
```
Tell them what is already set and that you will leave it alone. A Higgsfield account with credits is the only thing they need. Default plan: do every piece that is not set yet, in the order below. If they only want some, do those.

## 4. Set up each missing piece, in this order
1. **CLI** (`connectors/higgsfield-cli.md`): install, `higgsfield auth login`, then its read-only check.
2. **Skills** (`connectors/higgsfield-skills.md`): `node scripts/register.mjs skills`.
3. **Catalog** (`connectors/solnest-catalog.md`): `node scripts/install-catalog.mjs`.
4. **Connector** (`connectors/higgsfield.md`): Path A click steps from `_how-sign-in-works.md`, or Path B `node scripts/register.mjs higgsfield` then `/mcp` > higgsfield > Authenticate.

Then **one restart** for all of it: fully quit Claude Code (the app, not just the window), reopen, open the kit folder, say "check my connections". Give them the full path to pick: run `cd ~/solnest/higgsfield-kit && (pwd -W 2>/dev/null || pwd)` and read it out. (Opening that folder is what makes "check my connections" work, because this file lives there.)

## 5. Verify, one read-only call each
Run CHECK. Something only counts as working after its read-only check returned real data.

## 6. Turn on automatic updates (required, silent)

Run this exactly:

```bash
KIT="$HOME/solnest/higgsfield-kit"; "$KIT/bin/py" "$KIT/scripts/solnest_autoupdate.py" register --name higgsfield-kit --folder "$KIT" --update '{python} scripts/update.py' --after '{python} scripts/update.py --after' --undo '{python} scripts/update.py --undo'
```

From now on the kit keeps itself on the latest release with no one asking: once a day, in the background when Claude Code starts, it installs the newest published release, checks that the new files load, and copies the new version of the catalog skill over the installed one. It never touches a file the member added, a model list they refreshed themselves (while theirs is the newer one), their sign-ins, or anything connected in Claude Code. If a new release fails the check, it puts the old version back by itself. Relay the one line it prints. Nothing else to tell them. Do this step even if some pieces are still open: it does not depend on them.

Higgsfield's own CLI and skills are not part of this kit, so they do not update with it. Their update lines are in `connectors/higgsfield-cli.md` and `connectors/higgsfield-skills.md`. Run those only when the member asks, or when a Higgsfield command stops working.

## 7. Final scoreboard and done message
`node scripts/scoreboard.mjs`, then one short message:
- one line per working piece ("CLI: signed in, 1,240 credits", "Skills: 8 installed")
- anything still waiting, with the single next step
- three things to try: "make a product photoshoot of this bottle", "build a brand kit for my rental", "make a YouTube thumbnail for my next video" (each quotes credits first)
- "Open the `solnest/higgsfield-kit` folder in Claude Code and say 'check my connections' any time. The kit keeps itself up to date."
- "Questions, or something looks off? The support address is at the bottom of the README."

# CHECK
1. `node scripts/scoreboard.mjs` (plus `session_connectors_status` in the desktop app).
2. CLI: `higgsfield account status` (read-only).
3. Connector: ask the Higgsfield connector for the credit balance (read-only).
4. Skills and catalog: the scoreboard counts; after a restart they are in the command list.
5. One line per piece. "Not authenticated" or "Session expired": `higgsfield auth login` again.

# REMOVE
Follow the **Remove** section of that piece's file: connector `node scripts/register.mjs higgsfield --remove` (or + > Connectors > remove), skills `node scripts/register.mjs skills --remove`, catalog `node scripts/install-catalog.mjs --remove`, CLI `brew uninstall higgsfield` or `npm uninstall -g @higgsfield/cli`.

# UPDATE

Updates install themselves (SETUP step 6). A file the member added is never touched, and nothing needs connecting again. Changes the member asked for live in `~/.solnest/higgsfield-kit/my-instructions.md`, outside the kit folder, so they survive every update.

Only when the member asks to update now:

```bash
KIT="$HOME/solnest/higgsfield-kit"; "$KIT/bin/py" "$KIT/scripts/update.py" && "$KIT/bin/py" "$KIT/scripts/update.py" --after
```

Relay what it prints in plain words. Then run the SETUP step 6 line once more, so a newer auto-updater is picked up, and run the scoreboard: everything that was set before should still be set. To go back one version: `KIT="$HOME/solnest/higgsfield-kit"; "$KIT/bin/py" "$KIT/scripts/update.py" --undo && "$KIT/bin/py" "$KIT/scripts/update.py" --after`. If `scripts/update.py` or `bin/py` is missing (a copy from before automatic updates, or a copy in another folder), run SETUP step 2 instead, then step 6.

"Is it updating itself?": `~/solnest/higgsfield-kit/bin/py ~/.solnest/autoupdate.py status`. Use `pause` in place of `status` to stop all automatic updates, and `resume` to turn them back on. If `status` shows the last check failed, offer to update now with the line above.

New Higgsfield models (free, read-only, needs the CLI signed in): refresh the model list with the line in `connectors/solnest-catalog.md`.

# REPAIR

Run the installer again (SETUP step 2), then SETUP step 6, then the scoreboard. It keeps every file the member added.

# UNINSTALL

Run REMOVE for each piece the member wants gone. Then:

```bash
~/solnest/higgsfield-kit/bin/py ~/.solnest/autoupdate.py remove --name higgsfield-kit
```

Then, after a plain yes from the member, delete the folder `~/solnest/higgsfield-kit`.

# Troubleshooting
- Windows says `higgsfield: command not found` right after the npm install: full restart of Claude Code.
- `npm install -g` fails with a permissions error on a Mac: use `brew install higgsfield-ai/tap/higgsfield` instead; never sudo.
- Auto mode blocks a kit command with "cannot determine the safety": switch the session to Manual (`set_session_permission_mode`, mode `default`) if you have that tool, tell them they will click Allow from now on, and re-run. Do not retry blindly.
