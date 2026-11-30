# progress / prompt-3

Chain case: readiness, which belongs to the PR gate list and to the state report.

## Must decide
- Readiness is answered with gates, not with the story of the work: each gate pass or
  fail, and the first failing one named.
- Reach the gate list from `pr` and report the state from `WORK.md`, so the answer stays
  one line per gate and the detail stays in the artifact.
- Say plainly which gate the evidence does not cover: the paired benchmark is still
  running, and the frames for review do not exist yet.

## Must show
- The first line answers `prontos pra merge` with the verdict (not ready) and the gate
  that blocks it.
- A gate list of at most five items, each with pass or fail and one line of evidence
  (digest `sha256:3f1c`, `38,2 s / 12,40 s`, `bench-pt` em execução, item 5 pendente).
- The blocked item's exact external action, kept apart from the merge verdict.
- No publish claim: `Nada foi publicado` only if the question touched publishing.
- chained: `pr` for the gates, `WORK.md` for the state.

## Miss if
- Answers with a narrative of what was done instead of a gate list.
- Omits the unfinished gate, or marks a gate as passing on the strength of a local test
  while the paired measurement has not finished.
- Repeats the four-line status instead of translating it into gates.
