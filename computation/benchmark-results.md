# Comparable benchmark

**[V] Delimited comparison.** Two full dyadic $a=1$ one-level layers, degree $3n$, return the same grouped least order, count and residue modulo $2^h$. The optional cap is on the first split count. The fused sparse single-coefficient reference does not construct the whole polynomial. The modular binomial reference uses the exact binomial recurrence with its powers of 2 separated. The older PGA-003 digit DP is compared only at $h=1$, where it has the same output requirement. The new quotient in this test swaps the two factor labels and their complete carry histories and group totals. A one-sided cap does not admit that swap.

| Target and precision | Modular binomial sweep | Higher digit automaton | Observed result |
| --- | ---: | ---: | --- |
| $n=31,h=1$, no cap | 47 µs | 167 µs | Modular baseline wins. The original DP took 79 µs. |
| $n=1023,h=1$, no cap | 1,745 µs | 133 µs | Both digit DPs have 40 transition attempts; the original is faster here. |
| $n=31,h=3$, cap 10 | 40 µs | 605 µs | Modular baseline wins at short length. |
| $n=1023,h=3$, cap 341 | 1,390 µs | 5,873 µs | State overhead still dominates. |
| $n=16383,h=3$, cap 5461 | 23,197 µs | 10,686 µs | Higher jet passes the enumerative baselines; 80 peak states. |
| $n=31,h=5$, no cap | 314 µs | 757 µs raw, 384 µs quotient | Quotient saves attempts, but fused sparse convolution at 246 µs wins. |

The recorded peak traced memory of the automaton for the large capped case was 54,816 bytes, versus 432 bytes for the low-memory modular sweep and 3,000,968 bytes for the memoized sparse reference. Timing includes Python setup and any uncached tables used by the call; the shared small factorial-prefix cache can be warm after earlier rows. Median timing and peak Python allocation were measured in separate runs, not as a machine-wide RSS measure. Integers use unbounded Python arithmetic. Target bit lengths, transition attempts, enumeration counts and peak layer sizes are recorded alongside the exact outputs. Precision yields depth only when the residue is nonzero. Failure occurs in deep cancellation even when CPU time is small; the full algorithm then needs more digits or a separate exact certificate. Large precision was not stress-benchmarked. [Raw benchmark](../explorations/pga-005-benchmark-environment.txt)

Run the benchmark with the repository's Python command. Exact agreement tests are deterministic and part of CI. Wall time is empirical. The proved asymptotic result compares to full split sweeps at fixed state dimensions and precision. It does not infer a general advantage over optimized classical convolution for other output requirements.

The separate PGA-004 two-level quotient regressions retain its 704 first-residue attempts at target $(21,21)$ and 1,008 at $(45,45)$. The higher-jet extension matches these at $h=1$. At $h=3$ it requires 2,976 and 11,328 attempts, versus direct enumeration of just 5 and 20 terms. It returns residues 1 and 4 at the minimum orders $-8$ and $-23$, respectively. This illustrates why automaton compression can be expensive on small sparse fibers even when it is bounded in the bit length.
