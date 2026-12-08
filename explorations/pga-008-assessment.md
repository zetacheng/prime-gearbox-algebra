# PGA-008 assessment

Stacked on PGA-007 [PR #15](https://github.com/zetacheng/prime-gearbox-algebra/pull/15) at 22459c803ce939a195aefd6f6e9279ee03ed3289. All earlier PGA research PRs (#1–4, #7–10, #14 and #15) were open and unmerged with no submitted GitHub reviews at inspection. The seven specified pins match the corresponding heads. The prior approved roadmap [PR #14](https://github.com/zetacheng/prime-gearbox-algebra/pull/14) is preserved, including Issues #6 and #11–13. All original RH archival references and corrections remain on the base. No independent PGA-008 review is recorded.

| Task | Decision | Strongest result and limits |
| --- | --- | --- |
| A. Dynamics | A | [K,V] Exact factor-configured self-map with separate terminal state, and finite-domain escape, transient and recurrence classification. Written proof and independent traversals. |
| B. Coupling | A | [K,V] Exact LTE cases, modular geometric blocks, active support and primitive divisor boundary. Lean block algebra, exact finite comparisons; order/support discovery distinct. |
| C. Interference | A | [K,V] Exact transition law, precision-aware certificates, and simultaneous arbitrary depth increments on fixed one-prime support. Written LTE proof and exact checks. No conclusion about growth along a single orbit. |
| D. Collisions | A | [K,V] Perfect and amicable equivalences, prime restrictions and abundancy constraints. Lean exact algebraic equivalences with supplied sigma, exact verification of all requested numbers. |
| E. Constructions | B | [V] Complete recursive bounds for fixed coprime core with prescribed exponent templates, including empty cases and classical Thābit special case. Lean cleared-denominator algebra, written cutoff proof and bounded exact search. Borho's general qualitative finiteness is stronger. |
| F. Cycles | B | [K,V] Closed cycle gain/loss conservation and rejection from certified gain upper bounds, exact period 4, 5 and 28 plus bounded classifications. Lean signed telescoping and one-step accounting. No global recurrence or infinitude theorem. |
| G. Computation | B | [V] Equivalent outputs for two interval sieves and two type (2,1) searches, scoped candidate-count reduction. No uniform factoring-aware asymptotic speedup. |

## Fifteen answers

1. **System.** Bijection between positive integers and finite prime exponents; \(T\) evaluates the proper divisor sum, then factors its positive value. A separate symbol represents zero and terminates.
2. **Local computation.** Given the input factorization and target prime, the row sum computes the sigma valuation, then an exact modular query computes the successor valuation when nonzero precision is visible.
3. **Lost information.** A row valuation omits the normalized units and unobserved target primes. For \(r=3\), inputs 4 and 7 have equal input valuation data and different successor valuations.
4. **Graph consequences.** It supplies necessary support and valuation obligations; it is recomputed per state. Its directed cycles alone do not imply aliquot cycles.
5. **Amicability.** Distinct \(A,B\) must have the same divisor sum, equal specifically to \(A+B\). All-prime complete data is equivalent; partial data is a filter.
6. **Common core.** Coprimality reduces the conditions to exact tail equations and a computable rational core ratio. Overlap replaces the simple factors by quotients of geometric sums.
7. **New construction.** No new infinitude or priority claim. The classical shifted equation and known examples were recovered.
8. **Finiteness and nonexistence.** The recursive cutoff proves exhaustive finite search for prescribed coprime templates and excludes examples such as \(G=2\), one square versus one prime. Borho already implies stronger qualitative finiteness. The specific explicit prefix bound is supplied with proof.
9. **Cycles.** Total losses equal total interference gains at each prime and both equal half the total variation; rational abundancy ratios multiply to 1.
10. **Unbounded depth.** Yes, for varying input exponents on fixed support. On \(3^{2^t}\) the dyadic depth is \(t+1\); for a fixed input prime one can simultaneously prescribe independent LTE increments at any finite target set excluding it.
11. **Global certification.** Exact successor equations plus distinct states certify minimal period. Partial local data alone may prune rather than certify closure.
12. **Search complexity.** Known-denominator divisor candidates \(n\) versus order \(2^n\) in dyadic-core type (2,1), with all factoring and primality costs separate. The implemented methods show scoped timing gains only. The fixed-state inverse digit DP applies only to genuinely affine projections.
13. **Classical content.** Factorization, sigma, LTE, cyclotomic and primitive divisors, Euclid–Euler, Thābit/Euler/breeders and rational cycle telescoping.
14. **Infinitude.** Open. Conditional families and independent finite-cycle certificates do not give infinitely many primality-compatible choices.
15. **Interfaces.** PGA-009 can reuse explicit valuation/normalized-unit labels and fixed-versus-varying structure distinctions; no elliptic transfer is claimed. PGA-011 gets local precision, support completeness and certified global reconstruction boundaries.

## Inventories and verification

**Theorems.** [V] Exact state model, transition residue criterion, independent simultaneous depth increments, exact branch bound, prime-wise cycle gain/loss balance. **Constructions.** [K,V] Classical Thābit at 2,4,7; shifted-divisor enumeration for arbitrary supplied core; fixed prescribed tail templates. [H] Uniform effective bounds for variable exponent patterns, overlapping cores and other unrestricted construction objectives. No theorem is identified as a proven novelty.

**Counterexamples.** Equal divisor sums \(\sigma(6)=\sigma(11)\) without amicability; 4 and 7 have identical observed input valuations at 3 with different successor data; 14 loses 7 and introduces 5 outside the original and divisor-sum support; active prime graph cycles are not temporal recurrence. Exact finite precision can vanish without exact zero. Positive trajectories can exit the chosen bounded box without any conclusion about divergence.

**Cycle inventory.** Four supplied perfect numbers, nine supplied two-cycles, and certified minimal periods 4, 5 and 28. Exhaustive intervals 100, 1,000 and 20,000 and prime box \((2,3,5)\) with exponent caps \((4,3,2)\) are independently checked. Exact scripts test 5,832 cyclotomic/LTE/precision combinations and additional simultaneous depth and parameter examples. [Exact output](pga-008-exact-output.txt)

**Complexity.** Binary geometric-block evaluations at supplied target precision; explicit cost for prime testing, factorization and escapes. Equal-output comparisons preserve exact candidate sets and count preprocessing. Primality across growing parameter families is unsolved, with no implied general factoring improvement. [Benchmark](../dynamics/multi-prime/benchmark-results.md)

**Inherited checks and coverage.** The CI replays PGA-001–007, including earlier rotation, valuation ties, certified Hensel depth, fixed composite unboundedness, joint resource laws, the elliptic breakpoint result with the established hypotheses, and inverse digit witnesses. The new Lean file checks sigma rearrangements, block associativity, exact one-step gain/loss accounting, signed path telescoping and the cleared core relation. It does not formalize LTE, the full sigma function, the full search engine, or the geometric elliptic setting. These statuses are separate from proof and independent review.

Open problems include effective nonlinear observation inference beyond template depths, inverse factor recovery in iterates, stronger cycle exclusions with local precision, and uniform control of branch complexity. Return to the approved PGA-009 elliptic valuation spectrum next, keeping PGA-010 and PGA-011 in their assigned scopes.
