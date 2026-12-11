# Equal-output modular cubic benchmarks

Degree 3 in the fixed chart on \(y^2=x^3-x\), \(p=5\). Median of nine calls in microseconds, peak separately traced Python allocation in bytes. Both methods return the same coefficient modulo \(5^H\). Cold acquisition of the baseline input cubic jet took 164 µs and 2,008 traced bytes; the closed form uses the proved chart identity. The baseline composes degree-three truncations by binary powering and uses the same requested precision.

| Iteration \(k\) and precision \(H\) | Binary composition | Closed formula | Compositions |
| --- | ---: | ---: | ---: |
| 3, 8 | 15.52 µs | 0.32 µs | 3 |
| 50, 8 | 25.61 µs | 0.30 µs | 8 |
| 50, 101 | 46.11 µs | 0.75 µs | 8 |
| 1,000, 2,001 | 1,895.82 µs | 31.15 µs | 15 |

At the largest precision the baseline and formula used 14,464 and 6,308 traced bytes, respectively. There are three active coefficients, no digit-DP state table, and the largest modulus occupies 4,647 bits. For \(k=50,H=8\) the staircase certifies the zero residue immediately in 0.12 µs, faster than evaluating the formula at 0.31 µs, with identical output. This is a fixed-degree and chart-specific comparison. It establishes neither a general variable-degree speedup nor superiority over fast algebraic algorithms. [Exact benchmark record](../../../explorations/pga-009-benchmark.txt)
