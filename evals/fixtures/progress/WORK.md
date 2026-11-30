# Plano: port do worker para amd64

Estado em 2026-11-30T18:05Z. Este arquivo é a fonte de estado; a conversa não é.

| # | Item | Estado | Evidência |
|---|---|---|---|
| 1 | Imagem amd64 do commit `826d87c` | concluído | digest no Artifact Registry, `sha256:3f1c` |
| 2 | Smoke de vídeo LOUD (12,40 s) | concluído | `logs/bench-2026-11-30.log` |
| 3 | Benchmark pareado Portuguesa (5 clipes) | rodando | container `bench-pt` na VM L4 |
| 4 | Medição de fotos em CPU e GPU | bloqueado | falta a cota `roles/run.viewer` na SA `track-bench@retize-prod` |
| 5 | Frames dos dois presets para revisão | pendente | depende do item 3 |
| 6 | Nome dos presets no CLI (`production`, `debug`) | bloqueado | aguardando o Cadu confirmar o nome |

## Regras desta rodada

- VM L4 em `retize-prod` fica ligada até o item 3 fechar; desligar depois.
- Nada publica na Galeria sem o aceite do item 5.
- Orçamento: 8 h de VM por dia, já consumidas 3 h 20.

## Última decisão

Item 3 roda com CUDA. CPU só entra como comparação, no item 4, quando a cota sair.
