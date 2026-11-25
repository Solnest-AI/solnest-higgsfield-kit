# Higgsfield Kit, by Solnest AI

Get Higgsfield's image, video, audio and 3D generation working inside Claude Code, plus Higgsfield's own skills for brand kits, product photoshoots, marketplace cards, thumbnails, explainer videos and websites. It also adds a complete list of every Higgsfield model, so Claude knows what is possible.

## What you need

- The Claude Code desktop app (or Claude Code in a terminal), on Mac or Windows, with a paid Claude plan.
- A Higgsfield account with some credits (higgsfield.ai). Every generation spends credits. Claude always tells you the cost and asks first. The kit itself costs nothing.
- Node.js 18 or newer. Claude checks and helps you install it. (Python for the updater is found or installed for you.)

## Set it up in 3 steps

1. **Copy this page's link.**
2. **Paste it into Claude Code and say "set this up".** Claude puts the kit in its own folder on your computer (`solnest/higgsfield-kit` in your home folder), checks what you already have, then sets up the missing pieces. You do two quick browser sign-ins. No keys.
3. **Try your first prompt:** "make a product photoshoot of this water bottle" or "build a brand kit for my cabin rental". Claude quotes the credits and waits for your yes.

Open the `solnest/higgsfield-kit` folder in Claude Code and say **"check my connections"** any time.

## What gets set up

| Piece | Made by | How |
|---|---|---|
| Higgsfield connector | Official (Higgsfield) | Browser sign-in |
| Higgsfield CLI | Official (Higgsfield) | Installed from Higgsfield's own source, browser sign-in |
| Higgsfield skills | Official (the Higgsfield team) | Installed straight from Higgsfield's repo, so you always get their latest. Not copied into this kit. |
| Complete model catalog | Solnest AI (included in this kit) | Copied into your Claude skills folder. Lists every Higgsfield model, including 3D, upscaling, background removal and voice, so Claude knows what's possible. |

## Good to know

- **Updates install themselves.** Once a day, when Claude Code starts, the kit quietly moves to the newest release. You never have to ask.
- **An update never wipes your own things.** Your sign-ins, your connections, a model list you refreshed yourself, and any change you asked Claude to make to how this kit works stay exactly as they are.
- **Want it to work differently?** Just tell Claude ("always quote credits in dollars too"). It remembers.

## Safe by default

- **No keys anywhere.** Both sign-ins happen in your browser.
- **Your credits are safe.** Claude checks your balance and quotes costs for free. It never generates anything without your plain "yes".
- **Skips what you already have.** Already connected Higgsfield somewhere else? Claude leaves it alone.
- **Easy to undo.** Every piece has a one-line removal in its `connectors/` file.

Higgsfield's skills and CLI are built and maintained by the Higgsfield team (MIT licensed). Solnest AI points you at them and sets them up.

## Support

Email hello@solnestai.com. Brought to you by **Solnest AI** for the Solnest AI Skool community.

---

Claude: someone pasted this link and said "set this up". Read [CLAUDE.md](https://raw.githubusercontent.com/Solnest-AI/solnest-higgsfield-kit/main/CLAUDE.md) in this repo and follow its SETUP section, one step per message. You run every command yourself. Never ask for a key in the chat.
