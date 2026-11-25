# Solnest Higgsfield model catalog (bundled skill)

**Status:** made by Solnest AI, bundled in this kit at `skills/solnest-higgsfield-catalog/`. No key, no account of its own.
**Installs to:** `~/.claude/skills/solnest-higgsfield-catalog` (Windows: `%USERPROFILE%\.claude\skills\solnest-higgsfield-catalog`)

## What it does
Higgsfield's own `higgsfield-generate` skill documents the everyday image and video models but leaves out whole families. This skill carries the complete model list (124 models when it was generated on 2026-11-25): 3D, upscaling, background removal, outpaint, text-to-speech, transcription and OCR, each with its exact `job_type` and required settings. With it installed, Claude stops saying "Higgsfield can't do 3D" when it can.

It lives in `~/.claude/skills`, not `~/.agents/skills`, on purpose: `npx skills add higgsfield-ai/skills` replaces `~/.agents/skills` wholesale and would wipe it.

## What you need
- The Higgsfield CLI (only to refresh the list, not to use it).

## Connect
Already there? `node scripts/scoreboard.mjs catalog` shows it. Skip it.

```bash
node scripts/install-catalog.mjs
```
Then restart Claude Code (batch with other restarts).

## Verify (read-only)
`node scripts/scoreboard.mjs catalog` shows 1 of 1. After the restart, ask: "Can Higgsfield turn a photo into a 3D model? Which job_type?" It should answer from the catalog (for example `meshy_v7_image_to_3d`) without running anything.

## Refresh the model list (free, read-only)
New Higgsfield models come out often. To rebuild the list from Higgsfield's live model API (no credits spent):
```bash
"$HOME/solnest/higgsfield-kit/bin/py" "$HOME/.claude/skills/solnest-higgsfield-catalog/scripts/build_catalog.py"
```
The same line works on Mac and in Windows Git Bash. Needs the CLI signed in. A list you refreshed yourself is kept when the kit updates, as long as it is newer than the one the kit ships.

## Update or remove
- Updates are automatic. When the kit updates itself, it copies the new version of this skill over the installed one. Nothing to run.
- Put the kit's copy back by force (this replaces a model list you refreshed yourself): `node scripts/install-catalog.mjs --update` (keeps a backup of the old copy in `~/.claude/skills-backups`).
- Remove: `node scripts/install-catalog.mjs --remove` (also keeps a backup).
