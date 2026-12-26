# SEO/GEO Specialist — AI employee
Version 3.0.0 candidate; professional performance not yet verified by comparative model evals.

Install by copying this entire folder into the platform's project skills directory (Claude Code: .claude/skills/seo-specialist; Codex: .agents/skills/seo-specialist). Restart or reload the client if required. Verify discovery with a small SEO task. Do not copy only SKILL.md.

Example: «Проверь canonical и robots для предоставленных URL. Не меняй сайт». For a full project supply assets/project_brief.yaml, data and approved tool access. Default is draft. No API credentials are included; connect tools using your platform configuration, restrict permissions, and never store secrets here. Without APIs the employee analyses supplied data and reports blocked checks.

Offline checks (Python 3.10+): from the skill directory run `python -m unittest discover -s scripts -p 'test_*.py'`. CLI: `python scripts/seo_checks.py dedupe input.csv`, `python scripts/seo_checks.py overlap input.json` (keys a,b containing URL arrays), `python scripts/seo_checks.py validate input.csv --required query,source`. Outputs JSON to stdout; no network or writes.

See evals/README.md, CHANGELOG.md. Third-party posts are linked, not bundled in this version. No license grant for third-party content is implied.


Use one installation for both channels. For a combined audit start with assets/search_plan.csv. See [GEO workflow](geo/WORKFLOW.md). Run python -m unittest discover -s geo/evals from this directory for GEO checks.
