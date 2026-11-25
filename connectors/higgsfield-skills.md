# Higgsfield skills

**Status:** official (built and maintained by the Higgsfield team, github.com/higgsfield-ai/skills, MIT, about 1.9k stars, updated 2026-10-27). This kit installs them **from Higgsfield's own source**. It does not ship a copy, so you always get their latest version.
**Plugin:** marketplace `higgsfield-ai/skills`, plugin `higgsfield@higgsfield`
**Verified:** that repo's README, `INSTALL.md`, `INSTALL_FOR_AGENTS.md` and `.claude-plugin/marketplace.json` (marketplace `higgsfield`, plugin `higgsfield`), read 2026-11-04. Note: the skills come from `higgsfield-ai/skills`. The `higgsfield-ai/cli` repo is the command-line tool only.

## What you get
| Skill | What it does |
|---|---|
| higgsfield-generate | Images, video, 3D and audio across 30+ models, Marketing Studio ads, Virality Predictor |
| higgsfield-soul-id | Train a face-faithful Soul character, reuse it in generations |
| higgsfield-product-photoshoot | Brand product images in 10 modes (studio, lifestyle, ad packs, try-on...) |
| higgsfield-brandkit | A full visual identity: palette, logos, typography, mockups, brandbook |
| higgsfield-marketplace-cards | Marketplace listing images and A+ style modules |
| higgsfield-video-explainer | Narrated explainer videos (now also `higgsfield-faceless-video`) |
| higgsfield-websites | Build and deploy websites, web apps and browser games |
| higgsfield-youtube-thumbnail | YouTube thumbnails and vertical covers |

Higgsfield adds skills over time; the install always brings whatever is current.

## What you need
- The Higgsfield CLI installed and signed in first (`higgsfield-cli.md`).
- `higgsfield-websites` also needs git and bun; `higgsfield-brandkit` checks for its own extra tools and asks before installing anything (Higgsfield's INSTALL.md).

## Connect
Already there? `node scripts/scoreboard.mjs skills` counts them whether they came as a plugin or from `npx skills add higgsfield-ai/skills`. If it says connected, skip this: installing both ways gives duplicate skills.

1. `node scripts/register.mjs skills` (runs `claude plugin marketplace add higgsfield-ai/skills` then `claude plugin install higgsfield@higgsfield`, Higgsfield's own Claude Code steps).
2. Restart Claude Code (batch with other restarts).
3. With the plugin, the skills are called `/higgsfield:higgsfield-generate` and so on.

If the plugin install is not available (no `claude` command), Higgsfield's fallback is `npx skills add higgsfield-ai/skills` (needs Node.js). It may ask which agent to install for: pick Claude Code.

## Verify (read-only)
`node scripts/scoreboard.mjs skills` shows 8 of 8. After the restart the skills appear in the command list. Then ask a question that uses no credits: "Using the Higgsfield skills, how much would one 5-second Seedance 2.5 clip cost?" (that runs `higgsfield generate cost`, which only quotes).

## Try these
- "Make a product photoshoot of this water bottle, lifestyle mode." (Claude quotes the credits and waits for your yes.)
- "Build me a brand kit for a cozy mountain cabin rental."
- "Make a YouTube thumbnail for my video about passive income from Airbnb."

## Update
`claude plugin marketplace update higgsfield` then `claude plugin update higgsfield@higgsfield`, or re-run `npx skills add higgsfield-ai/skills` if that is how they were installed.

## Remove
`node scripts/register.mjs skills --remove` (plugin), or delete the `higgsfield-*` folders from `~/.agents/skills` and `~/.claude/skills` if they came from `npx skills`.
