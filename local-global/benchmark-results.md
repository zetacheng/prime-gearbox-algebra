# Exact equal-output benchmark

Each row supplies embedded generators and requests the same canonical HNF divided by \(N\). Five-run median microseconds and separate traced allocations in bytes include CRT preprocessing. The small exhaustive baseline tests every residue class then computes the same HNF. No factorization or discovery of local generators is included in either input. All runs use exact Python integers.

| Dimension and moduli | CRT/HNF time | Exhaustive time | Candidate residues |
| --- | ---: | ---: | ---: |
| 2; 2 | 8.64 µs | 16.97 µs | 4 |
| 2; 4,3 | 11.86 µs | 162.38 µs | 144 |
| 3; 4,3 | 16.66 µs | 1,251.65 µs | 1,728 |
| 4; 4,3 | 20.77 µs | 15,059.78 µs | 20,736 |

For the last pair the constructor submits seven rows and uses 2,736 traced bytes, versus 16,080 for enumeration. For a fixed scalar CRT query with three primes, direct classical idempotents beat the generalized iterative routine (1.39 vs 2.01 µs), with different memory overhead. The arithmetic count difference is elimination on \(d+\sum g_\ell\) rows instead of visiting \(N^d\) residues. This is a classical CRT/HNF specialization. No superiority to optimized HNF, SNF, local order or descent routines is claimed. [Exact benchmark record](../explorations/pga-011-benchmark.txt)
