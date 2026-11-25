// Every piece this kit sets up. Read by lib.mjs, scoreboard.mjs, register.mjs.
// kind: 'oauth'  = Higgsfield's official remote MCP server, browser sign-in.
//       'cli'    = Higgsfield's official command-line tool (checked on PATH only).
//       'plugin' = Higgsfield's official skills, as a Claude Code plugin. Also
//                  counts as installed if the same skills were added with
//                  `npx skills add higgsfield-ai/skills`.
//       'skills' = a skill folder bundled in this kit, copied by install-catalog.mjs.
export const KIT_NAME = 'higgsfield-kit';

// The skills Higgsfield's repo ships (higgsfield-ai/skills, checked 2026-11-04).
// higgsfield-faceless-video is newer and not required for the green tick.
export const HIGGSFIELD_SKILLS = [
  'higgsfield-generate', 'higgsfield-soul-id', 'higgsfield-brandkit',
  'higgsfield-marketplace-cards', 'higgsfield-product-photoshoot',
  'higgsfield-video-explainer', 'higgsfield-websites', 'higgsfield-youtube-thumbnail',
];

export const TOOLS = {
  higgsfield: {
    label: 'Higgsfield connector', kind: 'oauth', url: 'https://mcp.higgsfield.ai/mcp',
    match: [/higgsfield/i], file: 'higgsfield.md',
  },
  cli: {
    label: 'Higgsfield CLI', kind: 'cli', bins: ['higgsfield'], file: 'higgsfield-cli.md',
  },
  skills: {
    label: 'Higgsfield skills', kind: 'plugin', file: 'higgsfield-skills.md',
    plugin: { marketplace: 'higgsfield-ai/skills', id: 'higgsfield@higgsfield' },
    skills: HIGGSFIELD_SKILLS,
  },
  catalog: {
    label: 'Solnest model catalog', kind: 'skills', file: 'solnest-catalog.md',
    skills: ['solnest-higgsfield-catalog'],
  },
};
