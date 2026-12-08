# Equivalent-output benchmarks

The benchmark uses five cold runs per row and separate peak Python allocation traces. It includes the preprocessing indicated in each method. Results are local measurements in milliseconds unless otherwise specified.

| Domain or core | First method | Second method | Outcome |
| --- | ---: | ---: | --- |
| Interval 1,000 | sum sieve 0.58 | SPF 0.60 | same four cycles |
| Interval 20,000 | sum sieve 19.99 | SPF 17.32 | same 13 cycles |
| Interval 100,000 | sum sieve 137.30 | SPF 97.96 | same 18 cycles |
| Core \(4\) | shifted 0.010 | scan 0.012 | 2 versus 3 choices |
| Core \(256\) | shifted 0.136 | scan 0.348 | 8 versus 255 choices |
| Core \(16,384\) | shifted 0.605 | scan 33.53 | 14 versus 16,383 choices; same empty output |

Peak traced memory for both interval methods at 100,000 was about 25.2 MB, dominated by complete labels. The core at 16,384 used 4,016 bytes shifted versus 1,488 scanning. The shifted search includes scanning divisors of \(B^2\), and choice counts measure subsequent divisor-pair or full-interval candidates, not all operations. Core construction tests also compare both exact outputs at every core from 1 through 100. At the representative 9,363,584 step, input factorization took about 5.4 µs, product evaluation 0.7 µs, five coupling queries 6.5 µs, local certificates with the coupling 19.3 µs and output factorization 7.4 µs. Coupling is included in the certificate stage and should not be added to it twice. The locally selected residues and full factor output are different query requirements. [Raw environment and measurements](../../explorations/pga-008-benchmark-output.txt)
