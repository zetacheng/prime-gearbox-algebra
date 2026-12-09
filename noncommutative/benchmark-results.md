# Equivalent-query benchmarks

Median microseconds, with separate peak traced Python allocation. Raw times are environment-dependent. Each evaluation gets the same run-length encoding and returns the same four exact integer coordinates. The baseline uses binary powering per run and ordinary quaternion multiplication. The specialized method collects the signature and performs one final scalar evaluation. Run construction is recorded separately; both get the same prebuilt input.

| Run records / expanded length | Binary quaternion | Signature method | Largest coordinate |
| --- | ---: | ---: | ---: |
| 1 / 1 | 7.61 µs | 0.96 µs | 1 bit |
| 40 / 393 | 659.93 µs | 2.41 µs | 368 bits |
| 400 / 4,173 | 5,883.59 µs | 20.66 µs | 3,906 bits |
| 4,000 / 41,973 | 77,916.58 µs | 298.39 µs | 39,278 bits |

At 4,000 records the respective measured peak memory was 16,152 B and 22,068 B. Building the same runs took around 383 µs and 145,064 B. The specialized method does \(R\) record transitions and final exponentiations instead of a multiplication per run plus its binary power steps. This reuses classical monomial quaternion normalization, and offers no advantage over the same closed formula implemented natively.

The inverse query returns the exact number of positive words at a given length for one supplied output. At length 12 the count is 472; enumeration took 149 ms and the signed binomial 2.25 µs. At length zero enumeration beat the binomial setup (1.97 vs 2.47 µs). A supplied scalar power in a single run also favors the direct scalar baseline (0.16 vs 0.77 µs). The verification includes all 2,047 words through length ten and uses a balance cap two with modulus five, with four reachable final resource states at the last layer. [Executable and raw results](../scripts/pga_010_benchmark.py) · [Record](../explorations/pga-010-benchmark.txt)
