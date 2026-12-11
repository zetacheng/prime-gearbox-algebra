# PGA-007 assessment

The stacked base is PGA-006 [PR #10](https://github.com/zetacheng/prime-gearbox-algebra/pull/10) at 71e9656dedda77e7e5d9f08764d607bc8c319275. At inspection PGA PRs #1–4, #7–10 and #14 were open and unmerged with no submitted GitHub reviews. Their heads match the recorded pins; PGA-001 PR #2 is 8847d68d279b05de95fe567e71953f2b2b2a3b3c. The approved [PR #14 tree](https://github.com/zetacheng/prime-gearbox-algebra/tree/c1b85e371876247e55e3949efb4168d823656bb1) supplies the exact roadmap with #5, #6 and #11–13 preserved. Historical RH source and review records remain in the existing read-only archives. No merge or independent PGA-007 review is recorded.

| Task | Decision | Proved scope and verification |
| --- | --- | --- |
| A. Foundations | A | [V] Fiber refinement, pair separation, exact feasible difference condition. Written proof, Lean abstract pair/refinement statements, finite examples. |
| B. Multi-prime algebra | A | [K,V] Classical prime exponent monoid, residue-sensitive addition, positive divisor box. Lean finite basis multiplicativity; primality and factorial uniqueness are written applications of classical results. |
| C. Factorization | B | [K,V] Exact recovery on supplied prime basis and divisor boxes given input factors. Synthetic checks. Unknown-support factoring and its complexity unchanged. |
| D. Modular collisions | A | [K,V] CRT, congruence classes, exact pair-distance and one modular separation criteria within finite domain. Lean bounded-modulus ingredient; written full proof and exact controls. |
| E. Resource reconstruction | B | [V] Exact signed resource/kernel criterion, tight-price rank certificate and observation selection. Lean arithmetic ingredients; written proofs and oracle comparisons. |
| F. Inverse compression | B | [V] Signed affine fixed-parameter digit algorithm for exact decision, count and lexicographic witness. Lean telescoping step, written complete correctness and bit bound, exact seeded regression and equal-output comparison. |
| G. Applications | B | [K,V] Exact divisor-sum coupling and aliquot boundary, explicit elliptic and later round interfaces. Written proof and 3,100 exact valuation checks, with no claimed general inversion breakthrough. |

## Fifteen answers

1. A specified admissible domain, forward map, observed output and requested inverse query. The fiber is all admissible preimages.
2. Canonical positional digits and complete prime configurations are bijective in their own domains. The characteristic-zero formal scalar action and full-column-rank linear evaluation are injective; bounded restrictions can also make lower-rank maps injective.
3. Raw carries, prime-basis projection, resource aggregation, truncated residues, orbit quotients and composition history can all identify distinct inputs.
4. Observations that distinguish every feasible pair. The exact criterion is a hitting condition in a given library, with minimum distance for errors and erasures, and a modular hyperplane-avoidance characterization for one additional scalar.
5. Yes. Check a feasible witness and exclude every nonzero feasible displacement. Under a tight price, add forced equalities and use rank or the bounded displacement test.
6. Independently observed nonlinear data can distinguish selected linear collisions. Arithmetic tie or residue cancellation often loses data instead; no general inversion law.
7. Yes. Signed affine and modular states return exact count and lexicographic witness. A complete arbitrary coefficient inverse is outside that model.
8. Fixed digit parameters give a polynomial bit bound for count and witness; bounded known prime support uses exact division, and fixed-dimension integer programming has classical stronger coefficient flexibility.
9. State counts can be exponential in matrix, dimension or modulus encodings; variable-dimensional 0/1 systems include subset sum. Unknown prime support is the original factoring problem.
10. No new general factoring theorem. The supplied-basis theorem is exact and classical.
11. No proven improvement in general factoring complexity. An operation-count separation versus a numeric scan is restricted to bounded affine inverse queries.
12. Unique factorization, divisor sums, CRT, Frobenius scalar kernel, standard integer/lattice normal forms, coding distance, and automata principles.
13. Fibers may contain several originals, exact residues can be insufficient, enumeration can have exponential output, and obtaining required arithmetic observations or the prime basis can carry the inverse cost.
14. PGA-008 gets the divisor box, exact local coupling, bounded CRT, high-precision unit comparison and an explicit boundary between evaluating the aliquot integer and recovering its prime support.
15. Open work includes efficient discovery of economical distinguishing rows without full fiber data, practical nonlinear arithmetic observation automata, canonical coefficient inverse problems at varying dimension and precision, intrinsic elliptic valuation spectra, and general factorization complexity.

## Consolidated inventory

**Theorems.** [K] Prime exponent monoid, divisor arithmetic, CRT, arithmetic of scalar torsion kernels and prime-power lifting. [V] Feasible kernel intersection, robust observation selection, modular separating directions, tight-price uniqueness certificate and fixed-state inverse count/witness with signed constraints. [H] Useful nonlinear finite-state coefficient inversion beyond these fixed models. The project-specific forms have no established novelty priority.

**Counterexamples.** Equal weights from distinct carries; rank-deficient singleton and multiple fibers; empty integer parity fiber with real solutions; equality of incomplete valuations and residues; tied digit sums; distinct inputs lost under compositional aggregation; divisibility collision with trivial gcd possible; one modular symbol cannot encode more elements than its alphabet.

**Algorithms and cost.** Exact division for supplied primes; CRT for bounded integer output; affine lattice parametrization and classical fixed-dimension integer programming; carry DP at fixed parameters; resource extrema by bisection; output-sensitive enumeration needs additional work. At the measured large target the digit DP beat the row scan, used more memory, and remained slower than the closed form. [Complexity and measurements](../inverse/complexity-analysis.md)

**Inherited results and verification.** CI replays PGA-001–006, including the corrected ternary minimum $-3(3^t-1)+2t+7$, gap $\min(t-7,5)$, exceptional $t=8$ Hensel and the exact $t\ge9$ depth, the fixed-composite depth $p^t$, the integral-neighbor obstruction, and the elliptic staircase $[T^n]f_k\in p^{\max(0,k-\lfloor\log_dn\rfloor)}R$ with breakpoint valuation $k-i$. The last requires the established mod-p coefficient hypothesis and height alone in ramified models is insufficient. These forward formulas restrict admissible observations; they do not identify a digit configuration, an orbit label, or an elliptic curve in general.

Lean verifies abstract fibers and refinement, pair separation, mixed-radix and bounded modular recovery, signed slack and digit transport, and finite basis multiplicativity. It does not implement the full digit DP proof, geometry, or integer factorization. The exact Python suite compares 500 seeded cases with exhaustive enumeration, runs the observation distance controls, verifies divisor boxes and aliquot examples, and checks 9,300 finite-ring geometric-block residues. Benchmark times are empirical. Independent review of this round is pending.

Proceed to PGA-008 with both valuation and unit data, separating exact integer iteration from rebuilding prime support. PGA-009–011 retain their owner-approved scopes.
