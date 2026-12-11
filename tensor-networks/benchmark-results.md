# Exact benchmark results

[Recorded JSONL](../explorations/pga-019-benchmark.jsonl) · [Benchmark script](../scripts/pga_019_benchmark.py) · [Deterministic correctness certificates](../explorations/pga-019-certificates.jsonl)

All timed paths compute the same complete scalar modulo the same modulus from the same fence tables and 2×2 matrix. Measurements are local CPython 3.12, median of three elapsed-time runs, with a separate traced Python allocation peak. Total timings include kernel setup, contraction and scalar extraction. The script separately reports exact setup-term counts and update-term counts, and does not measure machine RSS or compiler-independent operation costs.

| Strands | Precision bits | Full states | Quotient states | Bitwise ms | Quotient ms |
|---:|---:|---:|---:|---:|---:|
| 3 | 13 | 8 | 4 | 0.016 | 0.039 |
| 8 | 13 | 256 | 9 | 0.787 | 0.098 |
| 12 | 13 | 4096 | 13 | 20.928 | 0.225 |
| 16 | 13 | 65536 | 17 | 464.336 | 0.406 |
| 12 | 4096 | 4096 | 13 | 107.028 | 1.728 |

There are five state layers. In the factorized layer description there are 4n binary transition factors and five population-weight factors of arity n. The original factor model has 13n variable incidences, as each of the 4n transition factors has two ports and each of the five fences sees n variables. Equality-copy conversion keeps linear edge count and maximum degree at most max(n,3), but explicit dense fence tables each have 2^n entries versus n+1 supplied values. The time and memory comparison uses the succinct fence representation on both sides. The bitwise model has a full-width n-bit frontier while the quotient uses one frontier index of size n+1. Four applications of the same matrix use 4n2^(n−1) butterflies and 4(n+1)² quotient transfer products respectively. Preprocessing for the quotient uses binom(n+3,3) main terms, plus exact binomial and modular power arithmetic.

In the identity-fence control at 14 strands, independent one-strand evaluation plus modular powering took 0.002 ms versus 0.291 ms for the quotient and 94.884 ms for bitwise transfer. Similarly at three strands the quotient is slower even with nontrivial fences. Explicit bitwise full-state transfer is the uncompressed control. Symmetric powers and weighted lumping give the same occupancy recurrence, and modular powering is stronger on the separable control. The external contractor was not run. The [scope audit](external-complexity-review.md) records published proof-bound and direct-fallback comparisons for a particular #CNF encoding.

The script asserts equality of the outputs. Verifying the deterministic certificates repeats the listed compact cases. Separate timing of coefficient access, RH box decomposition, lattice reconstruction and general graph-width heuristics was outside the tested benchmark domains.
