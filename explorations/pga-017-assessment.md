# PGA-017 assessment and independent review package

PGA-016 commit **9309138a5b1e60eaa35bc07103403d3df34baab3** is the exact parent. It is an explicitly stacked base on PR #25. The pinned rounds PGA-001 through PGA-016 are ancestors. The GitHub research PRs were open at preparation and no submitted review was visible in the review-list checks. This status is separate from review and correction material archived in the repository. The proofs here derive their arithmetic formulas directly. Earlier rounds supply normalization, one-variable valuation and Amice examples, local observation and lattice terminology, and antecedents for the experiments. PGA-019 PR #21 is optional background, outside the ancestry and unnecessary for the theorems.

| Task | Decision | Scope |
| --- | --- | --- |
| A | B | Exact coupled piecewise-linear resource family and general fiber description |
| B | B | General initial-form criterion under the stated DVR hypotheses, with restricted formal-group and integral torsion examples |
| C | B | Exact anisotropic elementary and coupled models with comparison bounds and reconstruction within a declared spectrum |
| D | B | General linear quotient identity and finite measure examples, without a general arithmetic control theorem |
| E | B | Polarized prime-to-characteristic separation and sharp two-generator genus-two case |
| F | A | Complete finite reconstruction criteria for bounded integral measures in the stated raw-moment model |
| G | C | Exact benchmark and encoding bound versus a named baseline, limited arithmetic and analytic applications |

## Theorem inventory

| Candidate | Status and evidence |
| --- | --- |
| I | [V] Written exact three-column resource law. Lean verifies the cap lower bound and arithmetic identities. |
| II | [K/V] Written graded substitution argument with explicit mixed survivor. Exact finite checks. |
| III | [V] Written finite quotient and comparison formulas, including a coupled growth term and unbounded pseudo-null loss. Exact checks for coupled orbit counts and top-slice loss. |
| IV | [K/V] Written interpolation, identifiability and error bounds for a fixed multiaffine model. Exact interpolation controls. |
| V–VI | [K/V] Written minimal stable module and joint cardinality theorems. Exhaustively checked small finite models. |
| VII | [V] Written Rosati separation and sharp bound on a specified genus-two sublattice. Exact equation and modular norm checks. |
| VIII–IX | [K/V/N?] Written complete monomial support, sharp two-way thresholds and minimum raw-moment counts. Classical nilpotence index credited separately. Independent group-ring and polynomial experiments. Lean verifies the weighted resource-bound arithmetic. |
| X | [V] Written axes-supported measures with complete loss of compression after swap. Exact enumeration. |
| XI | [V] Proved exponential relative reduction in slots/visited indices compared with rectangular scanning in a fixed \(q,k>1\) family. [H] Advantage against optimized transforms remains open. |

## Thirty-four research questions

| # | Finding |
| --- | --- |
| 1 | Coordinate normalization, collision fibers, resource accounting on finite configurations and leading residues extend as written. |
| 2 | Unconditional weighted composition equality and a universal one-variable growth shape fail with mixed directions. |
| 3 | Interaction requires specifying a baseline and objective. The coupled generator saves \(\min(a,b,c)\) units in the chosen objective. |
| 4 | Yes. \(p^sT_1T_2\) follows from exact leading cancellation and is invisible under both coordinate-axis restrictions. |
| 5 | A weighted lower bound with equality precisely when the composite initial form survives. |
| 6 | Formal dimension, finite-height torsion ranks, and slopes are intrinsic in their proper settings. Anisotropic coefficient valuations can change with the chart. |
| 7 | Semilinear matrix composition is an exact interface once real Dieudonné data are supplied. No reconstructed Dieudonné module of an unknown variety is established. |
| 8 | Free, \(p\)-power torsion, coordinate, evaluation, and coupled group-relation lengths are tabulated. |
| 9 | Pseudo-null contributions and comparison loss can grow like \(\prod_{j>1}q_j\). |
| 10 | Yes in the specified piecewise multiaffine regime using independently varied axes and precision. |
| 11 | Full column rank is necessary and sufficient in the unrestricted coefficient model. With bounded errors use the explicit inverse-row estimate. |
| 12 | Yes. The modules killed by \(T_1\) and \(T_2\) have identical diagonal lengths. |
| 13 | The quotient by the intersection of the kernels of all future observations. |
| 14 | The kernels may be redundant or complementary. Mixed relations can change the finite growth terms themselves. |
| 15 | Yes. Swap turns one marginal into both in the axes-supported array model. |
| 16 | Any exact encoding needs at least the size of the joint observed image in states. The minimal stable quotient attains it. |
| 17 | Joint overlap is the log cardinality of the common quotient, exactly mutual information for uniform finite-module input. |
| 18 | Full prime-to-characteristic torsion factorization and Rosati positivity hold for polarized abelian varieties. The genus-two application concerns a certified sublattice. |
| 19 | \(m^2q_{\min}>4D\) suffices on the full lattice; in the specific genus-two lattice the exact odd-modulus threshold is \(4\lceil m/2\rceil^2\). |
| 20 | Effective coordinate recovery requires the known lattice and observation matrices or an equivalent explicit description. |
| 21 | Forward safe indices have \(\alpha_i<A_i\); reverse sufficiency requires all indices with total content charge below \(k\). |
| 22 | The reverse exclusive rectangular cutoffs are \(B_i\), and the least inclusive total and weighted degree cutoffs are \(D_1,D_w\). They are optimal within each window shape. |
| 23 | Yes. The surviving support is the unique least complete raw-moment set and can be strictly smaller than either window. |
| 24 | The augmentation ideal index is classical Clark–Schauz. |
| 25 | Exact mixed support, anisotropic coupled finite lengths and sharp genus-two observation bounds quantify data lost by independent views. |
| 26 | In the explicit rectangular moment encoding only, the exact sparse input support is smaller. No general contraction improvement follows. |
| 27 | No optimized classical algorithm has been improved in an end-to-end comparison. |
| 28 | Support generation is output-sensitive and gives an exponential relative slot advantage over rectangle scanning in the specified family. Compact input can encode enormous outputs. |
| 29 | Lean checks finite resource and weight arithmetic and example controls, as scoped below. |
| 30 | The sharp sparse measurement synthesis warrants independent literature review. |
| 31 | No new implication toward generalized BSD. |
| 32 | No new implication for RH. |
| 33 | Missing general anisotropic arithmetic control, efficient acquisition of mixed moments, and certified geometric endomorphism lattices beyond the specified model. |
| 34 | A future authorized round could test full costs of sparse mixed observations and identify a concrete useful noncommuting representation. |

## Counterexample inventory

- Unrestricted composition equality fails at arbitrary depth or exact zero.
- Independent target costs fail for a shared generator. Reversing the feasible-domain comparison can reverse the sign.
- Pseudo-null comparisons can incur unbounded finite-level kernels. Diagonal measurements miss distinct coordinate support.
- Marginals miss mixed measures. Omitted surviving moments, and forward moments past the safe box, each have explicit indistinguishability witnesses.
- A later operation can eliminate all compression. A nonzero endomorphism can have positive-dimensional kernel.

## Formalization, experiments and limits

The [Lean source](../PGA/Multivariate.lean) proves the directional budget inequality and one-direction sharp witness, the exact affine resource calculation and bound, and finite observation arithmetic controls. The [isolated regression](../tests/Multivariate.lean) exercises these components. The [axiom audit](pga-017-lean-audit.txt) covers every named PGA declaration. The proofs about measures, group schemes, Iwasawa modules and abelian varieties are written mathematical proofs and applications of the referenced theory.

The [exact JSONL](pga-017-certificates.jsonl) records independent finite polynomial and cyclic-group-ring comparisons at \(p=2,3,5\), coupled growth controls, observation tests, and arithmetic checks for the explicit geometry. The genus-two tests check equations and norm-lattice kernels, while torsion factorization is justified by the written geometry. The mixed formal torus computation is exact. A full multi-coordinate supersingular coefficient atlas, actual higher-dimensional Selmer data, and evaluation of general abelian variety endomorphisms were outside the established computational scope. The [benchmarks](../multivariate/benchmark-results.md) compare support enumeration only.

## Independent review

ChatGPT and Claude should independently verify the minimum-weight reduction and omitted-monomial witnesses, finite comparison proof and anisotropic counterexamples, quotient-map geometry and Rosati trace, and the matching sharpness witnesses. Rerun Lean 4.19.0, the axiom audit, exact regressions and benchmark. Review classical priority separately. Record dispositions for written proof, Lean, exact arithmetic, computational claims and unresolved arithmetic applications. This document records the submitted evidence and leaves independent review pending.
