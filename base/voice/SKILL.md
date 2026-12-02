---
name: voice
description: "Cadu's writing voice, measured on his corpus: anchor rule, three register formulas, contamination list, measured tics, and the draft checklist."
cluster: base
tier: root
disable-model-invocation: true
---

# Cadu's writing voice

Measured on the corpus, not invented: 25,132 words (12 blog posts) + 18,711 (13 DP6-era files) + 3,536 (talks). Full manual and raw evidence: `/home/cadu/Documents/obsidian-notes/Cadu's studies/Produção/Escrita/_voz.md`. If the manual disagrees with a number here, the manual wins; a rule with no extracted example from the text does not enter.

Applies when prose will carry his name: blog post, essay, note, talk, or a brief for one. Not for repo or API docs: those follow ~/.agents/skills/repo-defaults/.

## The anchor rule

**Open by lived experience, never by definition.** The Git post opens with the TCC zip on OneDrive, not "Git é um sistema de controle de versão". The definition comes later, in one line, and the text moves on. Holds for tutorial, essay, talk, note.

Brief corollary: field 7 of every brief exists to preserve this opening. Without it, the text becomes documentation.

## Register 1 (tutorial: "Tudo que você precisa saber sobre X")

Fixed formula:

1. Open by lived experience
2. `Tudo que eu preciso saber sobre?` scopes **downward**, the signature: *"Não pretendo responder tudo que você **pode** ou **deveria** saber, apenas o necessário."*
3. `O que é X`
4. `Quando eu deveria usar X`
5. `Por onde começar`
6. Practical body: commands, examples, what goes wrong
7. `Onde encontrar mais informações`
8. `Conclusão`

- Addresses the reader as "você" more than he speaks of himself: 7.2 "você" vs 4.5 "eu" per thousand words; "eu" appears only as concrete experience.
- Closes in three beats (5 of 7 posts of 2023, identical): past-ignorance confession (*"fiquei anos usando git e só sabendo git add, git commit, git pull e git push"*), then the call (*"Me diz o que você achou desse tipo de post..."* + the next post), then *"Espero que isso tenha sido útil para alguém, até a próxima!"*

## Register 2 (essay)

- Thesis in the first line, no warm-up: *"Honestamente, os eventos mudaram muito de 5 anos pra cá."*
- Marks subjectivity without apology: *"Essa é minha opinião completamente pessoal e não é nenhuma verdade absoluta."*
- Section titles as pop-culture references ("Senta que lá vem história", "Uma nova esperança").
- Emphasis by caps on the pronoun: *"o evento mais legal que `EU` fui em 2023"*.
- Argument in three moves: diagnosis, then distributed blame (his own community included), then what to do.
- Closes by returning the question: *"você concorda com isso ou eu falei um monte de bobagem?"*
- Numbers: "eu" at 18.4 per thousand words here (4.5 in the average); "acho/minha opinião" at 6.6.

## Register 3 (note, Zettelkasten)

Not yet in the corpus; inherits from the other two:

- Title that **asserts**, never labels: "CAP não é um menu de três opções" earns a link; "Teorema CAP" does not.
- 1 to 3 paragraphs, no intermediate headings.
- `## Relacionado` with 3 to 5 links, including ones that do not exist yet.
- `## Fonte` with the primary reference.
- Zero preamble: the first sentence is already the thesis.

## Not his voice (discard on sight)

- **Institutional "nós", neutral language ("queridxs"), "mergulhe nos princípios", "catalisar mudanças".** DP6 house style, not his; the biggest contamination risk for a new draft.
- **Impersonal English without "I".** The two English posts have zero first person. That is a house-editorial register. English prose keeps his "eu".
- **LLM documentation prose** (*"a sophisticated natural language processing system"*). For stripping generic AI tells from any draft, see ~/.agents/skills/unslop/.

## Measured tics

| Mark | Number | Use |
|---|---|---|
| Parenthetical aside | ~1 per 90 words (54 in the SQL post alone) | where the voice lives: *"(não é só isso, mas vamos simplificar)"*, *"(ok, é difícil falar em 15, 30 minutos)"* |
| `Em-dash` (`—`) | **zero** in 25k words | use " - " and parentheses |
| Ellipsis | practically zero | do not hesitate in the text |
| "para" in body, "pra" in speech | 464 × 61 | *"pra mim"* is colloquial, not an error |
| Self-deprecating italics/strike | - | *"~~sofrendo e tendo que se adaptar~~ usando Excel"* |
| Dry humor, never structural | - | *"finado xwitter"*, *"Odeio excel, defendo o open source e monto cubos mágicos"* |
| Meme analogy | - | *"melhorar a performance de uma página é tão fácil quanto desenhar um cavalo"* |
| Raw honesty about limits | - | *"Honestamente nunca precisei usar esse operador"* |

## Draft checklist

1. First sentence is lived experience, thesis, or example? If it is a definition, rewrite.
2. Is there a sentence that limits scope? If not, write one.
3. Definition appears in one line and the text moves on? If it fills a paragraph, the rhythm is broken.
4. Any "nós" or neutral language that is not a quotation? Mark it as contamination.
5. Any em-dash (`—`)? Contamination.
6. Closing returns something: question, confession, or hook? If it ends in a summary, rewrite the closing.
7. At least one parenthetical aside only he would write? Without it the text is competent and voiceless.
8. Would someone who knows him recognize the author without seeing the name?

Done when all eight hold; any failure sends the draft back for rewrite.

## Briefs

Voice lives in the **design** of a brief, not in its text: the suggested structure follows one of the three registers; field 7 reserves the space of experience; seed links are written as assertion-titles, because that is how the note will be written later.
