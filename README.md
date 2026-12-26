# AIEmployee

A catalog of independent AI employees for marketing and web development. Each package includes instructions and supporting methodology.

| Employee | Responsibility |
|---|---|
| [SEO/GEO Specialist](employees/seo-specialist/README.md) | Search demand, technical SEO, AI answers, citations, recommendations and conversion experiments |
| [Copywriter / Editor](employees/copywriter/README.md) | Writing, editing and proofreading |
| [Web Developer](employees/web-developer/) | Website implementation and design |

## Installation
Install Node.js and Codex or Claude Code. Use the Skills CLI for the selected employee:
```bash
npx skills add daniil-tv/1000-frameworks-employees --skill seo-specialist -a codex
npx skills add daniil-tv/1000-frameworks-employees --skill copywriter -a codex
```
For Claude Code replace `-a codex` with `-a claude-code`. Alternatively copy the entire employee directory into .agents/skills/ or .claude/skills/. Do not copy only SKILL.md.

### Migration
Install seo-specialist for both SEO and GEO. The earlier geo-specialist command still installs the standalone legacy package. Disable that copy after migration to avoid duplicate activation. Keep project data outside the installation.

## Quality and permissions
Live effectiveness and comparative model evaluations are not yet established. External services require credentials and authorization. Production publication is draft-first unless authorized. See individual employee documentation.

[Standalone marketing skills](https://github.com/daniil-tv/1000-frameworks-skills)
