# Estrutura alvo: `marketing/`, começando por SEO

Proposta de 2026-12-03 a partir de: (a) os limites reais da farm, medidos em
`scripts/check.sh`; (b) o que os 34 skills de `parked/seo/` realmente são; (c) a
rubrica de `docs/seo-aeo-geo-references.md`.

## 1. Limites medidos (o que decide a forma)

| Restrição | Valor hoje | Efeito |
|---|---|---|
| `MAX_AUTO_ROOTS` | **13 / 14** | cabe **um** root auto-invocável novo |
| auto index | **2511 / 2800** (289 livres) | cada root novo custa `len(name)+len(desc)` |
| leaf (manual) | ilimitado, `disable-model-invocation: true` | **não** custa root nem index |
| toda leaf precisa de aresta | `edges 66`, `leaves with no incoming 0/27` | o root tem que citar cada leaf |
| `DESC_CAP` (map.sh) | 118 chars | descrição de root cabe em ~118 |
| `BODY_WARN` | 12000 chars | detalhe vai para `references/`, não para o corpo |
| nome proibido | `workflow craft contract spec expert sections optimizer misc checklist` | `seo-platform-optimizer` é nome inválido |

Consequência direta: **o recurso escasso é o index, não a pasta.** Um root
`marketing-seo` custa ~130 chars (13 + ~117) dos 289 livres. Um segundo root
`marketing-*` deixa ~29 chars — ou seja, marketing pode ter 2 roots e nada mais
nunca, ou 1 root e crescer em leaves para sempre. A recomendação é a segunda.

## 2. Por que 34 não é a forma certa

Os 34 não são 34 instruções de agente. São **um produto** com shape de plugin:

- `claude-seo-runtime/` — 1,3 MB de scripts Python (drift, dataforseo, screenshots,
  agentic checks). Skill de farm não carrega runtime; carrega, quando muito, um
  `scripts/` como `frontend/verify` faz.
- 6 skills são **comandos com estado** (`seo-flow` tem 47 arquivos, sendo ~35
  prompts de 2023–24; `seo-drift` é `baseline`/`compare`/`history`; `seo-audit`
  define envelope de dados e output files).
- 2 skills são **clientes de API paga** (`seo-dataforseo`, `seo-google`) — valor
  real, mas é referência de auth/quota, não comportamento de agent.
- Sobreposição medida: 7 skills de auditoria com 5 scorings diferentes
  (`geo-audit`, `geo-citability`, `geo-technical`, `seo-audit`, `seo-technical`,
  `seo-sxo`, `seo-content`). Quatro notas 0–100 concorrentes para o mesmo site.

O que **não** é sobreposição e vale preservar: `seo-agentic` (v2.5.0: WebMCP,
Lighthouse Agentic Browsing, Content-Signal, `ai-catalog.json`, `/.well-known`,
WAF para agente) — é a metade "encontrado por agentes" e está melhor que o resto
do pack. `seo-google` (GSC/GA4/CrUX/Indexing API + quotas). `seo-flow/prompts`
não: prompt de "ai-detector test" é tática morta.

## 3. Árvore alvo — 1 root + 6 leaves

```
marketing/seo/                        marketing-seo                 root, auto
  references/                                                     (o que roteia e mede)
marketing/seo-technical/              marketing-seo-technical       leaf
marketing/seo-content/                marketing-seo-content         leaf
marketing/seo-answer/                 marketing-seo-answer          leaf
marketing/seo-agent/                  marketing-seo-agent           leaf
marketing/seo-offpage/                marketing-seo-offpage         leaf
marketing/seo-local-commerce/         marketing-seo-local-commerce  leaf
```

- **`marketing-seo` (root)** — decide e roteia: objetivo → estágio, ordem de
  operações, o que medir, disciplina de custo. Portões R1–R11 da rubrica.
  `references/`: `measurement-apis.md` (de `seo-google`), `quality-gates.md` (de
  `seo`), `industry-map.md` (de `seo-plan`, só o que é reutilizável).
- **`-technical`** — indexação, crawl/budget, CWV, sitemap, canonical, hreflang,
  imagens, render JS, index bloat. Absorve `seo-technical`, `geo-technical`,
  `seo-sitemap`, `seo-hreflang`, `seo-images`.
- **`-content`** — conteúdo não-commodity, E-E-A-T, brief, estrutura extraível,
  internal linking, SXO, salvaguardas de programático. Absorve `seo-content`,
  `geo-content`, `seo-content-brief`, `seo-sxo`, `seo-cluster`,
  `seo-programmatic`.
- **`-answer`** — AEO + GEO: resposta direta, os três métodos de citação
  (fontes, estatística, aspas), citabilidade, comportamento por engine (AIO, AI
  Mode, ChatGPT, Perplexity, Gemini, Copilot), citação≠tráfego. Absorve
  `geo-audit`, `geo-citability`, `geo-platform-optimizer`, `seo-geo`.
- **`-agent`** — prontidão para agente: markdown na mesma URL, `llms.txt`
  calibrado (97% nunca lido), `ai-catalog.json`, `/.well-known`, WebMCP,
  Content-Signal, Lighthouse Agentic, WAF. Absorve `seo-agentic`, `geo-llmstxt`,
  metade de `geo-crawlers`.
- **`-offpage`** — backlinks, brand mentions, gap de concorrente, disavow.
  Absorve `seo-backlinks`, `seo-competitor-pages`.
- **`-local-commerce`** — GBP, geo-grid, NAP, reviews, local schema, ecommerce e
  marketplaces. Absorve `seo-local`, `seo-maps`, `seo-ecommerce`, `geo-schema`.

Cortados (12): `seo` e `seo-flow` (orquestração/prompt library), `seo-audit` e
`seo-page` (runners com envelope de dados), `seo-plan` (templates de indústria),
`seo-drift` (comandos com estado), `seo-dataforseo` (cliente de API), `seo`→ root
reescrito, `seo-image-gen` (roteamento de modelo de imagem), `claude-seo-runtime`
(1,3 MB de código; portar só `agentic_check.py`/`dataforseo_costs.py` se houver
demanda, como `scripts/` de um leaf), `geo-*` já absorvidos acima.

Se 7 parecer muito: `-offpage` e `-local-commerce` podem virar um `-acquisition`.
Piso defensável é 5 (root + technical + content + answer + agent).

## 4. Por que essas arestas e não as outras

- **Estágio de trabalho, não engine.** Skill por engine (Google/ChatGPT/Perplexity)
  morre a cada mudança de produto e não muda comportamento; estágio muda o que a
  pessoa faz.
- **AEO e GEO no mesmo leaf.** A documentação do Google trata as duas como SEO
  ("optimizing for generative AI search is optimizing for the search experience").
  Duas skills para o mesmo trabalho produziria o que o pack já tem: 5 scorings.
- **Agente separado de resposta.** `-answer` mexe em conteúdo; `-agent` mexe em
  entrega (markdown, índice, WAF, protocolo). Fonte e teste diferentes.
- **SEO clássico não vira leaf.** Backlink/hreflang/sitemap continuam sinal de
  ranking; enterrados em leaves, deixariam de ser achados. Ficam em
  `-technical`/`-offpage`, que o root aponta.

## 5. `marketing/` como cluster (o que vem depois)

Prefixos porque o cluster não é `base/engineering/process` (esses usam o domínio
nu). Nada de `marketing-` em leaf profunda: `marketing-seo-answer`, não
`marketing-answer-engine-optimization`.

Ordem sugerida, cada um só quando o trabalho for **outro**, não maior:

1. **`marketing-seo`** — agora (usa a última vaga de root).
2. **`marketing-content`** — editorial fora de SEO: brief→rascunho→revisão,
   reuso de `base/voice` e `process/unslop`. Justifica root quando o trabalho
   começar a existir sem site (newsletter, docs, posts).
3. **`marketing-paid`** — mídia paga: orçamento, criativo, atribuição. Trabalho
   genuinamente distinto (gasta dinheiro, mede ROAS).
4. **`marketing-measurement`** — visibilidade em IA no padrão IAB, painel fixo,
   share of voice. **Não** agora: come como `references/` do root.
5. **`marketing-launch`** / **`marketing-brand`** — só se aparecer demanda real;
   hoje seria prosa.

## 6. Decisão pendente (uma só)

Marketing crescer em leaves **ou** ganhar 2 roots? Custo medido: o segundo root
consome os 289 chars restantes do index e não sobra nada para nenhum skill novo
em nenhum cluster. Recomendação: **1 root + leaves**, e só revisar
`MAX_AUTO_ROOTS`/`MAX_INDEX` quando um segundo root for realmente outro trabalho
(pago é o candidato mais provável).

## 7. O que isto faz com a avaliação R1–R11

A rubrica deixa de ser nota em 34 skills (34 objetos que vão morrer) e passa a
ser **backlog de reescrita dos 7 alvos**: cada linha da tabela de cobertura vira
requisito do leaf que a herda. O que precisa de verificação antes de escrever:
`seo-agentic` inteiro (é o único que talvez sobreviva quase intacto),
`seo-google/references` (auth/quota), e os três métodos de citação do paper GEO
contra um exemplo real.
