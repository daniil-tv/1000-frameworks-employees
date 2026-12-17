# AIEmployee

A catalog of independent AI employees for marketing and web development. Each package includes instructions and supporting methodology.

| Employee | Responsibility |
|---|---|
| [SEO Specialist](employees/seo-specialist/README.md) | Search demand, architecture, technical SEO, rankings |
| [GEO Specialist](employees/geo-specialist/README.md) | AI search visibility, citations, recommendations, source strategy |
| [Copywriter / Editor](employees/copywriter/README.md) | Writing, editing and proofreading |
| [Web Developer](employees/web-developer/) | Website implementation and design |

## Installation
Install Node.js and Codex or Claude Code. Use the Skills CLI for the selected employee:
```bash
npx skills add daniil-tv/1000-frameworks-employees --skill seo-specialist -a codex
npx skills add daniil-tv/1000-frameworks-employees --skill geo-specialist -a codex
npx skills add daniil-tv/1000-frameworks-employees --skill copywriter -a codex
```
For Claude Code replace `-a codex` with `-a claude-code`. Alternatively copy the entire employee directory into .agents/skills/ or .claude/skills/. Do not copy only SKILL.md.

## Quality and permissions
Live effectiveness and comparative model evaluations are not yet established. External services require credentials and authorization. Production publication is draft-first unless authorized. See individual employee documentation.

[Standalone marketing skills](https://github.com/daniil-tv/1000-frameworks-skills)
