# PGA-010 assessment

The stacked base is PGA-009 [PR #17](https://github.com/zetacheng/prime-gearbox-algebra/pull/17) at 15d3615d7af88a032fff5bc1b594fdeab4cd9145. Earlier PGA PRs #1–4, #7–10, #14–17 were open and unmerged with no submitted GitHub reviews at inspection. Their stated heads matched. PGA-011 Issue #13 remains on the approved roadmap. The inherited RH records, corrections and independent reviews remain archived; PGA-010 independent review is pending.

| Task | Decision | Strongest result, proof and scope |
| --- | --- | --- |
| A. Foundations | A | [K,V] Typed free word and algebra model; commutative quotient conditions; confluent quaternion presentation. Written proof and Lean append, counts and inversions. |
| B. Collisions | B | [V] Exact signature and fixed-length inverse classification in the chosen quaternion alphabet. Written proof, exhaustive exact controls. General noncommutative word and inverse problems unrestricted. |
| C. Resources and interference | A | [K,V] Finite state resources, associated-graded valuation calculus, exact unbounded finite commutator excess in a fixed geometric model. Written valuation proof and exact tests. |
| D. Superposition | B | [K,V] Typed semidirect composition, formal BCH bound, conjugacy invariants and positive-weight composition in a graded domain. Lean abstract rotation identity and exact matrix controls. |
| E. Quaternion/elliptic | B | [K,V] Actual \(j=1728\), \(j=0\) relations and exact integral enlargements, their local completions and lowest formal degrees of the commutators. Written geometry and invocation of Deuring, exact field and lattice computations. No general ring reconstruction. |
| F. Computation | B | [V] Verified two-letter signature evaluation and count, finite residue/resource DP and scoped equal-output savings. Python exact comparisons. No general algorithmic advance. |
| G. Interface | B | [V] Global/lattice and local degree bridge; formal scalar cancellation retained. No theta, spectral, RH or BSD transfer. |

## Twenty-two answers

1. An ordered gearbox is a presentation or typed word monoid with central linear coefficients when appropriate, explicit target evaluation, resource transitions and observations.
2. Quaternion and trace models have the proved canonical forms. Arbitrary presentations need separate confluence/decidability.
3. Abelianization identifies words up to permutations; recovery of commutative PGA requires its arithmetic, resource and observation maps to descend.
4. Ordered collisions are equal evaluations and may involve different counts or identical counts with different operators. A commutative integer-kernel test is generally incomplete.
5. Quaternion normalization preserves evaluated basis and signed scalar. The two-letter signature uses counts and inversion parity; many histories map to the same signature.
6. Partial observations recover exactly when they separate the allowed fiber, using the corresponding distance for noisy data. Full exact outputs plus length recover counts and parity in this model, not a unique history in general.
7. Additive commutative cost bounds remain valid relaxations; ordered feasibility and exact prices are on transition paths.
8. Initial forms test product and sum equality in a multiplicative filtration. The quaternion division valuation is exactly multiplicative; matrix-entry orders may increase under products.
9. Yes. Commuting leading grades increase the order of the commutator, as verified by the skew residue rule.
10. Yes. A fixed unit \(U=1+p\pi\) and fixed CM unit \(\alpha\) give nonzero commutators of order \(n+3/2\) from two terms of order zero. A shallow variant gives \(n+1/2\) for \(p\ge5\).
11. The multiplicative pair law is ordered; additive exponents transport by BCH when formal/analytic hypotheses hold. Ordinary exponential additivity needs commutation as a universal identity.
12. Conjugacy when the leading rotated factor is invertible, and trace/norm/characteristic polynomial in their valid domains. Equality of summands and coefficientwise cancellation require more.
13. Yes for the two specified CM reductions by proved Frobenius and automorphism relations. Four further good supersingular examples are verified by trace only.
14. \(L=\mathbb Z[i]+\mathbb Z[i]\pi\) has index four at \(j=1728\). \(L=\mathbb Z[\zeta]+\mathbb Z[\zeta]\pi\) has index three at \(j=0\). The complete rings are obtained by the exhibited half-Frobenius and separable-CM-kernel quotients.
15. Scalar and specified CM transformations lift on their CM models; simultaneous full noncommutative lifting into a characteristic-zero one-dimensional formal group is impossible. Other lifts need their own model.
16. Reduced trace/norm and the characteristic polynomial, intrinsic local norm valuation, graded ring, and discriminant of the order; these discard raw word provenance.
17. Yes, under the fixed quaternion alphabet or bounded finite residue-resource model. Exact output size can dominate.
18. A rigorous record-operation reduction over run-by-run multiplication, and an exact inverse-count formula versus enumeration. No general ring, isogeny or factoring improvement.
19. Free algebras, Diamond Lemma, trace monoids, BCH, valuation filtrations, quaternion and Deuring theory, and Gaussian binomial parity.
20. The explicit geometric realization of the fixed-generator depth, its formal separation degree, and the scoped inverse/construction combination are project-specific derivations. No priority claim.
21. Norm/degree comparison, good-field descent, explicit local versus global order indices and typed jets are ready for PGA-011, with additional global hypotheses still required.
22. Larger alphabets, variable precision complexity, mixed-characteristic lifting of selected subalgebras, the full nonscalar coefficient spectrum, and RH/theta representation transfer remain unresolved.

## Inventories and verification

**[K]** Confluence principle, trace normal form, reduced norm/trace, BCH, division valuation and classical supersingular classification. **[V]** Exact inversion normal form and feasible count, greatest-term Gauss extension, local/global order indices, fixed-generator unbounded depth, and intrinsic formula \(p^{2v_D}\) for the first nonzero formal degree. **[H]** Broad complexity improvements, stronger lifting families and actual weighted theta transfer. No priority established.

**Counterexamples.** Equality of counts, trace and norm can leave order undetected; \(i^4=1\) hides raw length; naive adjacent partial-commutation sorting is nonconfluent; singular cyclic matrix products need not be similar; split products can be zero; at \(p=3\) the shallow generator produces a central cube; finite residues and faithful exact coordinates still leave different levels of history ambiguity. Geometric noncommutativity and scalar mixed-characteristic formal multiplication are distinct.

**Exact verification.** All 2,047 binary words through length ten, signed inverse counts and capped resource residue fibers versus exhaustive enumeration, 100 quaternion tests across Hamilton/split/local models, complete \(\mathbb F_{p^2}\)-point sets on nine CM curve/prime cases, four additional trace-zero models, exact reduced-trace lattice determinants, and nonzero commutator norm depths. Symbolic morphism proofs are separate from point-set agreement. The benchmark reports output size, run preprocessing, memory, comparison counts and small cases where classical baselines win. [Certificates](pga-010-certificates.jsonl) · [Benchmarks](../noncommutative/benchmark-results.md)

**Lean.** Word evaluation/append, abelianized counts, inversion concatenation, finite basis-product signs, cyclic conjugacy and additive cancellation. The full confluence, division valuations, Deuring applications, depth estimate and finite-state algorithm have written proofs and exact controls, without a Lean geometry bridge. Standard dependencies and pinned Lean 4.19.0 are retained. CI replays PGA-001–009, including the corrected ternary \(k=3^t-1\), \(m_t=-3k+2t+7\), \(t\ge8\), exact \(m_t+1\) for \(t\ge9\), the gap \(\min(t-7,5)\), exceptional Hensel case, earlier inverse/aliquot certificates, and cubic fixed-chart cancellation and weighted envelope invariance. Independent review remains requested through the PR brief.
