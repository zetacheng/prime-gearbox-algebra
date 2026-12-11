# Matched end-to-end benchmarks

All methods receive identical sparse integer factors and return the same exact cyclic output. Tests time conversion, preprocessing, evaluation and group-coordinate output together. Times are medians of five runs in CPython on x86-64. Peak memory is separate traced Python allocation. The evaluator also records operation counters. Classical comparators use sparse cyclic convolution with cached factor conversion and a variant with consecutive factor powering by squaring. Specialized convolution libraries and broad quantum benchmarks were outside this comparison.

| Group fixture | Full engine, ms | Sparse cyclic, ms | Cyclic binary powering, ms | Engine / cyclic / powering peak bytes |
| --- | ---: | ---: | ---: | --- |
| Paired cancellation | 0.272 | 0.610 | 0.284 | 4448 / 9792 / 4704 |
| Large shifts | 0.820 | 0.900 | 0.227 | 4536 / 5536 / 4640 |
| Small dense | 2.887 | 0.716 | 0.337 | 14176 / 5368 / 4928 |
| Long repetitions | 6.586 | 1.392 | 0.187 | 4736 / 3192 / 2888 |

The near tie in the paired fixture is a timing observation. The classical method already aggregates equal monomials. For repeated factors powering can beat sequential transitions on the same input. For the small dense example, cyclic folding avoids an overcomplete polynomial representation and incurs less allocation. The timed methods check exact output agreement on every fixture. Deterministic independent replay is measured by the same cost model but is separate from the median totals.

| Separable Clifford+T circuit width | Exact state DP, ms | Factorized classical exact amplitude, ms |
| --- | ---: | ---: |
| 2 | 0.0415 | 0.0127 |
| 5 | 0.403 | 0.0142 |
| 8 | 3.789 | 0.0359 |

The factorized baseline uses the one-qubit path formula and cyclotomic binary powering. At width eight, traced peaks were 61376 and 840 bytes. This provides a matched classical negative control and no evidence of general quantum simulation improvement. [Benchmark source](../scripts/pga_018_benchmark.py)
