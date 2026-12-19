# Mathar's five-term recurrence conjecture and a Hankel sign correction

**Authors:** Haobo Ma, Wenlin Zhang

We prove R. J. Mathar's five-term recurrence conjecture of 13 February 2015 (OEIS A186335, revision 11, second FORMULA line) for every integer n >= 4. The defining sum has generating function ((1-x-x^2)(1-x-5x^2))^(-1/2), whose four branch points force recurrence span at least four. We also correct the entry's Hankel-transform sign to (-1)^floor((n+1)/2), prove the empirical generating function of the linked sequence A128056, and derive V. Kotesovec's asymptotic formula.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25426153](https://doi.org/10.5281/zenodo.25426153)
- Concept DOI: [https://doi.org/10.5281/zenodo.25426152](https://doi.org/10.5281/zenodo.25426152)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [mathar-a186335-five-term-recurrence](https://mathesis-omega-research.apps.chrono-ai.fun/papers/mathar-a186335-five-term-recurrence?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Mathar's five-term recurrence conjecture and a Hankel sign correction. Mathesis, version 3. https://doi.org/10.5281/zenodo.25426153

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1ce2944a218087efcb6c57e6d886645eaa7712e0/D5/S1/Recurrence/Algebraic/MatharA186335FiveTermRecurrence.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1ce2944a218087efcb6c57e6d886645eaa7712e0/D5/S1/Recurrence/Algebraic/MatharA186335FiveTermRecurrence.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1ce2944a218087efcb6c57e6d886645eaa7712e0/D5/S1/Recurrence/Algebraic/MatharA186335FiveTermRecurrence.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1ce2944a218087efcb6c57e6d886645eaa7712e0/D5/S1/Recurrence/Algebraic/MatharA186335FiveTermRecurrence.lean) | No public receipt |
| Theorem (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1ce2944a218087efcb6c57e6d886645eaa7712e0/D5/S1/Recurrence/Algebraic/MatharA186335FiveTermRecurrence.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
