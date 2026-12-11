---
name: marketing-seo-content
description: "Briefs, E-E-A-T, page structure, internal links, search-intent fit, topic clusters. Triggers: content brief, page rewrite, thin content, topic cluster"
cluster: marketing
tier: leaf
disable-model-invocation: true
derived_from: {repo: AgriciDaniel/claude-seo, commit: 6be93f45064f, license: MIT}
---

# Content discovery

Turns a query set into a brief, and a brief into a page that deserves to rank.
It does not fix crawl paths (`marketing-seo-technical`), does not chase AI
citations (`marketing-seo-answer`), and does not build authority
(`marketing-seo-offpage`).

## Operating posture

The failure mode is volume: a page that answers the query nobody asked, at the
length the template demanded. Every brief starts from the SERP the query
actually has, not from a word count.

## Hard rules

1. **No keyword density.** Google publishes none. Place the primary term in
 title, H1 and the first 100 words, then stop counting.
2. **Word floors are coverage floors, not targets.** Homepage 500, service 800,
 blog 1,500, product 300 - the number is the floor below which the page is
 probably incomplete, never a goal.
3. **Block the brief if you analyzed fewer than 5 SERP results.** Under five is
 an anecdote.
4. **Readability is a proxy, not a ranking factor.** Flesch 60-70, sentences
   15-20 words, paragraphs 2-4 sentences. State it as a proxy.
5. **E-E-A-T weighs trust highest**: experience 20, expertise 25, authoritativeness
   25, trust 30. An equal split is a defect, not a simplification.
6. **Schema is for entity clarity** (`Organization`, `Person`, `sameAs`), not for
 citation. `Article`/`QAPage` markup will not get the page cited.
7. **No new page for a synonym.** Merge at 7-10 shared SERP results, cluster at
   4-6, interlink at 2-3, keep separate at 0-1.
8. **Titles get rewritten by Google.** Write for display: title ≤60 characters,
 meta description 130-155. Never treat either as a hard ranking threshold.
9. **Content older than 12 months on a fast-changing topic is a finding**, not a
 fact. Freshness tiers: 3, 6, 12, 24 months.
10. **AI-assisted writing needs human oversight and a deterministic cleanup
 pass.** Never launder someone else's content through a rewriter.

## SERP consensus

Classify before writing: >60% of the top 10 share a format means the format is
expected; 40-60% means it is optional; <40% means format is not the constraint
and the gap is elsewhere. Mismatch between intent and page type is the single
most common cause of a page that ranks and never gets chosen.

## Cluster planning

- Expand a seed to 30-50 query variants; if under 30, run a second pass.
- Pillar 2,500-4,000 words, spokes 1,200-1,800 - planning bands, not quotas.
- Each spoke needs 3 incoming internal links and must be reachable from the
 pillar in 2 clicks.
- Internal link density: 3-5 contextual links per 1,000 words.
- Scorecard targets: coverage 100%, link density 3+, orphan pages 0.

## Brief shape

Query and intent → SERP consensus (with the ≥5 sample) → the answer in the first
40-60 words → required sections in order → entities and terms the page must name
→ internal links in and out → what the page must NOT do (the competitor moves
that are already disqualified) → example URLs that prove the format works.

## Output

The brief file plus a gap table: competitor, depth (1-10), format (1-10), SEO
(1-10), UX (1-10), and priority scored as `Impact × Advantage ÷ Effort`. Rank by
priority, not by score.
