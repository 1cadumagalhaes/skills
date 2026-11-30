# Comunicação em trabalho longo: o que a thread 3ca46ea4 mostra

Corpus: thread `3ca46ea4-7dfc-490b-9982-585cadbac0c3` ("Refactor - execuções", projeto
olorin, ambiente fleet-a1), 24 a 30 de novembro de 2026. 1056 mensagens com texto: 536
do agente, 294 humanas (mais 226 notificações de delegação geradas pelo harness).

Números medidos no corpus:

| Medida | Valor |
|---|---|
| Mensagens do agente | 536 |
| Mediana de tamanho | 715 caracteres |
| p90 / máximo | 1380 / 10651 |
| Mensagens com negrito | 436 (81%) |
| Abrem com "Vou ..." | 30 (29 delas com menos de 400 caracteres: anúncio puro) |
| Mencionam bloqueio | 95 |
| "Nada foi publicado" | 23 |
| "Você tem razão" | 12 |
| Mensagens humanas com "continue/continua" | 35 de 294 (12%) |
| Mensagens humanas com "por que / qual é o problema" | 21 |
| "o que falta" | 8 |
| "estamos prontos / terminamos / acabou" | 10 |

O denominador importa: 12% das mensagens humanas da thread existem só para empurrar
o trabalho adiante, e 8 só para perguntar o que falta. Isso não é custo de modelo, é
custo de forma da resposta.

## Corpus

```sql
select message_id, role, created_at, payload_json
  from orchestration_v2_projection_messages
 where thread_id = '3ca46ea4-7dfc-490b-9982-585cadbac0c3'
 order by created_at, message_id;
```

O dump fica fora do repo, em `~/.cache/t3-thread/3ca46ea4/`.

## Gaps, com evidência

### 1. A resposta não vinha na primeira linha

`[48] "e ai?"` recebeu 2823 caracteres começando por "A drenagem completa dos 74 assets
restantes da Portuguesa foi concluída...". A pergunta era estado, a resposta foi
relatório.

O caso extremo é `[503] "status?"`, que recebeu uma tabela de benchmark de bordas
persistentes contra movimento. O estado real estava na última linha: "O desligamento
da VM ainda não foi confirmado".

O agente aprendeu tarde: as respostas dos dias 27 a 30 abrem com "**Não.**", "**Sim,
para avançar com a correção.**". É a forma certa, e ela podia ter sido regra desde o
começo.

### 2. Anúncio de intenção no lugar de execução

29 mensagens curtas são só "Vou ...". Exemplos: `[176] "Falta o canário real. Vou seguir
com o escopo que combinamos..."`, `[245]`, `[256]`.

O leitor respondeu três vezes para isso: `[458] "não pare pra falar 'o próximo passo é'.
simplesmente FAÇA."`, `[460] "seja claro. você continua enrolando."`, `[462] "isso não
responde minha pergunta. você disse que faria uma preparação offline e disse que não
fez."`.

### 3. Confissão no lugar de estado

`[297] "Eu parei antes do boot, mas podia ter avançado na checagem do último
desligamento..."` responde "por que está parado" com autoanálise. `[939] "Eu não fiz o
benchmark que você pediu. Liguei e desliguei a VM sem rodar o processamento."` faz o
mesmo, e o leitor já sabia. O que faltava era o estado e o próximo movimento.

"Você tem razão" aparece 12 vezes, sempre antes da informação.

### 4. Bloqueio falso

`[217] "Que bloqueio?"` e `[489] "estamos com 2 blocks que não são reais e você não está
lidando com eles"`. Um bloqueio declarado sem o teste "alguma parte avança sem o
humano?" transfere ao leitor uma triagem que era do agente. 95 mensagens mencionam
bloqueio; o leitor teve de contestar pelo menos duas.

### 5. Despejo de detalhe irrelevante

`[519] "por que o worker não tem ffmpeg? ... Listar scripts aleatórios não acrescenta
nada"`, `[446] "não me importa nenhum caso histórico. quero saber o resultado agora."`,
`[463] "pode fazer um plano de verdade ao invés dessa ineficiência?"`.

### 6. Evidência ausente quando pedida

`[451] "eu só acredito em qualquer falha se você me mostrar o problema em um frame
real. e números de velocidade deveriam ter sido guardados em todas as execuções feitas
até agora"`. `[453] "meça os tempos ... quanto realmente é gasto em processamento, por
etapa"`. A medição existia depois de insistência, não como parte do relatório.

### 7. Estado que não sobrevive à conversa

`[862] "qual foi o ultimo status em que paramos?"`, `[717] "o que falta? olorin está
atualizado?"`, `[881] "histórico e memória deveriam ser o suficiente pra recuperar
qualquer coisa"`. Quando o estado mora só na prosa, ele se perde na mensagem seguinte.

### 8. Negrito como decoração

81% das mensagens usam negrito, muitas com quatro ou cinco realces por parágrafo. Com
tudo destacado, nada é destaque. O mesmo vale para o ritual de tranquilização: "Nada
foi publicado" em 23 mensagens, inclusive quando nada poderia ter sido publicado.

### 9. Repetição de pergunta como sinal

O leitor perguntou estado, falta e prontidão em dezenas de turnos. Cada repetição é uma
resposta anterior que não fechou. O mesmo vale para "por que está lento", perguntado em
dias seguidos (`[499]`, `[501]`, `[502]`) sem que a causa virasse uma correção com dono
e prazo.

## Regras derivadas

1. Primeira linha responde a pergunta literal: sim, não, o número, o estado.
2. Pergunta de prontidão recebe lista de gates com passa/falha, não história.
3. Número carrega unidade e denominador.
4. Estado em quatro linhas: rodando, último concluído, falhou, espera por você.
5. Relatar o que mudou desde a última mensagem, não o plano de novo.
6. Toda afirmação de velocidade, qualidade ou cobertura carrega a medição.
7. Turno nunca só anuncia trabalho.
8. Responder o que já se sabe responder; decidir o reversível e registrar a premissa.
9. Turno termina com o trabalho andando ou com dependência externa nomeada.
10. Antes de escrever bloqueado, testar se alguma parte avança sem o humano.
11. Bloqueio nomeia ação exata, quem faz, e o que retoma.
12. Check que você conserta é trabalho, não bloqueio.
13. Correção em uma oração, depois estado e fix já rodando.
14. Mandado agir, agir naquele turno.
15. Apontar o artefato (path, linha, thread, frame), não a transcrição.
16. Três itens, ou o motivo na mesma linha.
17. Tranquilização só quando o fato poderia ter acontecido.
18. Estado mora no ledger, atualizado no turno em que muda.

Essas regras viram a skill `process/progress`, com a bateria em `evals/progress/`.
Higiene de prosa (negrito decorativo, emenda, vocabulário de IA) continua em `unslop`
e não se repete aqui.
