# PGA-019 assessment

## Base, sources and review

PGA-019 uses the explicitly stacked PGA-012 head ac981c62d5702371c5b3dd1831544e1e078c46db. At the status check, main was 5b264a6d2d7c6a7f6e72fcb4ca2d3b0bc6a965d8. PRs #2, #3, #4, #8, #9, #10 and #15–20 were open and the review API returned no submitted reviews for those PRs. The initialization and roadmap PRs #1, #7 and #14 were open drafts. No branches or research PRs for PGA-013 through PGA-018 were visible in the repository checks. The proposed second-stage entries retain their original status. Historical source review is separate from these PR states. RH #44 is the independently reviewed source at e8c12ce575806143963bd6a7560c76393f6a50ff.

Main mathematics is proved in the new notes from finite definitions without an assumption that an earlier PGA result has been approved. Inherited connections and corresponding replay commands cover normalization and resources (001–002), cancellation and higher jets (003–005), formal arithmetic and inverse digit methods (006–007), coupling (008), local coefficient and endomorphism laws (009–011), and the known-order application boundary (012). Existing golden files and audit regimes are preserved. The published inherited exact CI commands were replayed locally.

| Task | Decision | Scope |
|---|---|---|
| A | A | Finite commutative semiring and prescribed ordered products. |
| B | A | Exact finite boxed fibers and valid digit-state paths. |
| C | A | Discrete valuation and normalized precision semiring. |
| D | B | Exact equivariant quotient and quantitative exchangeable family. |
| E | B | Width costs, restricted conditional dyadic transfer, and unconditional polynomial fixed-family comparison. |
| F | B | Ordered reduction and faithful regular matrix model, with a complex amplitude model as a separate specialization. |
| G | C | Exact finite arithmetic examples and a two-row RH jet map. Broader computational advantage remains open. |

## Theorems and evidence

| Result | Research classification | Written proof | Lean 4.19.0 | Independent arithmetic tests |
|---|---|---|---|---|
| I. Finite collision and resource encoding | [V] standard sum-product applied to PGA | Yes | Integer indicator and finite sum lemmas | 48 boxed fixtures with direct enumeration and PGA-007 DP |
| II. Digit transfer | [V] weighted automaton interpretation | Yes | Integer transfer, scaling and sum regrouping | 22 explicit carry networks, plus inherited exact regressions |
| III. Anchored residue semiring | [V] project-specific synthesis | Yes | Integer residue certificate and divisibility lemmas | 432 precision checks plus deep and ramified controls |
| IV. Orbit-mass transfer | [V] classical lumping specialization | Yes | Constant-weight finite orbit sums | 36 seeded cases and independent full assignment check |
| V. Exchangeable-strand polynomial contraction | [K/V] classical symmetric power and weighted lumping, scoped operation bound | Yes | General finite transfer lemmas; bound and kernel formula written only | Matched benchmarks with slower controls |
| VI. Two-polynomial dyadic interface | [V] algebraic lift; [H] correctness of external contractor and applicability to a specific encoding | Conditional asymptotic consequence proved from external D.1 | External theorem and transfer unformalized | 60 instances via ordinary elimination |
| Two-row RH jets | [V] finite-boundary specialization of historical source | Yes | Original source already formalized in its own project | Source pin inspected |

Independent review of this round remains pending. The full PGA build and project-wide axiom audit cover only the named Lean developments. The experiments exercise independent algorithms and do not constitute a separate external review.

## Answers 1–28

| # | Finding |
|---:|---|
| 1 | Finite scopes over a semiring define exact arithmetic boundary tensors. |
| 2 | Finite contraction, factorization, marginalization and ordinary transfer are classical. |
| 3 | Bounded collision indicators and counts are exact, including signed rows. |
| 4 | Factorial-weighted coefficients use exact fractions or normalized uniformizer jets. |
| 5 | The recurrence is the contraction of a digit-state transfer. |
| 6 | Bonds have the reachable carry/history/total state sizes. The closed worst-case carry and precision factors are in the digit note. |
| 7 | Tropical contraction gives the grouped minimum for the specified expression. |
| 8 | Anchored residues propagate exactly to their precision. A finite anchor survives zero residue. |
| 9 | Adaptive precision eventually finds the finite depth of a nonzero result with sufficient coefficient access. Exact zero may require a different certificate. |
| 10 | Exchangeable binary strands contract on n+1 orbit states in place of 2^n states. |
| 11 | Certified divisible or sign-reversing orbit contributions can be discarded for the specified output. |
| 12 | There is an exponential-to-polynomial comparison against explicit full-state transfer for the stated family. |
| 13 | Relevant parameters include width, bond size, occupancy symmetry, input fences, cost range, precision and encoding. |
| 14 | D.1 directly covers its binary-edge dyadic-ring interface. |
| 15 | A bounded cost profile admits an exact conditional transfer. Other coefficient domains need a valid separate reduction. |
| 16 | Subdivision doubles edges. Nonbinary ports, precision, cost arrays and decision witness extraction incur the explicit additional costs. |
| 17 | The exchangeable explicit-fence family is polynomial unconditionally. The narrow linear-size Boolean-edge transfer is asymptotic and conditional on correctness of the external preprint. The cited #CNF crossover estimates do not generally transfer to PGA encodings. |
| 18 | Small inputs can favor classical bitwise transfer, and independent strands favor one-strand power. Sparse encoding can hide an enormous cost range. |
| 19 | Ordered products contract consistently with order preservation or through a faithful regular representation. |
| 20 | There is exact shared finite matrix-index summation for complex circuits. Physical realization needs additional hypotheses. |
| 21 | Partition/CRT/formal jet examples give exact representations. A number-theory-specific speedup remains open. |
| 22 | The digit interpretation agrees with the inherited DP. No improved general PGA coefficient algorithm is proved. |
| 23 | A known quaternion-coordinate box can be encoded. A lattice comparison remains preferable for affine data. |
| 24 | There is a precise finite two-row jet correspondence using the boxed input or a supplied finite admitted expression. |
| 25 | The dyadic two-polynomial lift and its use with the source theorem merit focused priority review. |
| 26 | Ordinary finite contraction, lumping, modular reduction, filtered leading terms and matrix chain composition are classical. |
| 27 | Open issues include large valuation ranges, adaptive zero detection, sparse-oracle cost, source replication and general graph-width comparisons. |
| 28 | Prioritize testing cost-profile lifts against strongest weighted contraction baselines on succinct arithmetic instances after review. |

## Counterexamples, complexity boundaries and next checks

- Boolean support retains neither signed sums nor exact counts. Mod-2 counting can erase feasible assignments.
- An equal-cost pair can have arbitrary finite depth, or zero. A vanished anchored residue neither removes that state's original minimum nor certifies exact cancellation.
- A boundary can break a symmetry and semilinear conjugates can sum differently from orbit size times one coefficient.
- Noncommutative factors cannot be arbitrarily permuted. The split matrix test supplies an explicit failure.
- A star gives dramatically different induced widths under two orders. Equality of outputs does not certify equal resource costs.
- Open computational tasks are stronger residue-specific pruning bounds, dyadic lifting with a large but sparse cost range, exact adaptive certificates under compact coefficient access, and comparison with optimized polynomial methods and weighted variable elimination.
- No new arithmetic implication for RH, BSD, or ABC follows. Neither the external ECDLP preprint nor the finite tests supplies evidence of a practical attack.

## Independent review instructions

At the exact PR head, ChatGPT should check the minimum anchor convention for a canceled bucket, the carry telescoping including terminal slacks, the uniform entry interface and polynomial-degree cap in Theorem VI, and the scope of the RH charged adapter. Claude should independently rederive the quotient matrix and incoming mass normalization, check the bit and graph-size accounting, replay the Lean audit and exact certificates, and compare the benchmark against a symmetric-power or polynomial baseline. Both should report the specific checked head and keep written proof, formal verification, source inspection and benchmark results distinct.

The [external evidence audit](../tensor-networks/external-complexity-review.md) separates the verified algebraic lift, the conditional time claim, the proof-bound crossovers and the measured classical comparisons. The source claim remains subject to independent verification. The external complexity consequence and the full profile lift are written-only (L0 at those stated scopes); Lean contains finite transfer and residue ingredients (L2).
