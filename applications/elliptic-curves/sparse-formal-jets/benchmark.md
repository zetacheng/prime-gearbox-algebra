# Exact checks and benchmarks

Run with Python 3.10 or later from the repository root.

```sh
python3 scripts/pga_020_exact.py > /tmp/pga-020-certificates.jsonl
diff -u explorations/pga-020-certificates.jsonl /tmp/pga-020-certificates.jsonl
python3 scripts/pga_020_benchmark.py
```

The first command verifies 45 small map examples over the quadratic CM fields, using the independent implicit-series solver and the inherited Weierstrass addition implementation. It validates 4,000 outputs across four large trajectories and cross-checks selected indices by a separate generic section recurrence. The JSONL records output counts and model data. The generator checks the selected field elements individually before emitting those records. The additional arithmetic controls include both Frobenius sides, noncommuting phases, rational and high-order charts, leading-unit cancellation on both CM models, and raw coefficients failing additivity. The calibrated finite digits in the tests are correctness controls.

The timings below are a sample in milliseconds, using x86-64 and Python 3.12.16. Representative map coordinates are \((1,1,1,0)\). Peak values are Python allocations measured separately with tracing. They exclude already prepared input objects and interpreter overhead. Each timed phase starts with the previous phase's result already available. Actual run-to-run variance and hardware differences apply.

| \(p\), model | \(r\) | Convert | Prepare | Shared section | Dense reference |
|---|---:|---:|---:|---:|---:|
| 3, \(1728\) | 4 | 1.058 | 0.124 | 0.038 | 0.151 |
| 5, \(0\) | 3 | 1.054 | 0.362 | 0.064 | 0.169 |
| 7, \(1728\) | 3 | 1.962 | 0.971 | 0.064 | 0.697 |
| 11, \(0\) | 2 | 2.065 | 8.349 | 0.106 | 0.112 |

Here the dense reference has a lower total cost after common map conversion. At \(r=48\), shared evaluation uses 47 transitions and restarted evaluation uses 1,128. Both use the same precomputed phase polynomials and exact transition code. This comparison isolates repeated work. Classical batched Cartier uses the shared strategy.

| \(p\), model | Prepare | Shared \(r=48\) | Restarted \(r=48\) | Shared \(r=2000\) | Shared peak at \(r=2000\) (bytes) |
|---|---:|---:|---:|---:|---:|
| 3, \(1728\) | 0.117 | 0.571 | 13.616 | 26.762 | 17,392 |
| 5, \(0\) | 0.400 | 1.344 | 34.313 | 64.110 | 17,912 |
| 7, \(1728\) | 1.235 | 1.993 | 36.941 | 69.399 | 17,936 |
| 11, \(0\) | 7.568 | 5.938 | 130.384 | 222.953 | 19,056 |
| 19, \(1728\) | 38.354 | 7.431 | 164.419 | 294.143 | 19,896 |
| 31, \(1728\) | 315.720 | 18.621 | 441.225 | 781.281 | 21,656 |

At \(p=31\), setup peaked at 114,472 bytes, illustrating why a phase-only comparison understates cost. For \(p=5,r=2000\), the tested rational chart took 8.199 ms to convert the prepared map, 1.772 ms to prepare, and 237.739 ms for the section trajectory. The corresponding unshifted original-chart trajectory took 64.110 ms. The benchmark also measures compact Frobenius shifts. These timings do not establish a crossover against optimized algebraic-series algorithms.
