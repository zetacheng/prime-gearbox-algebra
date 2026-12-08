# Equivalent-output exact benchmarks

The [executable benchmark](../../scripts/pga_006_benchmark.py) measures median of eleven calls in microseconds and separately traces peak Python allocation. The included raw run preserves parameters, exact values, point-operation counts, and allocation bytes. Timing excludes first point selection; precomputed NAF tables are charged on every call. Signed and binary evaluation return the same affine point in the same field. The controls deliberately include small cases and costly high-precision table setup.

| Log query $(p,h,j)$ | Full-binomial baseline | Digit unit method |
| --- | ---: | ---: |
| $(3,1,31)$ | 0.9 µs | 2.3 µs |
| $(3,3,1023)$ | 110.8 µs | 4.9 µs |
| $(3,3,32767)$ | 66,165.8 µs | 7.4 µs |
| $(11,4,31)$ | 1.3 µs | 1,235.6 µs |

At the largest degree in this table the baseline used 153,612 traced bytes and the digit method 448. At $p=11,h=4$, the cold digit table used about 540 kB. Existing modular factorial algorithms use the same ideas, so the improvement is over materializing the full binomial, with no demonstrated advantage over a comparable optimized modular implementation. Point schedules trade additions, doublings, and storage; the small scalar on the $j=1728$ curve gives 8, 6, and 10 affine inversions for binary, NAF and width-4 NAF, respectively. All timings are environment-dependent. [Raw measurements](../../explorations/pga-006-benchmark-environment.txt)

The coefficient regressions independently compare 1,302 normalized digit jets against exact central binomials. The elliptic oracle uses seven models, the primes 2, 3, 5, 7, 11, 13, 17, 19, 23, 31, and skips bad models by discriminant. It checks bivariate total degree 9, univariate degree 49, iterates 1 through 3 modulo $p^4$, all rational points over the selected prime fields and extension points at $p=3,7,11$. It also verifies the torsion Hensel lift modulo $\alpha^{15}$ and CM endomorphism identities on finite point sets. Heights whose first nonzero term exceeds degree 49 are obtained from trace, without a fabricated leading coefficient test. [Exact log](../../explorations/pga-006-exact-output.txt)
