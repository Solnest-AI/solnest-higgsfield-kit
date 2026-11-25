# Changelog

## 1.0.0

First release as its own GitHub repo.
- Install by pasting the repo link into Claude Code and saying "set this up".
- Sets up the Higgsfield connector, Higgsfield's CLI, Higgsfield's own skills and the Solnest model catalog skill.
- The kit lives in `solnest/higgsfield-kit` in your home folder. Setup puts it there.
- The model catalog was rebuilt from Higgsfield's live model list on 2026-11-25 (124 models).
- Updates install themselves once a day, in the background, from published releases only. If a new release does not load, the old one is put back by itself.
- An update never touches a file you added, your sign-ins, or anything connected in Claude Code. A model list you refreshed yourself is kept while it is newer than the one the kit ships. Changes you ask for are kept in `~/.solnest/higgsfield-kit/my-instructions.md`.
