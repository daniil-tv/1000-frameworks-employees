# Quality and evidence

Record stage, check ID, required scope, revision, UTC time, method, expected and actual results, evidence path, status and corrective action. Keep the report with the tested build.

- PASS requires observed evidence for the entire declared scope.
- FAIL records a violated requirement.
- WARN needs a documented disposition.
- BLOCKED covers missing access, unsupported input and checks that have not run.
- N/A requires a recorded reason why the requirement does not apply.

Stop the affected release for a required FAIL, BLOCKED, missing result or unresolved warning. Fix the cause and repeat dependent checks. A template defect invalidates every page using it. A changed price invalidates dependent claims and examples. A changed URL invalidates links, redirects, canonical and sitemap evidence.

## Coverage

1. **Every intended URL.** Compare registry, build, sitemap and crawl. Check HTTP status, HTTPS, robots.txt access, robots meta and X-Robots-Tag, canonical, unique titles, descriptions, heading order, internal links and missing assets. Verify deliberate exclusions separately. Check old addresses for direct permanent redirects when moved.
2. **Every template and changed component.** Record browser and viewport. Test keyboard navigation, focus, contrast, zoom, overflow, navigation history, tabs, downloads, console errors and layout shifts. Include longest and shortest content. Compare screenshots and review differences. Combine automated accessibility tests with manual review.
3. **Every conversion path.** Verify success and error paths with controlled test data. Confirm receipt and attribution. Do not send test leads to real recipients without permission.
4. **Editorial review.** Compare page pairs with similar intent. Swap service names and check if the copy still fits unchanged. Flag interchangeable claims, unsupported numbers, repeated examples and filler. Reuse shared legal and contact components intentionally. Document external comparison coverage. Similarity scores alone cannot establish originality.
5. **Before and after deployment.** Record build identity, rollback target and owner authorization. Check production settings separately from preview access restrictions. Verify live pages and critical journeys. Report lab performance separately from field LCP, INP and CLS. Monitor actual indexing separately from technical eligibility.

## References

[Google Ads Keyword Planning](https://developers.google.com/google-ads/api/docs/keyword-planning/overview) · [Search requirements](https://developers.google.com/search/docs/essentials/technical) · [Sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) · [AI search](https://developers.google.com/search/docs/appearance/ai-features) · [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies) · [Site moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [Playwright assertions](https://playwright.dev/docs/test-assertions) · [Web Vitals](https://web.dev/articles/vitals)

## Visual review

For each applicable [design rule](design-rules/README.md), record its ID, component, theme, viewport, state, result and evidence. Recheck after changes to shared styles or fonts. Record missing browser evidence as BLOCKED. A static link crawl only verifies destinations.
