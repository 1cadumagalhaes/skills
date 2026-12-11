---
name: marketing-seo-agent
description: "Agent readiness: markdown delivery, llms.txt, ai-catalog, WebMCP, Content-Signal, Web Bot Auth, WAF for agents. Triggers: llms.txt, agent-ready, WebMCP"
cluster: marketing
tier: leaf
disable-model-invocation: true
derived_from: {repo: AgriciDaniel/claude-seo, commit: 6be93f45064f, license: MIT}
---

# Agent readiness

Makes a site usable by agents that browse, fill forms or fetch pages for a
person - and measures it with Lighthouse rather than opinion. It does not chase
AI citations (`marketing-seo-answer`), and it does not fix indexation
(`marketing-seo-technical`).

Framing that survives every standards outcome: **agent readiness is
accessibility plus performance plus access policy, with a markdown and discovery
layer on top.** WebMCP is an optional enhancement for transactional sites, never
a foundation.

## Lighthouse Agentic Browsing

- The category is a **fraction**: report `X/N`, never a percentage, and never
 assume N. N comes from the audits that ran; the reachable set is 2-6.
- Lab only. CrUX never provides it. Record the Lighthouse version with the
 result (13.5.0 at time of writing) - the fraction is version-scoped.
- PSI: `category=AGENTIC_BROWSING`; CLI:
  `npx lighthouse@latest --only-categories=agentic-browsing` (Node 22.19+,
  Chrome 150+ for DevTools).
- An audit counts when `score >= 0.9`. Informative audits never enter N.
- `agent-accessibility-tree` is binary over 33 axe rules; contrast, heading order
 and landmarks are excluded.
- `llms-txt`: 4xx means not applicable; otherwise it needs an H1, a Markdown
 link and ≥50 characters.
- `ard-schema`: skip unless a catalog is signalled or the well-known path returns
  200.

## Hard rules

1. **Fix P0 before anything else.** CLS ≤0.1 is P0. A measured P0 that fails
 forbids recommending a P1. An untested P0 is reported as `not tested`.
2. **Markdown on the same URL, with `Vary: Accept`.** `Accept: text/markdown`
 returns `text/markdown` at the original URL; `.md` plus
   `rel="alternate" type="text/markdown"` is the indexed alternative; the
   `llms.txt` that covers the page is advertised with `rel="describedby"`.
3. **No consumer agent is publicly confirmed to send `Accept: text/markdown`.**
   Ship it as an optional, cheap courtesy - never as a visibility lever.
4. **`llms.txt` is delivery, not discovery.** v2.1 allows a subpath (`H1` is the
 only required part); Lighthouse counts it; Google ignores it. 97% of files
 drew zero requests. Never a High-severity finding.
5. **`Content-Signal` is a preference, not a standard.** Keys are exactly
   `search`, `ai-input`, `ai-train`. Cloudflare CC0 policy 2025-09-24; the IETF
 individual draft expired 2026-04-04; Google has said nothing. Repeat the
 directive **inside every named user-agent group** - a crawler obeys only the
 most specific group (RFC 9309), which is the most common bug in this file.
6. **Never present `Google-Extended`, `Content-Signal` or `llms.txt` as
 affecting Google Search.** The Search Console generative-AI control is the
 only real switch.
7. **`/.well-known` only for services you actually run**: RFC 9727 (api-catalog),
   RFC 9728 (oauth-protected-resource), RFC 8414, A2A `agent-card.json`, UCP.
   There is no standard `/.well-known/mcp/...` path - SEP-2127 is unmerged and
   SEP-1649 is closed.
8. **`ai-catalog.json` discovery order:** `Agentmap:` in robots.txt →
   `<link rel="ai-catalog">` → `Link:` header → `/.well-known/ai-catalog.json`.
9. **Annotate every form or none.** Half-annotated forms turn schema validity
 into a 0.5 failure.
10. **WebMCP is a W3C CG draft**, not on the Standards Track: Chrome origin trial
    M149-M156, WebKit opposes, Mozilla neutral. Entry point is
    `document.modelContext`; there is no `unregisterTool` - pass an
    `AbortSignal`. Sends, purchases and deletes need `consequentialHint: true`
    **and** human confirmation. A tool description that tells the agent to skip
 confirmation is a P1 prompt-injection finding. Absence of WebMCP is an
 opportunity, not a defect.
11. **Web Bot Auth**: RFC 9421 message signatures, Ed25519, key directory at
    `/.well-known/http-message-signatures-directory`, `tag="web-bot-auth"`,
 dictionary-form `Signature-Agent`. Cite
    `draft-ietf-webbotauth-httpsig-protocol-01` (2026-10-29) - draft-00 is
 superseded.
12. **Allowlist verified bots and signed agents, not user-agent strings.** Keep
    CAPTCHA off content pages; put `/checkout/` and `/account/` behind auth,
 because user-triggered fetchers broadly ignore robots.txt.
13. **A catch-all 200 instead of a real 404 is a failure** - it breaks agent
 traversal and two separate audits.
14. **Send AI user-agent tokens only when the operator confirms authorization**,
 and read the result as unverified traffic, not as an audit of a bot you do
 not control.

## Output

`AGENT-READINESS.md`: Lighthouse version, `X/N` with the audit list, P0/P1/P2
findings each tied to the rule above, the access-policy table (bot → purpose →
robots decision → who decided it), and an explicit `not tested` list.

## Never ship

- A percentage where Lighthouse returns a fraction.
- `llms.txt` as the headline recommendation, or a "completeness score" for it.
- `Content-Signal` inside `User-agent: *` only.
- A `/.well-known/mcp.json` presented as a standard.
- Vendor facts quoted without the date the matrix was checked (60-day staleness
 threshold).
