# Delivery workflow

Each stage produces a reviewable artifact. Size changes the amount of research and batch size. The same decisions apply across site sizes. Independent work may overlap.

| Stage | Deliverable | Acceptance evidence |
|---|---|---|
| 01 Intake | Project brief and baseline | Confirm the audience, market, conversion, constraints, existing assets, access and release authority. Capture existing traffic and leads where available. |
| 02 Business research | Dated claims and customer questions | Trace prices, exclusions, proof and contact data to sources. Record conflicts and who can resolve them. |
| 03 SEO and GEO | Demand map and buyer criteria | Use authorized Wordstat and Google Ads Keyword Planning access or dated exports. Preserve region, units, period and source separately. Review search results, customer language and unanswered questions. Flag estimates and gaps. |
| 04 Information architecture | URL registry and migration map | Assign each intent a destination. Inspect overlaps, parent links, navigation, breadcrumbs and orphan pages. Preserve valuable existing URLs or map them to relevant destinations. |
| 05 Technical design | Stack decision, data model and release plan | Demonstrate a repeatable build, shared data updates, preview isolation and rollback. Choose rendering and hosting based on editing needs and cost. |
| 06 Copy | Page briefs and approved copy | Match claims to sources. Compare neighboring pages, search for unattributed reuse where permitted, remove generic filler and test whether a buyer can compare options. |
| 07 UX and design | Tokens and representative pages | Select applicable [visual rules](design-rules/README.md) and map their states to project tokens. Verify reading order, visible terms, mobile layout, keyboard access, focus and primary action. Use a separate prototype only when it resolves a specific uncertainty. |
| 08 Frontend | Tested reusable components | Check each selected rule against rendered components. Exercise long, short, empty and error states. Inspect semantic HTML, links, images, script failures and responsive behavior. |
| 09 Generation | Versioned preview and inventory diff | Run one example per template, then a small batch, then the full build. Compare expected and actual pages. Rebuild unchanged input to detect drift. |
| 10 Integrations | Test transaction trace | Submit synthetic data to a test destination. Verify validation, success, failure, delivery, attribution, consent behavior and exactly one conversion event. |
| 11 Release | Preflight report, deployment and live verification | Follow the quality policy. Verify live indexing rules, redirects, forms and analytics. Roll back critical regressions within authorization. |
| 12 Operations | Measurement log and prioritized changes | Monitor availability and errors. Review indexing, impressions, clicks, CTR, leads and conversion at days 28 and 56 by default. Compare similar positions and seasonal periods. |

## Page contract

Keep stable ID, page type, parent, URL, intent, query cluster, audience, action, template, index policy, source IDs, owner and status. Derive the checker input from approved indexable destinations. Keep drafts and redirects separate. A menu group need not have its own URL.

For each service, explain the buyer's problem, cause, action, expected effect and evidence. Show material conditions next to the offer. Use headings for scanning, tables for comparison and supporting detail for exceptions. Answer buying questions in context. Reserve FAQ for outstanding questions. Do not generate hidden copy for agents.

Select relevant criteria from purpose, eligibility, scope, compatibility, specifications, geography, price, extras, timing, limits, controls, safety, responsibility, contract terms, evidence and next step. Test whether a reader can determine fit, estimate total cost and identify risks. Never guarantee AI recommendations.
