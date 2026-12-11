# PGA-009 assessment

The base is PGA-008 [PR #16](https://github.com/zetacheng/prime-gearbox-algebra/pull/16) at f9971661e6f41a54af8e8cc35193d00d9fb35c89. At inspection earlier PRs #1–4, #7–10 and #14–16 were open/unmerged with no submitted GitHub reviews; the stated pins matched. Historical independent RH reviews and corrections remain in the [elliptic archive](../archive/rh-elliptic/README.md) and [tensor archive](../archive/rh-superposition/README.md). The approved roadmap and Issues #11–13 remain. This round has no independent review yet.

| Task | Decision | Strongest result and coverage |
| --- | --- | --- |
| A. Breakpoints | A | [V] Reconstructed staircase and normalized residues, unit multiplier, first-band congruence, failure of higher-digit invariance. Written proofs, Lean slot estimate, exact checks. |
| B. Spectrum | B | [K,V] Exact grouped minimum rule and residues; fixed-degree coefficient slopes and special non-breakpoint laws. Lean finite arithmetic ingredients and exact machine-readable spectra. |
| C. Cancellation | B | [V] Unbounded finite excess \(\Delta=k-1\) for fixed curve, prime, chart and degree 3. At \(p\ge5\) such a chart exists on every good model, including ramified bases. Written geometric identification and Lean cubic polynomial identity; exact composition checks. |
| D. Invariance | B | [K,V] Prefix ideals and weighted envelopes invariant under strict integral conjugacy. Explicit counterexample for higher normalized digits and intermediate valuations, and CM support rules. Written proofs and exact controls. |
| E. Ramification | A | [K,V] Exact weighted Gauss composition for nonzero integral zero-constant series, plus an actual ramified height-two model and exact envelope. Written proof and rational-pair jet. No full realization classification. |
| F. Queries | B | [V] Fixed-degree formula and equal-output benchmarks, plus actual \(j=0\) modular log queries; no general large-degree efficiency claim. |
| G. Interfaces | B | [V] Typed local obstruction and interfaces to PGA-010–011. Full theta and determinant transfer unproved. |

## Nineteen answers

1. **Breakpoint reconstruction.** Yes. The written proof reconstructs the degree and valuation induction independently; finite checks verify normalized residues. The inherited historical theorem itself is distinct from new independent PR review.
2. **Additional exact information.** First-band residues at \(d\le n<2d\), eventual fixed-degree valuation slopes, exact degree five in the Weierstrass \(j=1728\) chart, and degree three with finite growing depth in the selected charts.
3. **Sharpness.** Yes at all inherited breakpoints, at first-band degrees with unit inner coefficient, and at degree two in a unit quadratic conjugate of an odd chart. Other degrees can lie strictly higher or be absent.
4. **Height.** It controls the unramified breakpoint valuations and negative Newton slopes. It does not specify their residues or the full function.
5. **Curve effects.** Its invariant differential and units affect chart coefficient polynomials. The ordinary/supersingular distinction comes from reduction; same height is insufficient for all data.
6. **Coordinate effects.** Intermediate values, exceptional zeros, higher breakpoint digits and grouped excess can change. Prefix ideals and the positive-weight envelope survive.
7. **Multinomial carries.** They explain term costs and one exceptional dyadic first-band exclusion. Lowest residues still determine cancellation.
8. **Unboundedness.** Yes at fixed degree and growing \(k\), in one fixed chart. Fixed \(k\) with growing degree and the original symmetric chart remain open.
9. **PGA-005 transfer.** The previous mechanism multiplies exponentials while this example composes scalar endomorphisms. No corresponding identity transfers the earlier theorem.
10. **PGA-008 transfer.** The one-prime LTE construction is a useful analogue for varying a parameter, but the rigorous elliptic mechanism here is logarithmic linearization and grouped composition.
11. **Ramified law.** Exact Gauss envelope composition, Newton support bounds, and the explicit \(\pi^2=5\) envelope. No implication from mod-maximal-ideal height to mod-\(p\) support.
12. **Beyond Newton polygons.** Individual first-band residues and scalar-polynomial slopes, including excess above term minima and higher normalized residue changes under conjugacy.
13. **Query gains.** Proven direct cubic extraction, finite comparison against modular truncated composition, and a \(j=0\) modular log formula. Some low-precision queries are settled faster by a classical divisibility test.
14. **Obstructions.** Active composition columns grow, raw preprocessing matters, and \(H>2k\) is needed for an absolute-residue-only observation of the cubic leading value. Vanishing at finite precision cannot certify exact zero.
15. **Novelty.** No priority claim. The first-band criterion and a fixed-chart realization and classification of finite depth are project-specific derivations requiring independent and literature review.
16. **Theta.** No complete transfer. Exact chart transport and all remainder/neighbor splits must satisfy the correct inequality at the improved order.
17. **PGA-010.** Typed composition, coordinate transport, and coefficient unit/precision with scalar versus nonscalar endomorphisms separated.
18. **PGA-011.** Invariant prefix ideals and local log precision for comparison with local Kummer/height statements. Global data and hypotheses are still required.
19. **Open.** Full spectrum, variable-degree slope growth, exact zero at arbitrary precision, symmetry-preserving unboundedness, general ramified realizability and theta/determinant comparison.

## Inventories and verification

**[K]** Formal log linearization, basic Newton/valuation theory, classical CM automorphisms and the multinomial valuation formula. **[V]** First band, logarithm bound including equality at \(d^i\), asymptotic slopes, cubic cancellation, strict conjugacy control, ramified weighted model and exact query benchmark. No result classified as established novelty.

**Counterexamples.** Strict chart change shifts normalized breakpoint modulo \(p^2\); a cubic structural zero can disappear and acquire growing depth; ramified height two has a degree-five coefficient of order \(1/2\); minimum terms can tie and cancel even with exact costs. A residue that vanishes at supplied precision does not decide exact zero.

**Numerical.** The [JSON-lines data](pga-009-spectra.jsonl) records 1,880 rows across 47 good curve/prime cases. Each row has degree, exact rational coefficient, valuation, normalized residue, minimum, minimizing count, sum of minimizing residues, excess and status (finite, empty or cancelled). Null valuation means exact zero. Null minimum means empty fiber; cancelled zero has infinite excess. Each series also stores a finite-jet Newton hull and normalized breakpoint residues modulo \(p^2\). Separate controls cover 42 explicit cubic instances, 12 further chart choices, 204 log cases, and the \(\mathbb Q(\sqrt5)\) profile. Grouped terms, log/exponential, direct composition and modular binary powers cross-check the central data.

**Lean.** Direct finite first-band slot exclusion, signed cubic cancellation algebra, and the precision inequality. The geometric chart identification, valuations, polynomial slopes and ramified theorem have written proofs and exact tests. Full elliptic formal-group Lean infrastructure is not supplied. CI replays PGA-001–008, including the corrected ternary \(k=3^t-1\), \(m_t=-3k+2t+7\) from \(t\ge8\), gap \(\min(t-7,5)\), exact \(m_t+1\) for \(t\ge9\), and exceptional \(t=8\) Hensel law, along with the convolution, inverse, aliquot and earlier CM controls.

Recommendation: proceed to approved PGA-010 with ordered typed composition, using the fixed-parameter example as a reminder that provenance-dependent cancellations must accompany rather than replace intrinsic invariants.
