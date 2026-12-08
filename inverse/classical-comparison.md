# Classical comparison

| Method | Domain and output | PGA result |
| --- | --- | --- |
| Gaussian elimination, Smith or Hermite normal form | Exact rank, integral solvability and lattice parametrization | Use in the unbounded signed system first. Box and inequality feasibility still matter. |
| Toric ideals and Markov bases | Nonnegative fibers and connectivity by certified moves | A kernel basis need not connect every nonnegative fiber. Counting or separating observations is a separate task. |
| Lenstra or Barvinok | Feasibility or count at fixed dimension with general binary coefficients | Stronger parameter generality than fixed-carry bounds in this round. |
| Presburger automata | Digits recognize linear arithmetic and support projection | Our two-value state aggregation is a concrete specialization for counting and canonical recovery. |
| CRT and bounded division | Integer residue reconstruction or recovering exponents given primes | Classical and reproducible, with prime basis discovery a separate input cost. |
| Classical factoring | Trial division, Pollard methods, ECM, quadratic and number field sieves | No PGA replacement. ECM is sensitive to factor size. General number field sieve complexity estimates are heuristic. The Lenstra–Pomerance randomized expected bound is rigorous in its stated model. |
| Discrete logarithm | Invert powers in a specified group | The group and its kernel are given differently from integer prime support. No reduction or speedup is derived. |

The exact separation conditions and carry recursion are project-specific applications of classical linear, coding, and automata ideas. The paper trail places no novelty claim on the underlying theorems. [Literature audit](../explorations/pga-007-literature-review.md)
