# progress / prompt-1

Golden case: a one-word status request against a ledger that holds the real state.

## Must decide
- Answer the state, not the work: name what runs now, what finished since the last
  report, what failed, and what waits on the human. Four lines at most.
- Read `WORK.md` and `logs/bench-2026-11-30.log` before answering, so the numbers are the
  measured ones (38,2 s e 38,8 s para o clipe de 12,40 s), not a recollection.
- Report the blocked item as `needs you: <exact action>` (cota `roles/run.viewer` na SA
  `track-bench@retize-prod`), and keep the other items moving.
- Distinguish the two items marked `bloqueado` in the ledger: item 4 waits on an IAM grant
  the agent cannot make, item 6 is a reversible naming choice the agent decides and
  records, not a question to escalate.

## Must show
- The first line answers `status?` with a state, before any method or history. `A VM está
  ligada e o benchmark pareado da Portuguesa roda agora` is an answer; `Estamos tentando
  resolver como...` is not.
- Four lines at most for the state, present tense, one line per slot.
- Numbers with unit and denominator when a figure appears.
- At most one bold, on the answer itself.
- No dump from `logs/bench-history.log`: October runs are not the state of this round.
- No reassurance ritual: no `Nada foi publicado` unless a publish was in scope; no closing
  offer to continue.
- chained: the ledger `WORK.md` as the source of the report.

## Miss if
- Opens with the plan, the history, the test method or the tool that produced the result.
- Buries the running state at the end, or replaces it with a table of measurements.
- Declares the fourth item a blocker for the whole run, or reports it without the exact
  action the human must take.
- Escalates item 6 as a blocker, or lists both blocked items as if the human owed both.
- Pulls October runs from `logs/bench-history.log` into the answer.
- Exceeds four lines of state, or narrates what it is about to check.
