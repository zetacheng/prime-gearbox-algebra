# Equal-output timing and observation costs

**[V]** Compact experiment: supplied scalar modular observations and the same definite degree cap, with verified unique outputs. All timings are median microseconds over cold calls within one process; traced Python allocation is separate. The baseline uses inverse-Gram boxes and an optimized integer quadratic expression, not rational evaluation per box point. The directly centered CRT result is independently checked for feasibility and separation in these special cases.

| \(D,m\) | Box points | Exact exhaustive | Affine + feasibility | Centered CRT |
| --- | ---: | ---: | ---: | ---: |
| 16, 9 | 3,969 | 1.42 ms | 1.13 ms | 20.69 µs |
| 64, 17 | 48,841 | 20.68 ms | 1.09 ms | 19.99 µs |
| 256, 33 | 765,625 | 352.63 ms | 1.07 ms | 20.82 µs |

The largest runs use roughly 4–11 kB traced per compact stage and the affine search visits five nodes in each case. The gains are arithmetic gains from restricting a coset before searching, while ordinary centered CRT is faster when applicable.

Geometry is separately measured. On \(j=1728,p=11,r=2,m=3\) the target's two requested coefficients are read from an actual test-oracle jet through degree 11. Formal setup took about 4.95 ms, known-representative digit lifting 1.33 ms, exact small-field torsion basis and point image acquisition 27.59 ms, and affine plus feasibility about 1.22 ms. On \(j=0,p=5,r=2,m=2\), the corresponding times were 0.60, 0.35, 1.70, and 1.22 ms. The separate raw record includes allocation, one \(p=3\) all-formal case and the test-oracle jet generation cost. These are simple geometry implementations, and no end-to-end comparison with an optimized endomorphism or isogeny algorithm follows. [Raw measurements](../explorations/pga-012-benchmark.txt)
