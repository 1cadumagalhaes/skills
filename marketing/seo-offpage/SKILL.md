---
name: marketing-seo-offpage
description: "Links, brand mentions, competitor gap, anchor profile, disavow decisions. Triggers: backlinks, link gap, disavow, brand mentions"
cluster: marketing
tier: leaf
disable-model-invocation: true
derived_from: {repo: AgriciDaniel/claude-seo, commit: 6be93f45064f, license: MIT}
---

# Off-page discovery

Decides what to do about links and brand mentions, and what to refuse to
conclude. It does not write the page (`marketing-seo-content`) and does not
measure citations (`marketing-seo-answer`).

## Hard rules

1. **Data quality gates the report.** If fewer than 4 of the 7 factors
   (referring domains, anchor distribution, follow ratio, topical relevance,
 traffic estimate, first-seen dates, competitor delta) have real data, emit
   `INSUFFICIENT DATA (X/7)` and stop. A composite with a hole in it is a lie
 with a number.
2. **Common Crawl alone never earns a score.** Write `Not Assessed`. It is a
 crawl sample, not a link index.
3. **Never present a backlink "authority score"** as a fact. If a vendor metric
 is used, name the vendor, the date and the scale.
4. **Exact-match anchor above 15% is a review heuristic**, not a penalty. Report
 it as a prompt to look, with the count and the denominator.
5. **Disavow is a last resort**, only after a manual action or an obvious paid
 network, and only file-level with evidence. "Cleaning the profile" is not a
 task.
6. **Brand mentions and links are different assets.** Mentions correlate with AI
 answer presence in one vendor's data; that correlation decays. Use it to
 prioritize work, never to promise an outcome.
7. **A competitor comparison page states prices `as of <date>`** and is reviewed
 quarterly. Self-serving `AggregateRating` markup on your own comparison page
 is ignored by Google and should not be shipped.
8. **Missing competitor data is written `Not publicly available`** - never
 estimated into the table.

## The link-gap read

Build the gap in this order, because each step decides whether the next one
matters:

1. **Referrer quality**: domains that link to 2+ competitors but not to you.
2. **Topical fit**: does the referring page's topic match the target page's
 query set? A high-authority unrelated link is decoration.
3. **Anchor intent**: brand, exact, partial, generic. Report counts per bucket.
4. **Acquisition reality**: for each opportunity, name the mechanism (editorial,
 resource page, partnership, original data, broken link). If you cannot name
 the mechanism, it is not an opportunity.

## Source confidence

When merging several providers, weight them: 1.0 first-party (Search Console
links, server logs), 0.95 cross-verified, 0.85 large index, 0.70 sample-based,
0.60 estimated, 0.50 unknown. Print the weights next to the merged numbers.

## Output

Three sections: what the data can support (with counts and bases), what the data
cannot support (explicitly, `INSUFFICIENT DATA`/`Not Assessed`), and the
shortlist of opportunities each with mechanism, effort and the page it should
point at.

## Never ship

- "Domain authority 42" as an explanation.
- A disavow file generated from a tool export without review.
- A table with estimated competitor backlink counts presented as measured.
- A promise that links will improve AI answer presence.
