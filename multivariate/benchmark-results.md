# Exact support enumeration benchmark

The classical comparator streams the enclosing rectangle and checks all joint charges. The budget generator streams only legal exponent tuples. Both include iterator setup and complete output traversal, returning the same count. Times are medians of five uninstrumented CPython 3.12.16 runs on x86-64. Peak memory is separately measured by tracemalloc, excluding interpreter state. No moment evaluations or downstream reconstruction operations enter this benchmark.

| Prime, levels, precision | Rectangle | Output | Filter, seconds | Budget, seconds | Traced peak bytes, filter / budget |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(2,(1,1),1\) | 4 | 4 | .0000050 | .0000031 | 1584 / 1760 |
| \(2,(1,1),2\) | 9 | 8 | .0000075 | .0000045 | 1584 / 1760 |
| \(2,(1)^8,4\) | 390625 | 10496 | .477 | .00956 | 1712 / 4128 |
| \(3,(1)^6,4\) | 531441 | 28377 | .535 | .01860 | 1680 / 3360 |
| \(2,(2,1,2,1,2,1),5\) | 373248 | 23776 | .389 | .01786 | 1680 / 3360 |

At \(k=1\) the optimized classical Cartesian iterator can skip filtering. It took .0000014 seconds with a traced peak of 800 bytes on the first input. The budget method uses more stack state in these tests. The [operation bound](complexity-analysis.md) explains fewer visited indices for high-dimensional sparse instances. An implementation with prior knowledge of the same sparse index support can use the same optimization.

Reproduce using `python3 scripts/pga_017_benchmark.py` and verify the exact examples with `python3 scripts/pga_017_exact.py`. The [committed certificates](../explorations/pga-017-certificates.jsonl) record exact results independent of timing. Certificate generation includes independent direct coset accumulation, cyclic differences and polynomial reduction. Timing of optimized \(p\)-adic transforms, geometric endomorphism evaluation, and measurement acquisition remains open.
