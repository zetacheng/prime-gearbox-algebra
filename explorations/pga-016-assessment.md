# PGA-016 assessment

## Pinned continuity

This round stacks on PGA-015 PR #24 at 9e49e26da469f172495302a7b00b0e5ca9ba3039, still pending independent review. Main was 5b264a6d2d7c6a7f6e72fcb4ca2d3b0bc6a965d8 at inspection. PRs #1–4, #7–10, #14–24 were open with no submitted GitHub reviews in the API check. Requested 001–015 pins are in the stacked ancestry. PGA-019 remains separately pinned on PR #21. No theorem or computation of PGA-016 requires it. Historical proof records are inherited. This round reuses the scope of PGA-006/009 formal group statements, generic future observations from PGA-014 and exact PGA-015 tangent and Tunnell regressions. The original RH repository and proposals for subsequent directions are unchanged.

| Task | Decision | Scope |
|---|---|---|
| A | A | Compatible quotient criterion, exact finite inverse limit, and obstruction without exactness. |
| B | B | Quantitative torsion and deep norm/log results in the specified local discs. |
| C | B | Two-axis size certificates and exact finite invariant recovery under model bounds. |
| D | B | Exact obstruction layers and inherited arithmetic replay. Higher E₃₃₇ structure unresolved. |
| E | B | Finite word span and exact bounded loss sufficient for information growth. |
| F | B | Sharp transform thresholds and classical interpolation controls. No L-function identification for a Selmer module. |
| G | C | Exact computational comparisons and scoped BSD interfaces. No improved general arithmetic algorithm. |

## Theorem and certificate inventory

| Result | Class | Written, Lean and exact evidence |
|---|---|---|
| I, compatible inverse-limit quotient | [K,V] | Written compactness/ML boundary. Lean compatibility and quotient descent. Finite measure projection and half-precision controls. |
| II, formal-group valuation tower | [K,V] | Written primitive torsion and deep norm image. Exact elliptic supersingular and Lubin–Tate models, ordinary binomial alternative, inherited ramified regression and quadratic norm tests. |
| III, finite μ and λ | [V,N? for two-axis synthesis] | Exact cone and bounded errors, rounded finite certificates, full ambiguity description for finite Taylor data. Numerical independent modular polynomial and matrix checks. |
| IV, obstruction depth | [K,V] | Written finite layer identity and compact lift proof. Lean list-block difference theorem. Replayed exact conic pairings at 17 and 337. |
| V–VI, minimal observations and growth | [K,V,N? for comparison use] | Written finite Hom span, exact finite comparison kernel bound, and matched information size. Abstract examples change μ, λ or a bounded term. |
| VII, interference | [K,V] | Written normalized reduction and precise counterexamples. Finite cancellation controls. |
| VIII–IX, finite measure/analytic bridge | [V,N? for paired sharp thresholds] | Written weighted nilpotence and maximal moment prefix. Lean cutoff inequality only. 36 exact cases using cyclic sums and independent polynomial reduction, and two classical interpolation evaluations. |
| X, compression obstruction | [K,V] | Non-ML, non-Λ-linear and failed reduced-observation examples with exact algebraic data. |

Numerical [certificates](pga-016-certificates.jsonl) and [benchmarks](../iwasawa/benchmark-results.md) are distinct from written proofs. Lean formalizes compatible threads, observation quotient identities, elementary inequality and length components and finite integer regressions. It does not formalize full Iwasawa modules, Galois descent, measure bases or analytic interpolation in this round. The independent review has not yet been submitted.

## Answers 1–30

| # | Finding |
|---:|---|
| 1 | Each transition must send its observation kernel into the previous kernel. |
| 2 | Finite-layer exactness identifies the limit quotient by the inverse limit of its kernels. Compression survives exactly when that kernel is nonzero. |
| 3 | Higher coefficient residues, class lifts and distinct eventual observations can be invisible at low levels. |
| 4 | Exact primitive torsion scaling and deep formal norm image follow in the stated models. No general new individual elliptic coefficient formula is asserted. |
| 5 | Height and open-disc torsion valuations are intrinsic under integral unit coordinate changes. Individual high coefficients and residues need not be. |
| 6 | For a series take least valuation and first normalized nonzero degree; for a module use characteristic ideals or the specified elementary model. |
| 7 | Yes, with sufficient coefficient bounds, or finite cone and error bounds for size data. |
| 8 | With an unbounded tail and no observed unit, smaller μ and a later λ are possible. |
| 9 | Equal normalized reductions can cancel, raising λ or μ. Multiplication adds both. |
| 10 | Finite lengths and maps identify elementary divisor counts up to the cutoff, subject to the finite layer assumptions. |
| 11 | Sha(E₃₃₇)[4] is (Z/4)^2; the relevant Sel8 image was not recovered. |
| 12 | The E₃₃₇ first pure pairing is zero even though there are nonzero obstructions; repeated lift images are separate. |
| 13 | Yes, by the common all-future kernel; for finitely generated Λ-linear data the span of tests is finite. |
| 14 | Yes for finite coinvariants under bounded comparison loss. The two-axis law has λk on the certified cone. |
| 15 | Torsion and finite ordinary coinvariants for the ordinary growth formula, and explicit model and observation error hypotheses for finite data. |
| 16 | At least one state per distinguishable profile, attained by retaining the class. Both moment-window thresholds have counterexamples at their boundary. |
| 17 | Yes, the two-copy examples change μ, λ or only a bounded constant. |
| 18 | Measures on a cyclotomic group, the stipulated formal local point models and the two given finite Selmer examples. |
| 19 | The generic observability and growth comparison do not establish verification for a chosen Selmer control map. |
| 20 | Yes at the exact finite-window thresholds, or at all levels for an integral bounded measure. |
| 21 | Exact measure interpolation at finite-order characters and a checked standard Dirichlet-branch example; no new elliptic interpolation theorem. |
| 22 | No new ideal equality or divisibility. Classical control and signed results require separate hypotheses. |
| 23 | Classical formulas beat the chosen dense baselines under their hypotheses; no speedup against optimized general arithmetic software. |
| 24 | Explicit output-size bounds and scoped modular polynomial, elementary length and finite certificate complexity. |
| 25 | Lean verifies listed abstract and elementary components only. |
| 26 | Paired finite measure thresholds and quantitative observable-size comparison may merit priority review. |
| 27 | Local norm and finite obstruction inputs only. No new BSD implication. |
| 28 | No rigorous new RH implication. |
| 29 | Unknown arithmetic control errors, lack of higher descent for 337, and no arbitrary reconstruction from finite precision. |
| 30 | If authorized, examine multivariable compatible observations, torsion and appropriate characteristic-ideal replacements. |

Counterexamples cover failed compatibility, non-Mittag–Leffler integer reconstruction, finite loss with faithful infinite observations, descending kernels for non-Λ-linear shifts, reduced-target loss, free and infinite ordinary coinvariant modules, arbitrary valuation cancellation and indistinguishable finite torsion tails. The computational and literature inventories document scope and priorities separately.

## Independent review

ChatGPT should independently check the bounded inclusion kernel with one versus two generators, the two-axis recovery and the finite-span argument. Claude should check both sharp measure thresholds and the unique weighted reduction branch, then independently rederive the local trace and obstruction arguments. Both should report the exact reviewed head, replay Lean and the arithmetic suites, and assess priority without conflating finite experiments and analytic theorems.
