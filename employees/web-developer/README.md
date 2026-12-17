# Web Developer

**0.3.0 · Working draft** for marketing websites. The operator describes a business goal. The developer determines the next step, identifies missing evidence and carries the work through release and measurement.

Start with [the operating instructions](SKILL.md), then use the [12-stage workflow](references/workflow.md) and [quality policy](references/quality.md). Copy this directory into your agent's skills directory as `web-developer`. Keep project data outside this public package.

## Visual design rules

Use the [rule library](references/design-rules/README.md) for design, implementation and visual review. Start with [001 · Inline links](references/design-rules/001-inline-links.md) and its [reference CSS](references/design-rules/001-inline-links.css).

## Static build check

From this directory, use Python 3.10+ with no external packages.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/check_site.py registry.json dist > report.json
```

Supply the production build directory and a JSON registry of approved canonical pages, for example:

```json
["https://example.org/", "https://example.org/services/"]
```

Include only pages intended for indexing and sitemap inclusion. Use absolute URLs without queries or fragments. Use directory URLs ending in a slash or explicit .html paths. Supply one standard XML urlset at dist/sitemap.xml. The checker compares both sets, flags duplicates, reads the expected HTML files and checks title, description, H1, canonical and robots meta directives. The single H1 and self-canonical rules are project defaults.

Exit 0 means these checks passed, 1 means defects, 2 means the check was blocked. Save the JSON report and the build revision together. A local pass covers only this subset of release checks. Sitemap indexes, live headers, robots.txt, rendered UI, forms and analytics need separate validation.

## Scope of this release

Includes operating instructions, review criteria and tested tools for demand mapping, project reviews and static inventory. Keyword data connectors, browser automation, publishing and monitoring are planned integrations. Availability depends on the host environment. No credentials are included.

## 0.2.0 operator tools

Read the [operator guide](references/operator.md) before starting a project. See the [verification report](references/verification.md) for tested scope. Commands run locally with Python 3.10+ and the standard library.

| Command | Purpose |
|---|---|
| `python3 scripts/project.py init ../private-site` | Create a fresh private ledger outside the package |
| `python3 scripts/project.py status ../private-site` | Locate the first unresolved review |
| `python3 scripts/demand.py ../private-site/demand.csv` | Validate a normalized keyword map |
| `python3 scripts/check_site.py --full ../private-site/registry.json dist` | Check the static link graph and page inventory |
| `python3 scripts/project.py preflight ../private-site dist` | Compare the build fingerprint and reviews, then report readiness |

Exit 3 indicates warnings requiring review. No command publishes a website. Keep the private folder and reports outside the deployed directory and public version control.
