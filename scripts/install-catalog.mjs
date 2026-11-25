#!/usr/bin/env node
// Copies the bundled solnest-higgsfield-catalog skill into the user's Claude
// Code skills folder (~/.claude/skills on Mac, %USERPROFILE%\.claude\skills on
// Windows). It lives there, NOT under ~/.agents/skills, because
// `npx skills add higgsfield-ai/skills` replaces that folder wholesale.
//
//   node scripts/install-catalog.mjs            install (skips if already there)
//   node scripts/install-catalog.mjs --update   replace it, keeping a backup
//   node scripts/install-catalog.mjs --remove   remove it (keeps a backup)
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { KIT } from './lib.mjs';

const NAME = 'solnest-higgsfield-catalog';
const src = path.join(KIT, 'skills', NAME);
const dest = path.join(os.homedir(), '.claude', 'skills', NAME);
const args = process.argv.slice(2);

function backup() {
  const stamp = new Date().toISOString().replace(/[:.]/g, '-');
  const b = path.join(os.homedir(), '.claude', 'skills-backups', `${NAME}-${stamp}`);
  fs.mkdirSync(path.dirname(b), { recursive: true });
  fs.cpSync(dest, b, { recursive: true });
  return b;
}

if (!fs.existsSync(path.join(src, 'SKILL.md'))) {
  console.log('MISSING: the skill folder is not inside this kit. Run the kit installer again (install.sh).');
  process.exit(1);
}

if (args.includes('--remove')) {
  if (!fs.existsSync(dest)) { console.log('NOT_INSTALLED: nothing to remove.'); process.exit(0); }
  const b = backup();
  fs.rmSync(dest, { recursive: true, force: true });
  console.log(`REMOVED ${NAME} (backup kept in ~/.claude/skills-backups/${path.basename(b)})`);
  process.exit(0);
}

if (fs.existsSync(path.join(dest, 'SKILL.md')) && !args.includes('--update')) {
  console.log(`ALREADY_INSTALLED ${NAME}. Use --update to replace it with this kit's version.`);
  process.exit(0);
}

let note = '';
if (fs.existsSync(dest)) { note = ` (old copy backed up as ${path.basename(backup())})`; fs.rmSync(dest, { recursive: true, force: true }); }
fs.mkdirSync(path.dirname(dest), { recursive: true });
fs.cpSync(src, dest, { recursive: true, filter: (p) => !/__pycache__|\.DS_Store$/.test(p) });
console.log(`INSTALLED ${NAME} into ~/.claude/skills${note}. It shows up in Claude Code after a restart.`);
