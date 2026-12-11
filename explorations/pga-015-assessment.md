# PGA-015 assessment

## Continuity and independence

PGA-015 is stacked on PGA-014 PR #23 at 00ed864a1d44d49f4fe5b5bca232e61389b2c72b, pending independent review. Main was 5b264a6d2d7c6a7f6e72fcb4ca2d3b0bc6a965d8. PRs #1–4, #7–10 and #14–23 were open with no submitted GitHub reviews at inspection. Prescribed 001–014 pins remain in ancestry and the PGA-019 head remains separate in PR #21. The original RH repository is untouched.

PGA-007 supplies the fiber viewpoint, PGA-011 the explicit isogeny and rational-cross-product controls, and PGA-012 the known-lattice analogy. In PGA-014, the generic observation maps and all-future equivalence apply abstractly with V a finite vector space, O=L, and admitted linear T_i. The arithmetic cases use actual Kummer squareclass coordinates and specified pairing evaluations, with no auxiliary transition invented for a fixed Selmer space. PGA-019 contributes no premise or code dependency. No authorization to start PGA-016 or change subsequent directions is inferred.

| Task | Decision | Scope |
|---|---|---|
| A | A | Joint fibers and exact distinctions between compatibility, approximation and global existence. |
| B | B | Full split 2-descent ranks, exact Kummer observation bits and specified isogeny comparison. |
| C | B | Actual first pairing detection/exclusion and an invisible-obstruction example; full Sha remains out of scope. |
| D | B | General linear theorem plus arithmetic coordinate/pairing instantiation. |
| E | B | Bounded height and known-lattice separation; no unknown generators or saturated basis inference. |
| F | B | Exact local formula and finite arithmetic proof checks with classical benchmarks. |
| G | C | Explicit arithmetic constraints relevant to future BSD work; no general or leading-term theorem. |

## Results and verification inventory

| Result | Class | Written proof | Formalization and experiments |
|---|---|---|---|
| I, local-to-global fibers | [K,V] | General abelian cosets and Kummer exact sequence | Joint killing and equality lemma; finite reconstruction controls |
| II, minimal actual observation bits | [V] classical ingredients | Odd normalized pure and full Selmer labels via sign, dyadic parity and selected prime bits | Ten matrix examples, exhaustive kernel and odd-local checks; arithmetic identification is external plus written |
| III, stable linear quotient | [K,V] | Kernel, dual, minimality and typed extension | Generic abstract stabilization and future vanishing in Lean; 32 independent finite enumerations and sharp shift chain |
| IV–V, pairing and obstruction | [K,V,N? for uniform information comparison] | Radicals, precise preservation criterion, full tangent computations for 17 and 337 | Lean abstract pairing descent, concrete dyadic/symplectic arithmetic; not the arithmetic Cassels theorem |
| VI, height-bounded reconstruction | [K,V] | CRT rational and known-lattice uniqueness | Existing Lean cross-product theorem; 286 grid checks and realizable-but-above-bound control |
| VII, certified computation | [K,V] | Standard XOR elimination and modular arithmetic | Kernel basis and exact counts with explicit classical comparisons and arithmetic preprocessing boundary |
| VIII, local impossibility | [K,V] | Reichardt–Lind proof with Jacobian and exact period | Lean residue arithmetic, independently computed local controls |

The [certificate inventory](pga-015-certificates.jsonl) contains exact rank matrices, pairings, dyadic witnesses, Tunnell counts and cross-checks. Independently written reference methods are numerical cross-checks, not independent review of the final mathematics. The Lean audit and standard-library experiments are separate from the cited Kummer, Monsky, Cassels and Tunnell theorems. There are no accepted placeholders or added axioms.

## Answers 1–28

| # | Finding |
|---:|---|
| 1 | Joint data must lie in the global image and determine a unique object exactly if its permitted fiber has one member. |
| 2 | The cokernel is the unrestricted tuple obstruction. For a Selmer covering the exact existence obstruction is its image in Sha[m]. |
| 3 | Kummer exactness, Selmer and Sha, rational reconstruction, Cassels pairing and the classical linear observability theorem are established. |
| 4 | An m-torsion cohomology class whose local values lie in Kummer images, describing a locally soluble covering. |
| 5 | It need not give a rational point, point height, basis or saturation, and even a rational point class is modulo m. |
| 6 | Yes. In odd split descent, s selected valuation bits suffice for a pure dimension of s. Two further sign and parity bits give the full label. |
| 7 | No. E₁₇ and E₃₃₇ each have three nonzero pure labels and no rational points in those classes. |
| 8 | Their torsors are locally trivial everywhere and globally nontrivial. |
| 9 | Nonzero Hilbert-symbol pairing excludes realizability. At E₁₇ the full pairing detects all nonzero pure obstructions. |
| 10 | At E₃₃₇ the entire first Cassels pairing vanishes, although all three nonzero pure labels obstruct. |
| 11 | Quotient by the largest common invariant subspace of the observation kernel. |
| 12 | Yes. Its size follows from the rank of the stable dual pullback span. |
| 13 | The abstract all-future equivalence applies, and the actual odd curve case uses selected valuation observations rather than invented dynamics. |
| 14 | Exactly when the discarded kernel lies in the rational Kummer image. This is a strict condition on arithmetic data. |
| 15 | Additional observations can remove all compression. The shift attains the abstract bound. Higher descent needs typed maps, not arbitrary endomorphisms. |
| 16 | Modulus M>2AB for a rational coordinate in the stated box, plus a separate y sign or sufficiently informative residue for a full curve point. |
| 17 | Full bounded reconstruction via the height pairing requires known generators, torsion and saturation, plus certified height comparison data. |
| 18 | No. Standard Gaussian elimination and Euclidean rational reconstruction are the fastest tested paths. |
| 19 | A parity-chain representation is exact; there is no advantage over the established linear algorithm here. |
| 20 | Polynomial cost once the finite matrices or residue data are supplied. Construction, factorization and unknown height lattices are separate. |
| 21 | The rank, pairing and coordinate-readout results use the specified actual curves, with odd normalization scope explicitly guarded. |
| 22 | Abstract kernel, stabilization and pair factorization statements and finite integer certificates. Not the cohomology or the complete arithmetic pairings. |
| 23 | The exact same-first-dimension contrast between arithmetic obstruction retention and loss, and the specified bit budget, merit focused priority review. |
| 24 | Exact algebraic ranks and finite 2-primary constraints on two curves, with no leading-value formula proved. |
| 25 | Analytic nonvanishing/order or another theorem identifying it for the relevant curve, plus further invariants for the leading term. |
| 26 | There is no rigorous new RH implication. |
| 27 | Higher descent at larger levels, effective local-class construction, and saturated height-lattice inputs are the principal barriers. |
| 28 | Subject to authorization, work with a fixed p-adic formal-group, local Kummer and Iwasawa setup, and test the actual comparison maps and control hypotheses. |

## Review request

ChatGPT should derive the odd-prime tests independently, check the torsion calibration and two-mode bit theorem, and verify the quotient criterion for preserving the Sha label. Claude should rederive the Cassels local tangent symbols, the Sel4 image to Sha[4] diagram and the Tunnell orientation and counts; review the Reichardt–Lind Jacobian and the cited classical hypotheses. Both should pin the head and separately replay Lean and arithmetic before assessing priority.
