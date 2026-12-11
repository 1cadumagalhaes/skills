---
name: marketing-seo-local-commerce
description: "GBP, geo-grid, reviews, local schema, NAP, ecommerce, product feeds, marketplaces. Triggers: local SEO, maps ranking, product schema, marketplace"
cluster: marketing
tier: leaf
disable-model-invocation: true
derived_from: {repo: AgriciDaniel/claude-seo, commit: 6be93f45064f, license: MIT}
---

# Local and commerce discovery

Handles the surfaces where the result is a place or a product: Business Profile,
map packs, reviews, product feeds, marketplaces. It does not write the page
(`marketing-seo-content`) and does not audit crawl paths
(`marketing-seo-technical`).

## Local

| Rule | Value |
|---|---|
| GBP primary category is the strongest local lever; a wrong category is the largest negative | study-sourced, not a ranking factor Google states |
| Review count has a practical threshold, framed as a study heuristic | ~10 reviews |
| Review gating is prohibited - FTC exposure per violation | $53,088 |
| Location pages need unique content before they earn a URL | 60-70% unique, swap test |
| Location-page runaway: warn, then stop | warn at 30, hard stop at 50 |
| Local internal linking: contextual links per 1,000 words; depth | 2-5, ≤3 clicks |
| Never generate self-serving `LocalBusiness` review markup | forbidden |

**Geo-grid**: default 7×7 points at a 5 km radius, so scans are reproducible.
Share of Local Voice is `(top_3_count / total_points) × 100` - a formula, not a
vibe. Show a cost estimate and ask for confirmation before every scan. Store only
`place_id`; cache coordinates for at most 30 days (provider terms).

**NAP**: one canonical form of the name, address and phone, reused verbatim
across the site, GBP, and directories. A different phone number per landing page
is a local finding, not an experiment.

## Commerce

- Title ≤60 characters, meta description ≤155 - display limits, not ranking
 thresholds.
- `Product` requires `name`, `image` and `offers`. Use `Offer`, not
  `AggregateOffer`, unless you actually have a price range. Price > 0 with
  `priceCurrency`.
- `AggregateRating` only from real, first-party reviews. Never invent a rating
 to earn a star.
- AI-generated product imagery in feeds carries IPTC `DigitalSourceType:
 trainedAlgorithmicMedia`; missing it is a Merchant Center policy risk.
- Marketplace gaps: compare the same product across Amazon and Google Shopping
 before recommending a feed change - the catalog is usually the problem, not
 the markup.
- Commerce protocols: a UCP profile version is date-based (`2026-04-08` style).
  A literal `"version": "1.0"` is invalid and will be rejected.

## Hard rules

1. **No invented completeness ladders.** If you score schema coverage, publish
 the required-field list and count against it; do not use a 50→100 scale with
 unstated steps.
2. **Local claims carry their source.** A number about categories or reviews is
 attributed to the study that produced it, with the date, or it is dropped.
3. **Reviews are collected, never gated.** Asking every customer is allowed;
 filtering by sentiment is not.
4. **Doorway-page defense is non-negotiable.** A location page that only swaps
 the city name is a liability; run the swap test before publishing.
5. **Marketplace data is dated.** Prices and stock change hourly - every table
 carries the timestamp of the pull.

## Output

Two tables, never merged: local (profile, categories, reviews, grid, NAP
consistency) and commerce (product URL, feed status, required fields present,
price/currency, image metadata). Each row: finding, rule, fix, effort, and the
date the data was pulled.
