# Bounded valuation benchmark

The compared methods each compute the first positive solution and count through the same N, including the case of an empty fiber. The scan uses successive modular products, rather than expanded powers. The lifted computation includes initial order/class search, all lifts, CRT and count extraction. Timings are CPython wall time, median of three untraced runs, with a separate Python allocation trace. [Machine-readable benchmark](../explorations/pga-013-benchmark.jsonl)

| Family and constraints | N | Scan ms | Lifting and CRT ms | First, count |
|---|---:|---:|---:|---:|
| 3^n+5, dyadic depth 8 | 3 | 0.0041 | 0.0130 | none, 0 |
| 3^n+5, dyadic depth 10 | 30,000 | 19.3002 | 0.0128 | 11, 118 |
| 3^n+5, dyadic depth 10 and 7-adic depth 1 | 30,000 | 20.3137 | 0.0120 | none, 0 |
| 2^n−1, depths 4 at 3 and 2 at 5 | 30,000 | 20.4599 | 0.0099 | 540, 55 |
| 2^n−1, depth 2 at 1019 | 20 | 0.0189 | 0.0643 | none, 0 |

For the larger first case the exact scan used 30,000 updates and traced 1,424 peak bytes, versus 672 bytes traced for the lifted path. Preprocessing and merging times are stored separately in the JSONL records. The lifted path implements classical group lifting and generalized CRT. With a precomputed class, classical arithmetic already reduces counting to one quotient; there is no PGA-specific speedup beyond that baseline. Small bounds or large residue groups can favor scanning. No tensor-contraction speedup is claimed.

Computing the fully factored value of 2^37−1 by trial division took 0.8275 ms separately. This illustration does not add factorization to only one side of the equal-output benchmark. Exact verification uses direct residue-period or finite exponent enumeration. In applications that need all integer factors, charge bit evaluation, primality checking and complete factorization independently.
