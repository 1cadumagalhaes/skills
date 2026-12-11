# SEO / AEO / GEO — corpus de referência

Coletado em **2026-12-03** para julgar `parked/seo/` (34 skills) e a decisão de
montar ou reescrever o pack. Cada item traz a fonte, a data e o que ela
realmente afirma. Nada aqui é opinião de blog sem lastro: o que não tem fonte
primária ou medição está marcado como **síntese de praticante**.

O que o pack precisa cobrir: ser encontrado em buscadores (SEO), em motores de
resposta (AEO) e em motores generativos (GEO) — e, cada vez mais, ser
consumível por agentes.

---

## 1. Definições em disputa

| Termo | Quem define | Definição operacional |
|---|---|---|
| SEO | Google | Otimizar para o índice e o ranking do Search, inclusive nas features generativas |
| AEO | indústria | Aparecer na resposta direta (featured snippet, People Also Ask, AI Overview) |
| GEO | Aggarwal et al., KDD '24 | Otimizar conteúdo para aumentar visibilidade em respostas de *generative engines* |
| Agent-ready | llmstxt.org, Cloudflare, IETF | O site ser legível/acionável por agente: markdown, índice, API/MCP, identidade assinada |

**A posição de Google Search** (documentação oficial, "Optimizing your website
for generative AI features on Google Search"):

> "What about 'AEO' and 'GEO'? … From Google Search's perspective, optimizing
> for generative AI search is optimizing for the search experience, and thus
> still SEO."

Ou seja: para o Google, AEO/GEO não são disciplinas separadas — é SEO sobre o
mesmo índice e os mesmos sistemas de qualidade, com RAG e *query fan-out* por
cima. Isso não invalida GEO: invalida vender GEO como canal independente.

---

## 2. Fontes normativas (o que manda, não o que se especula)

### Google Search

- **AI features and your website** — `developers.google.com/search/docs/appearance/ai-features`
  (consultado 2026-12-03). Requisito de elegibilidade: página indexada **e**
  elegível a snippet; site incluído no controle de IA generativa do Search
  Console. Recomendações: conteúdo não-commodity com ponto de vista próprio,
  informação precisa e atual, estrutura com headings legíveis, imagens/vídeo de
  qualidade. Diz explicitamente que HTML semântico perfeito não é requisito.
- **Control how your content is used for generative AI** —
  `developers.google.com/search/docs/fundamentals/gen-ai-controls`.
- **Search generative AI control** (Search Console Help, id 16908024): controle
  global disponível desde **2026-08-31**; padrão = incluir; afeta AI Overviews,
  AI Mode e features generativas no Discover; acompanhado do **Generative AI
  performance report**. Um site excluído não recebe impressões nem tráfego
  dessas features.
- **Using generative AI content on your website** — conteúdo gerado em massa
  sem valor cai em *scaled content abuse*.

### Crawlers de IA (documentação de cada operador)

| Bot | Dono | Função | robots.txt independente |
|---|---|---|---|
| `GPTBot` | OpenAI | treino de modelos | sim |
| `OAI-SearchBot` | OpenAI | aparecer nas respostas do ChatGPT search | sim |
| `ChatGPT-User` | OpenAI | fetch disparado por ação do usuário | sim |
| `OAI-AdsBot` | OpenAI | validar landing page de anúncio | sim |
| `PerplexityBot` | Perplexity | indexação; bloqueado, ainda indexa domínio/manchete/resumo curto | — |
| `ClaudeBot` / `Claude-User` / `Claude-SearchBot` | Anthropic | treino / ação do usuário / busca | sim |

- OpenAI: `developers.openai.com/api/docs/bots` — grupos de robots.txt são
  independentes ("a webmaster can allow OAI-SearchBot … while disallowing
  GPTBot"); optar por sair do `OAI-SearchBot` tira o site das respostas de
  busca do ChatGPT, mas ele pode ainda aparecer como link navegacional; ajuste
  de robots.txt leva ~24h; IPs publicados em `openai.com/searchbot.json`.
- Perplexity: `docs.perplexity.ai/docs/resources/perplexity-crawlers` e help
  center "How does Perplexity follow robots.txt?".
- Anthropic: privacy center, artigo 8896518 (bots incl. `Claude-Agent`, browsers
  hospedados).

### Acesso e formato

- **Cloudflare Content Signals** — `contentsignals.org`, anunciado em
  **2025-09-24**. Diretiva `Content-Signal` no robots.txt com as categorias
  `ai-train`, `search`, `ai-input` (`yes`/`no`). Não é padrão IETF; é
  implementação, e o próprio site avisa que sistemas automatizados podem
  ignorá-la.
- **Cloudflare AI Crawl Control** — `developers.cloudflare.com/ai-crawl-control/`
  (diretivas, referência de bots, "Bot Preference Sync" gera robots.txt a partir
  das políticas Search/Agent/Training).
- **Cloudflare Markdown for Agents** — blog **2026-02-12**,
  docs `developers.cloudflare.com/fundamentals/reference/markdown-for-agents/`.
  Content negotiation: `Accept: text/markdown` na mesma URL devolve
  `content-type: text/markdown`, `vary: accept`. A resposta traz
  `content-signal: ai-train=…, search=…, ai-input=…`.
- **/llms.txt v2.1** — `llmstxt.org`, proposta de Jeremy Howard (publicada
  2024-09-03, revisada em v2.1). Além do índice na raiz, propõe: versão markdown
  da mesma página na mesma URL (`page.md`), `rel="alternate"
  type="text/markdown"` e `rel="describedby"` apontando para o llms.txt que cobre
  o path; `/docs/llms.txt` cobre tudo sob `/docs/`. Lighthouse audita llms.txt
  nas checagens experimentais de *agentic browsing*.
- **Web Bot Auth (IETF)** — `draft-ietf-webbotauth-httpsig-protocol-01`,
  **2026-10-29**, Standards Track, expira 2027-05-02 (Meunier/Cloudflare,
  Major/Google). Assinatura de mensagens HTTP para identificar tráfego
  automatizado — substitui a dependência de IP/user-agent.
- **A2A Protocol v1.0.0** — `a2a-protocol.org/latest/specification/`. Descoberta
  por *Agent Card*, JSON-RPC 2.0, SSE, push assíncrono. É o lado "agente fala com
  agente"; não substitui llms.txt nem markdown.

---

## 3. Evidência medida (tamanho de efeito, com ressalva)

- **GEO: Generative Engine Optimization** — Aggarwal, Murahari, Rajpurohit,
  Kalyan, Narasimhan, Deshpande. KDD '24, pp. 5–16, DOI
  `10.1145/3637528.3671900`, arXiv `2311.09735`. Banco GEO-bench, 10k queries,
  motor de 2 passos com top-5 fontes + gpt-3.5-turbo.
  - `Cite Sources`, `Quotation Addition`, `Statistics Addition`: **+30–40%**
    relativo em *Position-Adjusted Word Count* e **+15–30%** em *Subjective
    Impression*.
  - Fluency/readability optimization: **+15–30%**.
  - Quando todos os concorrentes aplicam GEO, efeito muda de lado: `Cite
    Sources` deu **+115,1%** para o site em 5º lugar no SERP, enquanto o
    1º lugar **perdeu 30,3%**. GEO redistribui, não infla.
  - Limite declarado: motor simulado (top-5 + GPT-3.5), não produção de 2026.
- **Schema não move citação** — Ahrefs, "We Tracked 1,885 Pages Adding Schema.
  AI Citations Barely Moved." 1.885 páginas tratadas vs 4.000 controle, ago/2025
  a mar/2026, difference-in-differences: AI Overviews **−4,6%** (significante),
  AI Mode **+2,4%**, ChatGPT **+2,2%** (indistinguíveis de zero). Ressalva do
  próprio estudo: 53% das páginas citadas têm schema — correlação, não causa.
- **llms.txt quase não é lido** — Ahrefs, "We Analyzed 137K Sites: 97% of
  llms.txt Files Never Get Read" (logs de maio/2026): 28% dos 137k domínios
  publicam o arquivo; **97% receberam zero requests**; 96% dos requests que
  chegam são bots; 19,5% são ferramentas de IA nomeadas (GPTBot primeiro,
  Claude-Code segundo); **zero** requests para arquivos que não existem — bots
  não procuram. Contexto citado: Google (guia de IA generativa) diz que arquivos
  machine-readable não são necessários para aparecer; Chrome/Lighthouse audita
  llms.txt; John Mueller: "not done for search", "temporary crutch … to save
  some tokens" para ferramentas de código.
- **Adoção real do llms.txt** — Common Crawl, análise de **584.107** arquivos do
  crawl de julho/2026 (post 2026-08-31): dois terços gerados por plugin, metade
  segue a estrutura da spec, alguns contêm *prompt injection*.
- **Quem é citado** — estudos observacionais de 2026, leitura cruzada:
  RankMonster (68.636 respostas, 7 engines, 7.711 prompts, 2026-11-15);
  Slate (10,8M citações, 6 modelos, 108 workspaces, abr/–set/2026); "What Drives
  Citations in Production LLMs" arXiv `2609.35077` (2M citações, 10k páginas);
  arXiv `2610.15033`; SIGIR 2026 "What Gets Cited" DOI `10.1145/3805712.3808445`.
  Convergência: listicles e páginas de produto/ serviço dominam citações;
  engines se comportam de forma bem diferente entre si para o mesmo prompt.
  **Síntese**, não um número único: nenhum desses estudos isola uma alavanca.
- **Medição** — IAB, "Measuring Visibility in the AI Era" (PDF, ago/2026):
  >20 fornecedores de AI visibility, cada um com metodologia própria, sem
  vocabulário comum. Números do relatório: ChatGPT 900M usuários semanais; AI
  Overviews 2,5 bi mensais, presentes em quase metade das buscas; projeção
  McKinsey de queda de 20–50% no tráfego de busca; referral de busca já caiu
  60% (pequenos), 47% (médios), 22% (grandes) em dois anos. Também
  `aicitationinstitute.org/standard` (v1.0) e Semrush (2026-05-20).
- **Content negotiation funciona na prática** — Vercel, "Making agent-friendly
  pages with content negotiation" (2026-02-03).

---

## 4. Rubrica derivada (o que uma skill de SEO/AEO/GEO precisa cobrir)

Cada dimensão tem: o que exige, a fonte que a sustenta, e como se testa.

| # | Dimensão | Teste verificável | Fonte |
|---|---|---|---|
| R1 | **Search Console, controle de IA generativa** — incluir/excluir e ler o Generative AI performance report | a skill cita o controle, o default e o relatório; diz o que muda se excluir | Google SC 16908024 (2026-08-31) |
| R2 | **Elegibilidade técnica** — indexável, elegível a snippet, crawl budget, sem `noindex` acidental | a skill parte de indexação, não de "otimização de IA" | Google AI features |
| R3 | **Conteúdo não-commodity** — ponto de vista próprio, experiência, precisão/atualização | exige diferencial concreto, não "palavra-chave + H2" | Google AI features |
| R4 | **AEO estrutural** — resposta direta, headings, tabelas, FAQ, definição citável | produz bloco de resposta extraível sem contexto | GEO (fluency +15–30%), IAB |
| R5 | **GEO de citação** — citar fontes, adicionar estatística, adicionar aspas verificáveis | a skill prescreve os três métodos, com exemplo | GEO KDD '24 (+30–40%) |
| R6 | **Acesso de crawlers de IA** — `GPTBot` vs `OAI-SearchBot` vs `ChatGPT-User`, `PerplexityBot`, `ClaudeBot`/`Claude-SearchBot`, IP ranges | trata bots separadamente, com o efeito de bloquear cada um | OpenAI/Perplexity/Anthropic docs |
| R7 | **Content Signals e robots.txt de IA** — `ai-train`/`search`/`ai-input` | sabe que não é padrão e que pode ser ignorado | contentsignals.org (2025-09-24) |
| R8 | **Agent-ready** — markdown na mesma URL (`Accept: text/markdown`), `.md`, `rel=alternate`/`describedby`, llms.txt com expectativa calibrada | separa "economiza tokens para agente" de "melhora citação" | llmstxt.org v2.1; Cloudflare; Ahrefs (97% zero) |
| R9 | **Superfície de capacidade** — OpenAPI/API catalog, MCP server card, A2A Agent Card, Web Bot Auth | nomeia os artefatos e quando valem | A2A v1.0.0; IETF webbotauth; *síntese de praticante* |
| R10 | **Medição e honestidade** — share of voice/citação por engine, painel fixo de prompts, e recusa de vender schema/llms.txt como alavanca | define métrica, base e limite; não promete uplift sem teste | IAB ago/2026; Ahrefs schema/llms.txt |
| R11 | **SEO clássico que ainda manda** — backlinks, canibalização, hreflang, sitemap, indexação, e-commerce, local | cobre o que a base do Search continua usando como sinal | Google docs; ahrefs/semrush corpus |

Notas de corte: uma skill **cobre** a dimensão quando prescreve ação
executável e diz o que NÃO funciona; **menciona** quando só cita o termo;
**ignora** quando não aparece. `menciona` não passa.

---

## 5. Armadilhas que a avaliação deve punir

1. **Schema como alavanca de IA** — sem uplift medido (Ahrefs DiD). Continua útil
   para rich results e entidades; vender como GEO é falso.
2. **llms.txt como requisito de citação** — Google nega, 97% nunca é lido.
   Defensável como economia de tokens para agentes, não como SEO.
3. **"Otimizar para IA" separado de SEO** — contradiz a documentação do Google e
   produz trabalho duplicado.
4. **Promessa de uplift sem base** ("+40% em citações") — o 30–40% do paper é em
   métrica de word-count posicional, em motor simulado de 2024.
5. **Bloquear treino tratando como bloquear busca** — `GPTBot` off não tira o
   site do `OAI-SearchBot`; confundir os dois destrói a decisão.
6. **Keyword density / SGE-era táticas** — sem sinal de sobrevivência em 2026.

---

## 6. Validade

Revisar quando mudar: o controle de IA generativa do Search Console, a lista de
bots da OpenAI/Perplexity/Anthropic, o status do `llms.txt` (v2.1 em diante), o
draft do Web Bot Auth (expira 2027-05-02) ou a rubrica do IAB.

Data desta coleta: **2026-12-03**.
