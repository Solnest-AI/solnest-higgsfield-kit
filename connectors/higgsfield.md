# Higgsfield

**Status:** official (Higgsfield's own remote MCP server). Browser sign-in, no key.
**Server name / URL:** `higgsfield` / `https://mcp.higgsfield.ai/mcp`
**Verified:** higgsfield.ai help center article "How do I connect Higgsfield to Claude, ChatGPT, or another AI agent?" and higgsfield.ai/blog/unlimited-mcp (both give `https://mcp.higgsfield.ai/mcp`, read 2026-11-04). Endpoint answered 401 with OAuth metadata on 2026-11-04.

## What it lets Claude do
Generate images, video clips, audio and 3D straight from the chat: Nano Banana, GPT Image, Seedance, Kling, Veo and the rest of Higgsfield's lineup, plus upscaling, background removal, Soul characters and Marketing Studio ads. This is what the cinematic-director, real-estate-pics-to-video and content-studio skills generate with.

## What you need
- A Higgsfield account with credits (higgsfield.ai). Every generation spends credits. Checking your balance does not.

## Connect
Already connected? The scoreboard shows it as `claude.ai Higgsfield` or `higgsfield`. Skip it.

Follow `_how-sign-in-works.md` with name `higgsfield` and URL `https://mcp.higgsfield.ai/mcp`. Sign in with the Higgsfield account that holds your credits.

## Verify (read-only)
Ask: "What's my Higgsfield credit balance?" A number back means it works. Do not generate anything to test it: that spends credits.

## Try these
- "How many Higgsfield credits do I have, and what would one 5-second Seedance clip cost?"
- "Make a photo of a sunlit modern cabin in the mountains, 16:9." (Claude tells you the cost and waits for your yes.)
- "Turn this listing photo into a slow 5-second push-in video." (Claude confirms first.)

## Good to know
- Generation costs credits. Claude always says the cost and asks before it generates.
- The connector and the CLI are two doors into the same Higgsfield account and the same credits. The connector works in any chat; the CLI is what Higgsfield's skills run on. This kit sets up both.

## Remove
Path A: + > Connectors > Manage connectors > remove. Path B: `node scripts/register.mjs higgsfield --remove`. To cut access completely, also sign out of connected apps in your Higgsfield account.
