# Higgsfield CLI

**Status:** official (Higgsfield's own command-line tool, github.com/higgsfield-ai/cli, MIT, about 700 stars, updated 2026-10-22). Browser sign-in, no key.
**Command:** `higgsfield`
**Verified:** the CLI README (install, `higgsfield auth login`, `higgsfield account` commands) and higgsfield-ai/skills `INSTALL_FOR_AGENTS.md` (verify with `higgsfield account status`), read 2026-11-04. npm package `@higgsfield/cli` exists (version 1.2.2 on 2026-11-04, still published on 2026-11-25).

## What it does
The Higgsfield skills drive this tool. It runs generations, trains Soul characters, builds brand kits and websites, and checks your credit balance.

## What you need
- A Higgsfield account with credits.
- Mac: Homebrew or Node.js. Windows: Node.js (`node --version`; missing: `winget install OpenJS.NodeJS.LTS`, then restart Claude Code).

## Connect
Already installed? `node scripts/scoreboard.mjs cli` shows it. Skip to sign-in.

Install with the first line that fits (all from Higgsfield's README):
- Mac with Homebrew: `brew install higgsfield-ai/tap/higgsfield`
- Mac without Homebrew, or Windows: `npm install -g @higgsfield/cli`
- Do NOT use the `curl ... | sh` installer here: it asks for a sudo password, and you never run sudo.

Check: `higgsfield version` prints a version. Windows says "command not found" right after installing: the user fully quits and reopens Claude Code, then "set this up" again.

Sign in (opens their browser, they approve, the command finishes):
```bash
higgsfield auth login
```
If it times out before they finish, just run it again.

## Verify (read-only)
```bash
higgsfield account status
```
It prints their account, plan and credits. That means it works. Never test with a generation: that spends credits.

## Good to know
- `higgsfield account` on its own only prints help. The real check is `higgsfield account status`.
- "Session expired" or "Not authenticated": tokens are short-lived, run `higgsfield auth login` again.
- Update later: `brew upgrade higgsfield` or `npm install -g @higgsfield/cli@latest`.

## Remove
`brew uninstall higgsfield` or `npm uninstall -g @higgsfield/cli`. Sign out first if you like: `higgsfield auth logout`.
