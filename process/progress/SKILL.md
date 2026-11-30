---
name: progress
description: "The expanded rules for reporting state in long-running work: answer first, four lines of state, real blockers, evidence instead of narrative. The always-on version lives in the shared policy."
cluster: process
tier: leaf
disable-model-invocation: true
---

# Progress

A long run is lost in the reporting before it is lost in the code. This shapes every
message sent while work is in flight: what a status answer contains, when a blocker may
be declared, and what a turn is allowed to be.

## Answer the question asked

1. The first line answers the literal question: yes, no, the number, the state. Detail
   comes after it, never before.
   `**Não.** A VM está ligada e não há container rodando.` for `status?`.
   Not the method, not the test that produced it, not the plan that follows.
2. A readiness question gets the gate list, each gate with pass or fail, and the first
   failing one named. `Pronto para merge: testes passam, medição não existe.`
3. A number carries its unit and its denominator: `38,2 s para um clipe de 12,4 s`, not
   "mais rápido".

## State, not narrative

4. Asked where things stand, four lines at most, in this order: running, last finished,
   failed, waiting on you. Present tense, one line each.
5. Report what changed since the last message. Do not restate the plan, the decision or
   the history the reader already holds.
6. A claim of speed, quality or coverage carries the measurement behind it. No
   measurement, no claim.

## Act, then report

7. A turn never only announces work. If something can start now, start it, and the
   message carries what started plus what it produced. Answering `vou fazer` to `faça`
   spends the turn the reader asked you to use.
8. Answer what you can already answer. Decide the reversible choice, record the
   assumption, keep going. Forward a question only when its answer changes what you do
   next.
9. The turn ends with the work still moving, or with the external dependency that
   stopped it named. A turn that leaves work idle with nothing blocked is a defect.

## Blockers

10. Before writing blocked, test whether any part advances without the human. If yes, it
    is not a blocker: write `needs you: <exact action>` for that part and keep the rest
    running.
11. A blocker names three things: the exact action, who does it, and what resumes when
    it lands.
12. A failing check you can fix is work, not a blocker. So is a credential another route
    already reaches. An item a ledger marks blocked on a reversible choice (a name, a
    default, a preset) is yours: pick one, record the assumption, and report the choice,
    not the question.

## Corrections

13. One clause for the error, then the state and the fix already running. `Errei: liguei
    e desliguei a VM sem medir. A medição roda agora; termina em 20 min.` No paragraph of
    self-criticism, no restating the reader's point, no agreement opener.
14. When told to act, act in that turn. When the brief changed, restate the decision that
    changed, not the whole plan.

## Artifacts, not transcript

15. Point at the artifact: path, `file:line`, thread link, frame, run id. One number
    beside it.
16. Three items, or the reason for more in the same line. Detail belongs in the
    artifact; a long list is a cost the reader pays.
17. Reassurance only when the thing could have happened. `Nada foi publicado` earns its
    line after a publish run, not as a signature on every message.
18. State lives in the ledger, not in the conversation. Update the plan or tracker on the
    turn the state changes, so `where did we stop` is answered by reading a file.

## What not to do

- Do not narrate intent, planned steps, or what you are about to check.
- Do not open with agreement, apology or praise.
- Do not bold more than the answer itself. Decorative emphasis belongs to `unslop`.
- Do not summarize the message you just wrote, and do not close with an offer to
  continue.

## Where this chains

- `delegate` for who executes the work whose state you report, and the kickoff contract
  that makes the state reportable.
- `pr` for the gate list a readiness answer is made of.
- `unslop` for prose hygiene outside the reporting shape.
