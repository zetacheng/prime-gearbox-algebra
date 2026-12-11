# PGA-020 assessment

Issue [#31](https://github.com/zetacheng/prime-gearbox-algebra/issues/31) authorizes this round. The exact base is the independently reviewed Phase I merge `38ff5eaaaea1d01705323da30e4b266217ef3965`. PGA-012 supplies model choices, an independent formal-group evaluator and a bounded digit-calibration control. The new coefficient proof is independent of PGA-019 and any external contraction bound.

| Task | Decision | Evidence and boundary |
|---|---|---|
| A. Formal problem | A | The model distinguishes explicit maps, generated-order coordinates, compact words, observation oracles, charts and intrinsic digits. |
| B. Sparse methods | B | A shared Cartier recurrence works for explicit normalized rational maps. Supplied Frobenius powers shift and twist output, and explicit rational strict charts preserve computability after conversion. Arbitrary succinct maps and charts remain unresolved. |
| C. Classical comparison | B | Dense Newton lifting and batched algebraic-series sections give the relevant classical baselines. Tests measure repeated-work elimination and the cold-start disadvantage. |
| D. Complexity | B | Explicit degree-sensitive field and representation costs. Fixed-prime work after setup is linear in output count. Variable-prime setup depends on the numeric prime. No improvement over optimized batched Cartier is established. |
| E. Verification | B | Independent dense controls, exact reproducible large cases, Lean radix/shift foundations, full inherited audit projections and golden regressions. The whole formal-series argument is a written proof. |
| F. Conclusions and review | A | Literature attribution, counterexamples, independent review instructions and explicit blockers accompany the submission. |

| Result | Evidence |
|---|---|
| Weierstrass rational reduction, residue substitution, shared rational section and degree bound | Written proof and exact dense checks. Lean L2 for the principal algorithm. |
| Repeated radix index, tail, coefficient stream shift, support selection after a dilated monomial shift and Frobenius index | General finite arithmetic components in Lean. The declarations state their own hypotheses. Full proof of those component statements. |
| Outer and inner Frobenius shifts, strict rational chart extraction, prefix ambiguity | Written proofs and exact checks. The general coordinate-change and curve arguments are L0, with L1 exact controls. |
| Genuine map conversion for the two generated orders | Written identity and exact checks. No arbitrary maximal-order conversion or unknown-map oracle is supplied. |
| Degree-sensitive costs and compact-input obstruction | Written analysis. Empirical results compare Python implementations at the documented sizes. |

The 7 audited additions and the independent Lean regression file bring the totals to 280 declarations and 22 regression files. Lean is pinned to 4.19.0. Review the exact scope in [model and proof](../applications/elliptic-curves/sparse-formal-jets/model-and-proof.md), [strict charts](../applications/elliptic-curves/sparse-formal-jets/strict-charts.md), [complexity](../applications/elliptic-curves/sparse-formal-jets/complexity.md), [benchmark](../applications/elliptic-curves/sparse-formal-jets/benchmark.md), and [literature](pga-020-literature.md).

## Review instructions

ChatGPT review should reproduce the division-free residue formula, the quadratic Frobenius twist in the denominator, the strict-chart identity and its high-order perturbation counterexample. Compare complexity against shared classical section and fast dense lifting, including conversion in any end-to-end comparison.

Claude review should reproduce the golden and historical audit projections with Lean 4.19.0, check exact arithmetic with both references, confirm the generated-order scope and verify the distinct representation and calibration costs. Review should record the exact head, tested environment and any gaps.

The unresolved computational question is whether useful classes of compact sums and compositions admit a degree-controlled representation before coefficient extraction, including their behavior under high-order chart changes. No conclusion on RH, BSD or cryptographic hardness follows.
