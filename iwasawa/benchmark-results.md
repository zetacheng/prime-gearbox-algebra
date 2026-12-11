# Exact benchmark comparisons

[Measurements](../explorations/pga-016-benchmark.jsonl) and [script](../scripts/pga_016_benchmark.py) record matched outputs, median CPython milliseconds over three untraced runs and separately traced allocation peaks.

| Task | Scope | Direct ms | Certificate or formula ms |
|---|---|---:|---:|
| All binomial valuations | p=2, n=10, 1,024 outputs | 18.2560 | 0.1206 |
| Distinguished quotient length | p=3, n=8, k=4, degree 15 | 0.8293 | 0.0017 |
| Distinguished quotient length | p=2, n=24, k=14, degree 28 | 3.3053 | 0.0024 |

The direct length path includes modular polynomial operations and matrix construction. The certificate path checks the elementary hypotheses and the cone condition, then returns the known log-size. A scalar negative control gives the same rank-one residue via built-in integer modular power in 0.0015 ms, versus 0.0098 ms for dense polynomial construction and reduction. These are classical formulas and certified shortcuts relative to the stated baselines, not general p-adic library performance claims. The finite regression does not rely on timing stability. Factorization, identifying global arithmetic modules, and arbitrary module pseudo-isomorphisms are outside these timings.
