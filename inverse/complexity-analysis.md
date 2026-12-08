# Complexity and benchmark scope

**[V]** Write $D$ for the dimension after adding slack, $R$ for equality rows, $J$ for modular rows and $S=\prod_i(3+2\|b_i\|_1)\prod_jm_j$ for the carry and residue bound. Preprocessing computes $p^D$ digit shifts, using $O((R+J)Dp^D)$ elementary coefficient operations. At each layer the engine tries at most $Sp^D$ transitions. It stores two state maps and a shift table. Counts are bounded by $p^{LD}$, and witness coordinates by $p^L$; hence both have $O(LD\log p)$ aggregate bits per state for fixed $D$. With fixed matrices, radix and moduli the algorithm uses $O(L)$ bounded-state combinatorial steps, and at most $O(L^2)$ bit work for counts and witnesses by elementary fixed-radix arithmetic. Working memory includes $O(L)$ large integer bits for fixed parameters. If moduli or coefficients grow in binary encoding, the displayed state bound may be exponential in input bits, even at fixed dimension. When box upper bounds are binary-encoded, enumeration of all solutions can require exponential output.

**[K]** For an arbitrary variable matrix in fixed dimension, Lenstra's algorithm offers a stronger promise for linear integer feasibility than fixing every matrix entry. Barvinok's theorem similarly counts in bounded rational polytopes in fixed dimension. A compatible system of congruences gives an affine lattice coset and can be reduced with a lattice basis, retaining dimension if that reduction is used. Merely adding one auxiliary variable per congruence can instead grow the dimension. In variable dimension binary 0/1 box equality already includes subset sum, and its solution count is the subset-sum count. No polynomial-time guarantee follows from the automaton when these dimensions grow.

## Equivalent-output comparison

The input is three nonnegative coordinates summing to $N$, with $q_2\le\lfloor N/3\rfloor$ and $q_1\equiv2\bmod5$. Every method returns the same exact count and lexicographically least tuple. The optimized row scan substitutes $q_3=N-q_1-q_2$ and sums $\min(\lfloor N/3\rfloor,N-q_1)+1$ for successive $q_1$. The closed form splits this into a constant segment and an arithmetic progression. Measurements are seven-sample medians with cold transition tables, and separate peak Python allocation traces.

| $N$ | Carry DP | Row scan | Formula |
| ---: | ---: | ---: | ---: |
| 31 | 7.48 ms | 1.48 µs | 1.44 µs |
| 32,767 | 32.52 ms | 0.82 ms | 1.20 µs |
| 4,194,303 | 48.54 ms | 93.60 ms | 1.19 µs |
| $2^{80}-1$ | 195.46 ms | Omitted | 1.26 µs |

Peak reachable state count was 20 in these tests. At 4,194,303 the DP used 50,080 traced bytes versus 220 for the row scan. The scan depends on numeric capacity; the state method depends on its bit length in the fixed model. The specialized formula was faster on every tested target. No benchmark claims superiority over general optimized integer programming or Barvinok methods. [Exact input, outputs and measurements](../explorations/pga-007-benchmark-output.txt)
