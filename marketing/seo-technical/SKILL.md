---
name: marketing-seo-technical
description: "Crawlability, indexation, rendering, CWV, sitemaps, hreflang, images, programmatic pages. Triggers: not indexed, canonical, hreflang, sitemap"
cluster: marketing
tier: leaf
disable-model-invocation: true
derived_from: {repo: AgriciDaniel/claude-seo, commit: 6be93f45064f, license: MIT}
---

# Technical discovery

Fixes what stops a page from being fetched, indexed or ranked. It does not write
the brief (`marketing-seo-content`), does not chase citations
(`marketing-seo-answer`), and does not set access policy for agents
(`marketing-seo-agent`).

## Order of checks

robots → status and canonical → rendering → structured delivery (sitemap,
hreflang) → performance → URL hygiene. Stop at the first hard failure: a CWV fix
on a `noindex` page is wasted work.

## Hard rules (each carries a number or a documented behavior)

| Rule | Value |
|---|---|
| robots.txt `5xx` means fully disallowed for that crawler; `4xx` means no restrictions | 5xx / 4xx |
| Googlebot reads the first **2 MB** of HTML; PDF cap 64 MB - keep content and JSON-LD inside it | 2 MB |
| CWV at p75: LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1 | p75 |
| Never cite FID - removed 2024-09-09 | dead |
| TTFB ≤800 ms, ideal ≤200 ms; page weight ≤2 MB, critical pages ≤1 MB | 800/200 ms |
| JS bundle warning at 200 KB compressed, critical at 500 KB | 200/500 KB |
| Pagination: self-canonical per page, no `rel=next/prev` | self-canonical |
| Mobile parity is the requirement, not a separate mobile version | parity |
| Touch targets: WCAG 2.2 AA 24×24 CSS px; 48×48 is comfort, not the rule | 24×24 |
| Dynamic rendering is technical debt, never the recommendation | debt |
| Serve `noindex` and time-sensitive JSON-LD in the raw HTML: JS-removed noindex may still be honored, and non-200 pages are not rendered | raw HTML |
| Key pages within 3 clicks of the homepage | ≤3 |
| Redirect chains: 301, at most 1 hop | 1 hop |
| URL over 100 characters is a finding, not a blocker | >100 |
| A canonical change takes ~2 weeks to be reflected - do not call it unfixed before then | ~14 d |
| Back-button hijacking is Critical (enforcement live 2026-06-15) | Critical |

## Crawlers, split by function

| Purpose | Tokens |
|---|---|
| Search index | `OAI-SearchBot`, `PerplexityBot`, `Claude-SearchBot`, `Googlebot` |
| Training | `GPTBot`, `ClaudeBot`, `Google-Extended`, `CCBot` |
| User-triggered | `ChatGPT-User`, `Claude-User`, `Google-Agent` |

- `Google-Extended` has no effect on Search indexing or AI Overviews.
- User-triggered fetchers do not reliably obey robots.txt: put `/checkout/` and
  `/account/` behind authentication instead of a directive.
- A `# BEGIN Cloudflare Managed content` block in robots.txt is invisible to the
 owner - escalate it when found.

## Structured delivery

- Sitemap: 50,000 URLs and 50 MB uncompressed per file; `lastmod` as W3C
  Datetime reflecting a significant change; `priority` and `changefreq` are
 ignored, so report them as info-level removals rather than work.
- Exclude noindexed, redirected and non-canonical URLs. Declare sitemaps in
 robots.txt.
- Image sitemap: 1,000 `image:image` per URL. News sitemap: 1,000 per file, last
  2 days only.
- IndexNow reaches Bing, Yandex and Naver, never Google. Key file at
  `/.well-known/indexnow-key.txt`.
- hreflang: self-referencing and bidirectional return tags, exactly one
  `x-default` per set, ISO 15924 script subtags allowed (`zh-Hant`). Reject a
 region without a language, and `en-uk`, `EU`, `UN`, `es-LA`. GSC country
 targeting was removed in 2022 - never recommend it.
- ccTLD > subdirectory > parameter is a heuristic, never a ranking order.

## Images

- Alt text 10-125 characters on non-decorative images.
- Size tiers: 50 KB thumbnail, 100 KB content, 200 KB hero.
- Never lazy-load the LCP image; add `fetchpriority="high"`.
- Width/height or `aspect-ratio` on every image.
- AI-generated product images in feeds need IPTC `DigitalSourceType:
 trainedAlgorithmicMedia`. IPTC Creator/Copyright is display metadata, not a
 ranking factor.

## Programmatic pages

Gate before generating, not after: warn at 100 pages, hard stop at 500, require
≥40% unique content and ≥300 words per page. Roll out in batches of 50-100,
monitor 2-4 weeks, review 5-10% by hand. A shared metadata template is a risk
signal, not a shortcut.

## Output

One table: URL or pattern, finding, the rule above it violates, fix, effort
(S/M/L), window (1 week / 1 month). A category you could not measure is written
`not measured`, never scored.
