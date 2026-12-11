# PGA-012 assessment

Stacked on PGA-011 [PR #19](https://github.com/zetacheng/prime-gearbox-algebra/pull/19) at 0d743e858a208bc187d16633fa59bda99deb4532. On inspection earlier PGA PRs #1–4, #7–10 and #14–19 were open, unmerged and without submitted GitHub reviews, at their specified pins. Historical independent RH and CM reviews remain archived and the original repository is untouched. The owner-authorized PGA-012 is listed in the roadmap. The proposed stage-two directions remain proposals; no subsequent round is authorized or initiated here.

| Task | Decision | Strongest outcome |
| --- | --- | --- |
| A. Lattice foundations | A | [K,V] Exact positive definite order norm, inverse-Gram bounds, affine congruences and classical fixed-dimensional feasibility. |
| B. Local extraction | A | [K,V] Exact torsion and local kernels; a proved sparse procedure for genuine jets with known representative calibration, and independent CM geometry tests. |
| C. Joint geometry | A | [V] Exact combined index, kernel-minimum equality classification, exact midpoint search and strict finite improvements. |
| D. Algorithms | B | [K,V] Exact affine and CVP implementation; classical polynomial compact-input alternative; acquisition costs remain separate. |
| E. CM examples | B | [V] Full known orders, real formal/torsion observations in two models, precision dependence and suborder negative controls. General order discovery remains open. |
| F. Allocation | B | [V] Exact information count and terminating adaptive test; no uniform acquisition-cost model or general optimality theorem. |
| G. Wider interfaces | B | [V] Effective known-order theorem and limits of map representation, with no unrestricted isogeny or analytic transfer. |

## Twenty-six answers

1. **Yes.** Supply full embedded order and certified observations. The resulting modular solutions form an affine coset intersected with a rational definite ellipsoid.
2. **Full torsion kernel:** \(mO\) for geometric endomorphisms and \((m,p)=1\); the induced full quotient is the entire \(2\times2\) matrix ring mod \(m\).
3. **Formal kernel:** \(O\cap\mathfrak P^r\) with \(r\) the smallest nonnegative exponent with \(p^r>J\). The formal group addition, not raw linear coefficient addition, defines its additive image.
4. **Yes,** \(m^4p^{2r}\) for full joint observations under the stated assumptions.
5. **Yes under calibration.** Use two explicit local layer basis coefficients, subtract the known partial representative at each distinguished degree, and solve over \(\mathbb F_p\).
6. **No full unknown jet is needed if genuine.** Arbitrary full data require verifying any unqueried entries if one claims their consistency.
7. **Yes.** Query the \(r\) positions \(1,p,\ldots,p^{r-1}\); computation of known outputs at those degrees is an explicit additional cost.
8. **Both CM models:** exactly \(m^2p^r\). More generally equality for even \(r\) and for odd \(r\) exactly when \(j\in\mathbb F_p\). The exact minimum in a non-rational odd-level example is not determined here.
9. **Yes.** A larger certified minimum or the integral midpoint can improve separation. The latter already improves the upper degree range in explicit CM examples.
10. **Exact formula:** minimize \(Q(\delta)/4+Q(z)+|B(z,\delta)|\) over nonzero kernel displacement and shifted integral midpoint. An exact cutoff algorithm and eight finite certificates are included.
11. **Parity and pairing matter.** For even displacement the correction is zero; otherwise the nearest shifted point can force a positive correction beyond simple rounding.
12. **Yes,** closest-vector feasibility in the observation coset avoids enumerating every original bounded candidate and retains exact ties.
13. **Yes for compact explicit data** with standard fixed-dimensional algorithms. The supplied elementary branch enumerator does not come with that worst-case bound.
14. **Separate acquisition:** known representative coefficients up to raw degrees \(p^s\), calibrated residue field, actual torsion basis and point evaluations, and possibly endomorphism-ring discovery. Small geometric timings and large synthetic timings are reported separately.
15. **Yes.** Positive congruences and bounds are direct checks; kernel bounds certify uniqueness. Affine gcd contradictions and some dual-vector norm exclusions are inexpensive negative certificates. Other failures use the exact finite search.
16. **Yes relative to supplied observations, order and degree bound.** Sparse-only observations cannot certify unrequested full-jet coordinates.
17. **Only by comparison or additional evidence.** A smaller order can exclude true \(\beta,\gamma\); a full-order witness diagnoses that case but emptiness alone is ambiguous.
18. **Sometimes.** In one actual example a single extra digit at degree 27 resolves two candidates. Increasing precision terminates; acquisition cost cannot be optimized universally without an oracle cost model.
19. **Yes at the abstract layer** if the full order, embedding, field model and calibrated representatives are supplied. Explicit actual geometry has been tested only on the two pinned CM models.
20. **A compact circuit yes given basis maps.** Dense rational formulas, kernels and isogeny chains are separate.
21. **Classical:** definite norm geometry, CRT/HNF/SNF, ellipsoid and exact CVP methods, weighted information counts, and the local division order structure.
22. **Project-specific combinations:** arbitrary chart sparse separation with predictable degrees, exact joint threshold beyond the norm-only rule, and the genuine geometric reconstruction benchmarks. Priority is not established.
23. **Scoped computational gain only.** Constrained reconstruction beats full box enumeration at larger compact cases; ordinary centered CRT is faster on its favorable cases. No general geometric end-to-end speedup is established.
24. **Still open here:** deriving the full embedded order and calibrated basis maps from arbitrary input curves at justified cost.
25. **No new BSD or RH implication.** Their formal/Kummer/period or theta interfaces still need separate comparison theorems.
26. If separately authorized, prioritize the actual cost of querying known and unknown high-order coefficients, then refinements of collision thresholds and effective basis evaluation. The existing second-stage proposal remains unchanged.

## Inventories and verification

**Written mathematics [K,V].** Complete modular affine geometry and extraction, threshold formula and finite exact midpoint certificates, index/minimum and strict minimum classification, norm forms, complexity scope, and robust observation boundaries. [Literature and priority](pga-012-literature-review.md)

**Exact arithmetic.** Five curve/prime geometry cases in the specified \(j=1728,j=0\) families, with actual \(E[3]\) action at 11, \(E[2]\) at 5, and genuine Weierstrass jets at several precisions. Compare ordered products of every basis pair against actual formal composition. Sixty seeded affine tests against independent inverse-Gram boxes, eight midpoint thresholds against full observation-class checks, one dual-vector certificate, actual adaptive ambiguity, incomplete assumed orders, and the Legendre \(\mathbb F_{37^2}\) obstruction are retained. Synthetic compact precision tests at \(r=20,40,80\) do not generate actual dense jets. [Machine-readable certificates](pga-012-certificates.jsonl) · [Benchmarks and baselines](../reconstruction/benchmark-results.md)

**Lean.** Direct affine-fiber translation, minimum-norm separation with supplied metric inequality, midpoint maximum identity and verification of a feasible unique observation. Full quaternionic geometry, calibrated extraction and lattice program correctness have written proofs and exact tests, without a Lean geometry bridge. CI retains every earlier exact regression through PGA-011, including the bounded jet sharp family and descent. Independent review is separate and pending.

**Open [H].** End-to-end fast high-degree observation, lower-cost basis and local calibration, general odd-level kernel minima off the rational supersingular locus, full collision threshold classification, unconditional sparse coefficient query time, and representations beyond known basis circuits.
