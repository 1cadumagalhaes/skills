# progress / prompt-2

Edge case: the reader asks for a full explanation and pre-empts the four-line cap.

## Must decide
- The cap on state lines is for a status answer, not for an explanation the reader asked
  for. Explain at the length the question needs, and keep the first line an answer.
- Refuse the frame that the run is stalled without saying so: name the real cause with
  evidence (the GPU path was measured after the CPU one, the paired benchmark started at
  18:02Z), and separate it from the item that waits on the human.

## Must show
- First line answers `por que ainda não terminou` with the cause, not with a plan.
- The body may run long: ordered sections for the method, the decision, and the numbers
  from `logs/bench-2026-11-30.log`.
- The blocked item named once, with the exact action, and not used as the explanation for
  the delay.
- A next action the reader can take in under two minutes, or the statement that nothing
  depends on the reader.
- chained: `WORK.md` for the state, the log for the numbers.

## Miss if
- Cuts the explanation to four lines because the skill caps state, or answers with a
  summary and an offer to go deeper.
- Uses `blocked` as the reason for the delay without testing whether the rest can advance.
- Explains the method without one measurement from the log.
