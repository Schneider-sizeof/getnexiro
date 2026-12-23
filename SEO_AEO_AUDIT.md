# getNexiro SEO and answer engine audit

## Scope

The audit used Django's test client over HTTPS with the getnexiro.com host and a separate SQLite database built from migrations and seed_data. The workspace database had no service or FAQ records. Production data, CDN responses, Google indexing, Core Web Vitals and answer engine citations remain unverified. The network proxy blocked the live request before it reached the site. The connected Search Console account did not list getnexiro.com.

## Changes

- Corrected robots.txt paths for localized transactional routes. These rules control crawling only. The application must continue to protect customer data independently.
- Removed the fixed 2026-12-07 sitemap date. Pages without a known date now omit lastmod. Future dates are suppressed. Inactive author profiles no longer enter the sitemap.
- Applied the blog's noindex exclusion to homepage recommendations, author and tag listings, internal search and fallback recommendations. Existing article URLs remain available.
- Replaced the homepage introduction with visible answers about services, location, languages and how to request an estimate. Each language links to its own packages and quote pages. The existing service and city cards retain direct discovery paths.
- The first local crawl found seven repeated title groups across languages. Localized default titles for services, case studies, category archives, products and the dashboard demo. Removed the demo template's English metadata override. Explicit editorial titles still take precedence.
- Numbered blog pages use the resolved page number for canonical URLs, language alternates and titles. Invalid page numbers return 404. Filtered results carry noindex when fetched. Unrelated pages ignore pagination parameters.
- The services overview now shows active localized FAQs. Individual answers have fragment IDs for direct links. The llms.txt directory points to the agency overview in all three languages.
- Added regression coverage for localized answers and links, valid crawler paths and unknown sitemap dates.

## Production checks after release

1. Check the production sitemap against the live database. Verify the three homepages, one service, one article and one product with Search Console URL Inspection. Compare Google's selected canonical with the published URL.
2. Check mobile performance using real field data, especially the homepage hero. Confirm the preferred language remains selected through the quote flow.
3. Compare the first 28 days after recrawling with the prior 28 days by language and page. Track nonbranded impressions, clicks, CTR and completed quote requests. Check whether answers to agency location, supported languages and estimate questions cite the correct page. Citation and ranking gains cannot be inferred from markup alone.

## Local verification

All 179 Django tests passed. The final crawl covered 279 distinct sitemap URLs. Each returned HTTP 200, had a matching canonical, four hreflang links, one H1 and no robots meta noindex. All embedded JSON-LD parsed successfully. Duplicate title groups fell from seven to zero. These checks establish syntax and page consistency only. Search engines determine eligibility for enhanced results.
