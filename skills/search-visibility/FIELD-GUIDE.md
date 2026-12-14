# Search visibility field guide

Research snapshot · 15 December 2026 · Sami Ullah

Use these branches as needed. Search engine controls and reports change. Verify current support in the linked documentation before changing a site. Keep a dated evidence log.

## 1. Can buyers reach the right URL?

**Build the inventory.** Combine sitemap entries, crawl URLs, navigation, analytics landing pages, inbound links and Search Console examples. Keep query strings, case, slashes and language variants intact until redirects and canonical intent are confirmed. Compare one host and period at a time.

| Observation | Investigate | Acceptance test |
|---|---|---|
| Missing from crawl | Was the URL a seed? Can a rendered anchor reach it? Check robots and JS. | Document a working discovery path or deliberate exclusion. |
| Blocked and noindex | Crawlers may never see the noindex. Clarify whether the page is public, private or retired. | Private material needs access controls. For public deindexing let the relevant crawler read the exclusion directive. |
| 200 but absent | Inspect soft 404s, duplicate intent, rendered body, HTTP X-Robots-Tag and engine-selected canonical. | Check the indexed version separately from a live fetch. |
| Old URL still linked | Trace redirect hops and destination relevance. | One permanent hop to the matching replacement, updated links and sitemap. Genuine removals without replacements can return 404 or 410. |
| 5xx, timeout or 429 | Compare time windows, host health and authorized logs. | Restore stable service before changing copy. Respect throttling. |

**Sitemaps.** Locate declared maps in robots.txt and webmaster reports. Parse sitemap indexes separately. Compare child coverage by template and language. Prefer final, indexable canonical absolute URLs. Validate namespace, escaping, UTF-8, host ownership and path scope. Split above 50,000 entries or 50 MB uncompressed per file. Use accurate lastmod for meaningful edits. Omit unreliable timestamps. Google ignores priority and changefreq. A submitted URL has no indexing guarantee.

**Rendering.** Compare response and mobile rendered DOM for headings, links, canonicals, metadata and content after hydration. Test a direct load and navigation. Expose paginated URLs with real hrefs. Limit combinatorial filter paths while retaining useful categories. Look for empty pages when scripts, consent layers or API calls fail. Check the slowest representative templates using field data at the 75th percentile by device. Good targets are LCP ≤2.5s, INP ≤200ms and CLS ≤0.1. Pair lab traces with field measurements. Check hero image priority, long tasks and missing media dimensions.

**International and migration.** Verify language-region tags, reciprocal and self hreflang links, indexable targets and equivalent content. Preserve localized versions with appropriate canonicals. Compare old-to-new mappings, redirects, analytics, sitemap and search reports before and after a release. Do not send every retired URL to the homepage.

Sources: [Sitemap limits](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) · [Protocol](https://www.sitemaps.org/protocol.html) · [Robots](https://developers.google.com/search/docs/crawling-indexing/robots/intro) · [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) · [JavaScript](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) · [Locales](https://developers.google.com/search/docs/specialty/international/localized-versions) · [Web Vitals](https://web.dev/articles/vitals)

## 2. Does the page answer the right intent?

Build a table of query, buyer stage, current landing URL, best URL, competing URL, evidence, gap and action. Compare actual result types in the target market. Two pages ranking for the same words may serve different needs. Merge only after verifying equivalent intent and preserving links and conversions.

- Rewrite vague titles with the specific service, audience or differentiator. Give the visible main heading a consistent promise. Draft a unique description with a reason to visit. Engines can rewrite titles and snippets.
- Check that the page supplies original proof, conditions, author or reviewer where relevant, visible dates, clear next steps, useful image alt text and video transcripts. Avoid arbitrary word counts and keyword density targets.
- Validate rendered JSON-LD against visible facts and current feature support. Use the Rich Results Test for supported Google features and a schema validator for vocabulary errors. Compare entity IDs, URLs, prices, currency, availability and reviews with the page. Never invent ratings or mark up invisible claims.
- For stores, reconcile variants, feeds, offers, shipping and return policies. For local businesses, verify eligibility, Business Profile category, service area, hours and contact details. Check location pages for genuine local proof and avoid near-identical doorway pages.

Sources: [SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) · [Structured data](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) · [Local results](https://support.google.com/business/answer/7091?hl=en)

## 3. How do people discover it?

Inspect link direction and relevance, not just counts. For every important page identify a source page, natural descriptive anchor, destination and sentence where the link helps. Zero inlinks in a partial crawl is a hypothesis. Check menus, related content, pagination and excluded subdomains before calling it orphaned.

Compare referring pages in two dated backlink exports. Open a sample to verify links, editorial context and redirects. Recover a lost link by restoring the original useful resource or mapping to a true equivalent. For new authority, propose an original dataset, calculator or documented comparison for a specific publisher audience. Disclose methodology. Qualify ads with sponsored and user contributions with ugc as appropriate. Avoid paid ranking links, exchanges at scale, automated outreach and disavow recommendations based only on vendor scores.

Sources: [Link guidance](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) · [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies)

## 4. Can someone use the answer?

Select one real pre-sale question. Locate the shortest accurate passage that resolves it. Write the answer in the buyer's vocabulary, then state exceptions and link to primary evidence. Use tables for comparable attributes, ordered steps for procedures and a short paragraph for a definition. Preserve material caveats in the same passage. Check that text remains visible on mobile and agrees with policy and checkout pages.

Example with fictional terms: A vendor promises dispatch within two working days of approval. A draft says delivery takes two days. Replace it with “We dispatch within two working days after approval. Transit time depends on destination.” Ask for the actual shipping policy before offering a delivery estimate. A useful answer does not guarantee a snippet.

## 5. Can a reader verify the AI answer?

Choose a fixed panel of branded, nonbranded, comparison and constraint questions. Record product, search mode, date, locale and session context. Repeat on separate days when feasible. Log unavailable runs separately. A single response is a sample. Never claim market share from it.

| Question | Engine/date | Exact claim | Brand mentioned? | Own URL cited? | Supporting passage | Verdict | Fix |
|---|---|---|---|---|---|---|---|
| When will it arrive? | Example only | Delivered in two days | Yes | Yes | Dispatch in two working days | Unsupported | Separate dispatch and transit |

Check each linked source. Label support full, partial, contradictory or absent. Inspect stale third-party listings as well as owned pages. Improve original evidence, definitions, publication dates and consistent entity names. Keep primary facts accessible in text. Special AI schema and llms.txt are not Google requirements. Avoid forced chunking and mass-produced query variants.

For Google, check normal indexing and snippet controls. For ChatGPT search distinguish OAI-SearchBot from GPTBot training preferences. Inspect user-agent-specific rules and hosting restrictions with the owner. Do not change a training preference to pursue search inclusion.

Sources: [Google AI guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) · [December update](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation) · [OpenAI crawler controls](https://developers.openai.com/api/docs/bots)

## 6. What changed for the business?

Choose equal complete periods with matching weekdays. Record deployment date and hold a comparable page group steady if possible. Investigate tracking, consent and seasonality. Keep zero denominators undefined.

- Search Console: compare clicks, impressions and CTR by page, market and device. Where available, use the generative AI report or Search Analytics API scope `generativeAi`. Avoid adding overlapping totals or treating an empty response as proof of exclusion.
- Bing Webmaster Tools: review cited pages, topics and grounding queries where available. A citation does not imply a click, a ranking position or a sale.
- Manual sample: own-domain citation frequency = completed answers citing your domain divided by completed answers. Support rate = fully supported claim-source pairs divided by inspected pairs. Report raw counts and missing runs.
- Analytics and CRM: report attributed AI referral visits, organic landing sessions, deduplicated qualified inquiries and booked consultations. Define qualification with sales. Compare qualified leads per tracked session within each channel. Include unattributed leads separately. Avoid claiming causality from a before-and-after comparison.

Review discovery and rendering after release, indexing after recrawl, then leads over a suitable business cycle. If impressions rise while leads fall, inspect query mix, page promise, form failures and lead quality before expanding content.

Sources: [Search Console API update](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms) · [Bing AI Performance](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/)
