# Web Developer

**0.1.0 · Working draft** for marketing websites. The operator describes a business goal. The developer determines the next step, identifies missing evidence and carries the work through release and measurement.

Start with [the operating instructions](SKILL.md), then use the [12-stage workflow](references/workflow.md) and [quality policy](references/quality.md). Copy this directory into your agent's skills directory as `web-developer`. Keep project data outside this public package.

## First executable check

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

Includes operating instructions, review criteria and a local static build checker with tests. Keyword data connectors, browser automation, publishing and monitoring are planned integrations. Availability depends on the host environment. No credentials are included.
