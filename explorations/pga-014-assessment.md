# PGA-014 assessment

## Continuity and review status

PGA-014 is stacked on PGA-013 PR #22 at 0e3b8ae7eb6551e312c767db09d12319f9cd5644. Main was 5b264a6d2d7c6a7f6e72fcb4ca2d3b0bc6a965d8 at inspection. PRs #1–4, #7–10 and #14–22 were open and the GitHub review API showed no submitted reviews. The prescribed 001–013 references are in the stacked ancestry, and the PGA-019 pin e3ecdb3a7eb6714a5e8ab054c2f928dad02c4242 remains separate in PR #21. Historical proof archives and corrections are inherited. Proposed directions remain separate. The transition tensor theorem has its own proof and requires no PGA-019 result.

Actual geometric tests reuse the PGA-010 endomorphism model and PGA-011 and PGA-012 norm and jet implementations. They inherit the stated chart, ord-p and known-order hypotheses. The new principal quotient theorem is independently proved algebraically within the cyclic-division-order model. The PGA-013 projective arithmetic result is not an input to that theorem, but its verification is retained in CI.

| Task | Decision | Scope |
|---|---|---|
| A | A | Necessary and sufficient descent, coarsest future quotient, exact compatibility boundaries. |
| B | B | Exact local quaternion coefficients, center and unit counts, lift laws for chosen dynamics. |
| C | B | Sharp graded commutators, explicit exceptional depths and safe reordering. |
| D | B | Exact observation cardinality and optimality for stated families. |
| E | B | Ordered matrix and transition contraction, with explicit encoding overhead. |
| F | B | Two specified geometric models, full quotient observations and exact known-order controls. |
| G | B | Scoped bit and output bounds and exact computational obstructions. No general speedup. |

## Results and evidence inventory

| Theorem | Classification | Written proof | Lean | Independent exact comparisons |
|---|---|---|---|---|
| I Stable observation quotient | [K,V] | General | Behavioral equivalence, descent and coarseness for arbitrary discrete transitions | Explicit refinement versus arithmetic classes |
| II Local quaternion quotient | [K,V] | Classical model plus coordinate counts and explicit center | Cardinality exponent identities only | 11 structure cases at p=2,3,5,7,11 and depths 1–4 |
| III Commutator filtration | [K,V] | Sharp listed bounds, fixed-unit and small-prime cases | Context lemmas, prior word algebra | 120 independent products, 36 filtration cases, exact exceptional powers |
| IV Reordering | [K,V] | Exact one-swap and sufficient multi-swap theorem | Context implication with compatibility hypotheses | Distinct leading-order products and cancellation controls |
| V Minimal arithmetic compression | [V,N?] | Full derivation for the two admitted classes of operations | Two-observation characterization conditional on stable keys and recovery | Seven exact observation/refinement instances and eight word lengths |
| VI Height and precision | [K,V] | Inherited norm bound and rank-four order-count lower bound | Existing PGA-011/012 integer separation lemmas, not reconstructed geometry | Four actual-chart jet pairs and two exact norm collision thresholds |
| VII Ordered tensor correspondence | [K,V] | Exact order-preserving chains and faithful even-depth coordinate representation | Prior ordered word concatenation, no general matrix contraction Lean claim | Dense chain and independent word counts agree |
| VIII Compression obstruction | [K,V] | General behavioral condition, explicit local and matrix examples | Coarsest quotient proof and finite counterexample | Failure of instantaneous compression when more actions are allowed |

The executable [certificate inventory](pga-014-certificates.jsonl) records multiple primes, projection checks, exact steady/merging orbits, commuting pairs, count formulas, raw-word identities and genuine formal jets. The independent computations use alternative multiplication, direct enumeration or formal geometry as appropriate. That differs from an independent human or model review of the final PR. The whole project Lean build and axiom audit are included, with no unproved statements admitted. Lean does not formalize local division algebras, the full center classification, analytic convergence or the geometric comparison here.

## Answers 1–24

| # | Finding |
|---:|---|
| 1 | Observational equality descends exactly when preserved by every admitted transition. Ring operations require their own congruence conditions. |
| 2 | Equivalence by all future observations gives the coarsest stable refinement and the least state count. |
| 3 | For r=2k+ε, use two W-coordinates at levels k+ε and k. The size is p^(2r), the unit count (p²−1)p^(2r−2), and the center size p^(k+2ε). |
| 4 | Left unit periods stay unchanged or multiply by p. Conjugation fibers have an explicitly affine return map with a separate case of order dividing p+1. |
| 5 | Leading twists decide the valuation if the terms clash. If they agree, deeper terms are required. Exact families and exceptions are supplied. |
| 6 | An adjacent swap is invisible iff its contextual additive commutator vanishes modulo the target ideal. A sequence of such swaps is invisible. |
| 7 | An additive ideal absorbs all individually negligible errors at a fixed absolute precision. Subsequent denominators or unit normalization can change the visible scale. |
| 8 | Yes, for the stated observation family. Conjugation allows central cosets. Left π requires the full quotient at even depths. |
| 9 | At even depth the conjugation operation set gives p^(3k) classes instead of p^(4k), with an exact lower bound from distinctions. |
| 10 | Evaluation can discard raw order, and finite local reductions lose high digits and possibly global realizability under a height cap. |
| 11 | Entire formal class through p^(r−1) suffices when p^r>4D. Torsion-lifted bound uses m²p^r>4D under the inherited full-observation assumptions. |
| 12 | Fixed-rank volume gives necessary r≥log_p D−O(1) for the full local observation with fixed p and order, matching the sufficiency scale. |
| 13 | Yes. Use ordered transition indicators or coordinate matrices without changing multiplication order. |
| 14 | The explicit-state realization has p^(2r) symbols per bond. A dense table expands quadratically in that count. This overhead does not apply to all representations. |
| 15 | The transition-counting interface is exact and proved here. PGA-019 is optional and unused as a dependency. |
| 16 | The count formula beats state enumeration in this model. No gain over optimized classical coordinate kernels or reconstruction was proved. |
| 17 | The two stated supersingular CM orders realize the quotient through their formal-group jets. Geometric endomorphisms must be distinguished from base-field endomorphisms. |
| 18 | Stability, contextual error bounds and deterministic chains generalize. The exact depth, center and parity formulas depend on the local algebra. |
| 19 | A compatible model, action and arithmetic observation identification are needed. Ordinary or higher-dimensional cases do not inherit this quaternion presentation. |
| 20 | No new RH or BSD implication follows. |
| 21 | The exact all-future state count dichotomy and its affine conjugation lift formulation merit focused priority review. |
| 22 | Abstract future equivalence, its quotient transitions, two-probe criterion and integer cardinality identities are fully Lean-formalized. Other coverage is scoped above. |
| 23 | Unknown orders, bounded coset feasibility and nonlinear observation stabilizers remain computational barriers. |
| 24 | Investigate exact local descent in an authorized later round, separating observation kernels from actual global classes. |

## Counterexamples and benchmark inventory

Left ideals and conjugacy classes fail multiplication compatibility. An observation quotient can become trivial as compression when a future operation recovers its missing coordinates. Low depth cannot separate central shifts or arbitrary global elements. The p=2 and p=3 small-unit tests display exceptional power growth. Finite quotient periodicity does not force characteristic-zero periodicity. A dense tensor encoding carries substantially more data than direct coordinates for specified word evaluation. The [benchmark](../noncommutative/quotient-dynamics/benchmark-results.md) separates exact formula counting, full partitioning, quaternion powering, matrix powering and the scalar negative control. Setup for arbitrary residue fields and general lattice complexity remain outside those timings.

## Independent review instructions

At the pinned head, ChatGPT should verify the center staircase, both directions of minimal observation recovery after left π, and the identification of kernel cosets with stable dynamics. Claude should independently derive the affine return map, small-prime cases, height lower bound and chart-dependent geometric checks, then replay Lean and the exact numerical script. Both should record the tested head, review mathematical priority separately, and distinguish written proofs, verified components and benchmark comparisons.
