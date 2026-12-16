# Operating a website project

## Start with the business outcome

Inspect the existing site, approved sources, repository, data exports and deployment process. Infer the mode and record what is known. Ask one short batch of questions in the customer's language. Skip questions already answered. For example, “Which customers should contact you, in which markets, and what counts as a qualified inquiry?” Ask about ownership of conflicting terms when the conflict matters. Choose technical defaults yourself and record the reason.

Initialize the ledger once using the README commands. Set goal, market, conversion and revision in project.json. Store private decisions, source notes and constraints under evidence/. Keep a stable revision ID across a review cycle. On resume run status, compare the ledger against current inputs and reopen affected stages. An audit can end with findings. A release must complete preflight.

## Search and page planning

1. Capture seed services, variants, locations, exclusions and buyer questions. Use authorized Wordstat and Google Ads Keyword Planning access when available. Otherwise request dated exports or continue with a provisional map. Record unavailable sources. Preserve original exports privately.
2. Normalize data into UTF-8 CSV using this exact header. The two rows below are fictional examples.

```csv
query,source,market,period,metric,volume,intent,cluster,url,decision,evidence
parcel delivery,Wordstat,North,2026-01,count,12,buy,delivery,https://example.org/delivery/,include,fixture-A
parcel delivery,Google Ads,North,2025-01..2025-12,monthly average,10,buy,delivery,https://example.org/delivery/,include,fixture-B
```

3. Use one query per source, market, period and metric. Include language, device and match type in the market or metric label when they differ. Keep ranges in the source notes and leave uncertain volume blank. Never turn missing data into zero or add unlike estimates. Use include, exclude or review. Record exclusion reasons in the referenced evidence. Run demand.py and investigate splits, missing fields and merged clusters. It checks consistency only. Validate intent with actual search results and buyer questions.
4. Map included targets to the private URL registry. Keep a separate list of non-search destinations such as contact pages. Explain differences between the map and registry. Export the approved indexable URL list as registry.json. Record redirects and exclusions separately.
5. For each template test one real offer and its hardest content case. Compare adjacent pages after removing shared navigation and boilerplate. If only a location or keyword changes, combine pages unless a distinct buying decision is supported. Preserve unique terms, examples and limitations.

## Reviews and release

For each stage use the acceptance criteria in workflow.md and quality.md. Save actual check outputs and a short review summary under evidence/. For example, a review record inside reviews may look like this:

```json
"04-urls": {
  "status": "PASS",
  "evidence": "routes-review.md",
  "reviewer": "Site editor",
  "revision": "release-3",
  "utc": "2026-12-16T12:00:00Z",
  "observed": "Reviewed all 18 destinations. Two legacy URLs have direct replacements."
}
```

Use real observations. Document justified N/A decisions for individual criteria within the review. Mark the stage PASS only after all applicable checks pass and warnings have dispositions. Keep manual and automated findings distinct. The ledger checks record completeness and file presence. A reviewer must assess the evidence itself. Status includes post-release work. Preflight requires only stages 01 through 11-preflight.

Run preflight once to identify the build. After reviewing that exact build, record its build_sha256 as reviewed_build and complete the preflight review. Repeat preflight. The digest covers registry bytes and every file path and content in the build. Keep outputs outside the build. A change requires renewed review. Use a new revision for changed source assumptions and reconfirm retained evidence. Store reports to compare evidence hashes over time.

Only READY_FOR_OWNER_REVIEW can proceed to authorization. This is a local decision aid. Enforcing the exit code in a deployment pipeline requires a separate integration. Record authorization, rollout, rollback and live checks separately. Never manufacture evidence to clear a gate.

## Static checker limits

Full mode expects a single canonical origin with a home page, directory routes or .html files, a standard sitemap and no server rewrites. It follows same-origin HTML anchors and checks element IDs, selected src attributes and linked stylesheets. It flags duplicate normalized titles, unreachable registered pages and unexpected HTML. Review intentional exceptions such as custom error pages manually. Warnings keep automated readiness on hold. Missing pages skip the graph pass. This parser does not run JavaScript, check remote assets, inspect CSS dependencies or evaluate robots.txt and HTTP headers. Use rendered browser tests and live crawling separately.
