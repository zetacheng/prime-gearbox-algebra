# PGA-011 assessment

Stacked on PGA-010 [PR #18](https://github.com/zetacheng/prime-gearbox-algebra/pull/18) at 5565ac33af73e33f90fa288a09e3ca58f2626a59. Before development all earlier PGA PRs (#1–4, #7–10, #14–18) were open and unmerged without submitted GitHub reviews, with the requested heads. Issue #13 and the approved historical roadmap remain. The [consolidated inventory](pga-001-to-011-consolidated-theorem-inventory.md) preserves the exact inherited scopes. Independent PGA-011 review is pending.

| Task | Decision | Strongest outcome |
| --- | --- | --- |
| A. Foundations | A | [K,V] Combined fibers, compatibility versus existence, bounded rational uniqueness and finite observation separation. |
| B. Lattices and orders | A | [K,V] Embedded gluing with finite modifications; exact CRT/HNF constructor and independent reconstructions of the two CM orders. |
| C. Height and cancellation | A | [K,V] Exact primitive budget for all nonzero rational sums and divisor-norm extensions; aliquot cost tests. |
| D. Elliptic endomorphisms | A | [V] Bounded jet-plus-torsion separation with sharp infinite examples retaining equal trace/norm; global degree cost of the inherited unbounded commutator. |
| E. Kummer and descent | B | [K,V] Deep formal divisibility under stated conditions; exact 2-isogeny descent at \(d=1,5\), including rational representatives and a separate documented global obstruction. |
| F. BSD/analytic | B | [K,V] Certified good local data, one exact height component and precise conditional interface. No general rank/central-vanishing bridge. |
| G. Computation and architecture | B | [V] Exact reconstruction and same-output benchmarks, unified framework and a proposed stage-two scope. No upstream transfer. |

## Twenty-eight answers

1. Local-to-global PGA uses explicit global admissibility and a family of typed observations; existence is membership in the image, and reconstruction is an inverse fiber.
2. A separating family determines the unique candidate, e.g. enough bounded residues or the sharp endomorphism budget under its hypotheses.
3. Local solubility can fail to produce a rational point on a torsor, and local isomorphisms can lose ideal classes or embeddings. CRT is for compatible congruences, not arbitrary varieties.
4. Yes. For full embedded lattice data with finitely many modifications, CRT lifts local quotient generators and HNF gives a global basis.
5. Yes given known ambient rational algebra, reference order and embedded finite local overorder data; verify multiplication and identity. Recovering those local data from an unknown endomorphism ring is not done.
6. Completion at one prime can omit indices and orientations at every other prime.
7. Indices and discriminants restrict sizes and detect maximality in the specified setting; generally they do not specify the embedded lattice or global type.
8. Simultaneous excess at finite places consumes the exact primitive integer sum or corresponding ideal-norm budget.
9. Yes for nonzero rational sums via the product of prime-power divisors bounded by their primitive absolute sum, and analogous integral norm bounds.
10. Yes. The full geometric argument is written, with explicit arithmetic implication in Lean.
11. Through the largest power of \(p\) at most \(4\lfloor D\rfloor/m^2\) when full \(E[m]\) agreement is supplied, \(m\) prime to \(p\). If it is less than 1 no jet is needed. There are sharp infinite budgets in the specified model, including \(m=1\).
12. Yes with a supplied degree bound and actual observations, by a finite search on a supplied positive-definite endomorphism lattice and evaluation model.
13. The inherited fixed generators have global degree \((1+p^3)^{p^n}\) but first separation at \(p^{2n+3}\). There is no constant universal jet precision without a degree bound.
14. Yes for deep subgroups via the logarithm, and for the full good local quotient when reduction is \(p\)-prime and the log is available on its formal kernel. Other components need their own local data.
15. The local-filter framing supplies exact certificates for the two isogeny descents. It does not improve the general classical algorithm.
16. Selmer classes beyond the global quotient map to \(\Sha[m]\). A locally soluble covering may have no global rational representative, as in Selmer's cubic.
17. Ranks 0 and 1 are proved exactly for \(d=1,5\) via classical descent, not improvements over known bounds.
18. The calculation gives \(v_3(x(2P))=-2\) and local normalized height \(\log3\) at that good prime; the global pairing and saturation remain separate.
19. Exact good Euler factors are reproduced by point counts. Opposite traces at the same ordinary prime refute determination from height alone.
20. Full p-adic interpolation or a comparison map is unproved. The required periods, local factors and cohomological data are enumerated.
21. The exact local quotients, finite descent and local heights are classical inputs. Gross–Zagier/Kolyvagin supply known analytic-to-arithmetic implications in their own domain.
22. Stronger conclusions need the relevant analytic vanishing/nonvanishing, global heights and periods, Tamagawa and torsion data, and control of the full Sha contribution in the leading-term theorem.
23. No actual RH transfer is established; its transported theta/convolution and determinant target lacks a proved comparison with these embedded lattices and jets.
24. CRT/HNF avoids exhaustive \(N^d\) residue search on supplied groups. It is a standard constructive route, with no demonstrated improvement over optimized classical normal forms or descent.
25. CRT, Smith/Hermite, lattice gluing, product formulas, quaternion classification, norm–degree and Tate theory, Kummer/Selmer and classical descent.
26. Exact mixed jet/torsion thresholds with an equal-trace-and-norm sharp family are project-specific quantitative results. Priority for that exact combination is not established.
27. The strongest results across all rounds are in the [consolidated inventory](pga-001-to-011-consolidated-theorem-inventory.md), including fixed-chart scalar and fixed-generator nonscalar unbounded cancellation and sharp observation bounds.
28. Prioritize bounded endomorphism observation and reconstruction, followed by tighter global cancellation bounds and finite descent. [Proposal only](proposed-second-stage-roadmap.md)

## Inventories, proof status and remaining work

**Written mathematics.** Explicit lattice/order algorithm and closure/index theorem, primitive-height identity, sharp jet-plus-torsion separation and counterexamples, exact two-isogeny descent with separate Selmer cubic obstruction, and the BSD dependency graph. The known external ingredients and priority limits are recorded in the [literature audit](pga-011-literature-review.md). [H] Open directions include efficient actual observation of bounded endomorphisms, sharper fixed-budget thresholds by model, stronger analytic interpolation bridge and computation beyond the limited descent. [N?] No priority claim is made.

**Exact verification.** Dimensions 2–4, compatible/noncompatible congruences, CRT/HNF reconstruction versus exhaustive residues, two CM order families with basis closure and trace determinants, four finite jets at sharp budgets, separate global commutator degree certificates, complete 2-isogeny local exclusion checks and rational witnesses, exact local point/height arithmetic, and fixed-support depth versus output size. Good-prime counts and rank certificates are exact. Measured runtime and memory are empirical. [Machine-readable certificates](pga-011-certificates.jsonl) · [Benchmark](../local-global/benchmark-results.md)

**Lean.** Combined observations, rational cross-product uniqueness, the abstract positive-degree divisibility budget for separation, and the integer height-divisibility consequence. Full lattices, geometric degree/jet bridges and Selmer/BSD proofs are not formalized; the mathematical proofs are written and the named numerical examples have exact tests. Toolchain and dependencies are pinned, keeping Lean 4.19.0 and Std. CI replays previous rounds including all corrected ternary and Hensel fixtures, the PGA-009 cubic law and PGA-010 commutator and order certificates. Independent review is distinct from these checks.
