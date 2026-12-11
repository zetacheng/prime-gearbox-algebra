# Benchmark and reproducibility

The readouts are median elapsed milliseconds of three untraced CPython repetitions and a separate traced peak of Python allocations. The modulus, depth and output agree within each comparison. The supplied small prime and residue polynomial are shared. See the [exact machine-readable measurements](../../explorations/pga-014-benchmark.jsonl) and [benchmark script](../../scripts/pga_014_benchmark.py).

| Count case | Q states | Minimal conjugation states | Minimal left-π states | Explicit partition ms | Formula ms |
|---|---:|---:|---:|---:|---:|
| p=3, r=2 | 81 | 27 | 81 | 2.6061 | 0.0007 |
| p=3, r=3 | 729 | 27 | 81 | 26.2555 | 0.0006 |
| p=3, r=4 | 6,561 | 729 | 6,561 | 240.5216 | 0.0010 |
| p=5, r=3 | 15,625 | 125 | 625 | 595.3620 | 0.0010 |

These algorithms both return the two counts. The explicit algorithm also materializes a classification internally. For p=3,r=4 it traces about 2.1 MB, against 64 bytes traced while returning only the closed-form counts. The formulas are polynomial in the explicit coordinate bit budget and avoid state enumeration. A general optimized partition refinement that must read all explicit states still has that input cost. A classical direct calculation of the same affine kernels achieves the same conceptual speedup.

For 512-bit exponents at r=64, coordinate powering took 3.4636 ms and ambient dense matrix powering 16.6043 ms. Both use binary exponentiation. The central control is solved by scalar modular powering in 0.0641 ms versus 2.9607 ms for generic quaternion powering. These are constant-factor timings for the chosen implementations. The dense state-chain control for p=3,r=2 uses 6,561 cells per transfer even though the four-letter test starts with 16 raw combinations and reaches only 10 states. Its independently enumerated answer agrees exactly, and the construction overhead favors direct arithmetic in this small case. End-to-end general arithmetic reconstruction and quotient discovery have no measured speedup here.
