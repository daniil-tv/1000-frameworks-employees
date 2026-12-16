# Verification — 0.2.0

Run `python3 -m unittest discover -s tests -v` from the package directory.

23 tests passed on Python 3.12.16 using synthetic local data.

| Suite | Tests | Coverage |
|---|---:|---|
| Static checker | 9 | Valid HTML, excluded pages, sitemap errors, missing HTML, metadata, canonical and invalid inputs |
| Delivery | 9 | Reachability, orphaned pages, links, duplicate titles, drafts, ledger protection, missing or stale evidence, changed build and scale |
| Demand | 5 | Separate sources, missing versus zero volume, conflicting routes and duplicate observations |

The scale fixture generates 1,000 minimal pages linked in a ring. Full mode read 1,000 HTML documents and reached all 1,000 destinations. This checks traversal and reconciliation. It does not measure rendering speed or editorial quality.

No live customer data, keyword APIs, browser, deployment or CRM was used for these tests. A passing static report with missing reviews returned BLOCKED. Complete synthetic evidence returned READY_FOR_OWNER_REVIEW. Changing the offer without changing metadata blocked readiness again.
