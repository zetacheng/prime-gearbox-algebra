# Forward maps and inverse fibers

| Domain | Output | Invertibility |
| --- | --- | --- |
| Finite radix-$p$ digit strings, least significant first | $W_p(d)=\sum_i d_i p^i\in\mathbb N$ | Bijective on canonical unpadded digits; raw digits collide by carries and zero padding. |
| Nonnegative labelled exponent counts | $Aq\in\mathbb Z^m$ | Integer kernel is the difference condition; restricting admissibility can remove all collisions on a fiber. |
| Exponential labels with bounded exponent degree | Exponent and resource fiber, or its summed scalar coefficient | A label can map to an exponent. The coefficient instead maps a whole contribution table to one sum. |
| Resource-labelled counts | $Mq$ or an optimized scalar score | Distinct counts can have the same profile; a minimum score need not encode a witness or its count. |
| Exact coefficients in a finite-precision domain | Residue modulo $\pi^h$ after the prescribed scale | The kernel is the indicated ideal; distinct exact depths can have zero residue. |
| Label sequences of composable operators | Their operator, or function on a reduced domain | Evaluating a pair $(Q,S)$ faithfully under PGA-005 assumptions does not recover a chosen factorization into pairs. |
| Integer scalars in characteristic-zero elliptic formal group | Formal endomorphism $[n]$ | Faithful, since the derivative at zero is $n$. |
| Integer scalars evaluated at a fixed torsion point $P$ | Point $[n]P$ | Equality is congruence modulo the order of $P$. |
| Finite prime-support exponent configurations | Positive integers | Bijective by the fundamental theorem of arithmetic. |

**[V]** For example, the least significant lists $(2,0)$ and $(0,1)$ agree at $p=2$. The constraints $q_1+q_2=4$ have five preimages in the box $[0,4]^2$, while the same row with right side zero has one. Both use the same integer kernel. A finite congruence can distinguish some of the five without distinguishing them all.
