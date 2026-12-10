# Exact benchmarks

Both algorithms in each comparison return the same result. The measurements are CPython wall times, median of three untraced runs, with independent traced Python allocation peaks. [Raw measurements](../../explorations/pga-015-benchmark.jsonl) · [Script](../../scripts/pga_015_benchmark.py)

| Monsky dimension | Candidates for scan | Elimination ms | Syndrome chain ms | Enumeration ms |
|---:|---:|---:|---:|---:|
| 2 | 4 | 0.0021 | 0.0034 | 0.0036 |
| 8 | 256 | 0.0015 | 0.0246 | 0.1383 |
| 14 | 16,384 | 0.0036 | 0.7647 | 10.7156 |
| 18 | 262,144 | 0.0054 | 28.0501 | 174.2236 |

At dimension 18, constructing the matrix took 0.0350 ms, more than elimination. The factors are supplied to both timings; general factorization is outside this comparison. For the smallest case the 0.0074 ms entry setup exceeds all three calculation paths. Thus preprocessing can dominate small cases, and the table is not an end-to-end general descent estimate. Polynomial elimination is the classical baseline and the fastest method tested here. The readout count theorem is an information result.

For a rational height box with A=B=130 the extended Euclidean reconstruction took 0.0014 ms, versus 2.8871 ms for direct enumeration under the same separation cutoff. The exact certificate checks 286 residues across several complete small boxes. Both fast paths use established algorithms. SageMath and Magma were unavailable in the execution environment, so external cross-checks are source theorems and the independent finite calculations recorded in the certificate, not software timings.

The syndrome chain counts assignments by exact sparse transfer on cumulative row parities. Its zero-boundary scalar agrees with elimination, and it retains 131,072 reachable syndrome states at dimension 18. This is a restricted tensor/transfer baseline; no optimized external contractor was used.
