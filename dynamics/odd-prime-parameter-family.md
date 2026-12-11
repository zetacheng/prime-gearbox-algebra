# All-level ternary parameter theorem

**[V] Domain.** Take $p=3$, three places and cyclic permutation $P$, all positive odd levels, all Frobenius powers, unit coordinate scale, and common $v(a)=-1/2$. Use $\mu_t=4k\mathbf 1,\ k=3^t-1,\ t\ge0$. This is the exact uniform exponential factor on the given cycle. Application to an actual theta coefficient also needs the chart and remainder conditions in [transfer](../explorations/pga-004-theta-transfer.md).

**Regrouping recheck.** Marking original base counts separately, the contribution at $q$ has one factor $f_{N_e}\binom{N_e}{q_e}$ per level, with $f_n=[Y^n]\exp(a\sum_{j\ge0}Y^{3^j})$. Each univariate partition with $D=\sum_j(3^j-1)n_j>0$ differs from the base valuation by at least $D$, from Legendre and the digit-sum inequality, because $v(a)=-1/2$. After multiplying by the ordinary multinomial the same relative gap holds. In particular the correction starts at valuation at least 2, and the grouped score is $\sum w_3(q)$ exactly. This reasoning retains mixed powers. It also gives a coefficientwise bound in the common-unit parameter, since each relative summand carries a single power of that parameter.

**All-level price and complement.** Write $A_e=3^eI+P^e$, $x=3^e$, $K_e=(x+1)/4$, and $A_1^{-1}=(9I-3P+P^2)/28$. The total degree equation prices each occurrence of level $e\ge3$ at throughput loss $K_e-1$, so $B=\sum_{e\ge3}(K_e-1)\sum_i q_{e,i}$ and the total count is $3k-B$. Each $K_e-1$ is a multiple of six, is six at level 3 and is at least 60 subsequently. The price is the uniform degree weight $1/4$ and is exact before the digit correction.

Write $A_1^{-1}A_e=A I-NP+C P^2$. Its coefficients $28(A,N,C)$ for $e\bmod3=0,1,2$ are respectively

$$
 (9(x+1),3(x+1),x+1),\quad
 (9x+1,3x-9,x-3),\quad
 (9x-3,3x-1,x+9).
$$

All are nonnegative and satisfy $A\ge 3N,\ 3C\ge N,\ C\le A\le3(K_e-1)/2$ for $e\ge3$. They are integers by the odd geometric factorization of $A_e$ through $A_1$. Sum the three unsigned contributions separately at each starting place, denoting those sums by $A_i,N_i,C_i$. The low count at place $i$ is $k-u_i$, with $u_i=A_i-N_{i-1}+C_{i-2}$. Two adjacent negative deficits $u_{i+1},u_{i+2}<0$ would give $N_i>A_{i+1}\ge3N_{i+1}>3C_i\ge N_i$. Hence at least two of the three deficits are nonnegative. Each nonnegative deficit is at most $3B/2$ and at most $k$. For those two places the $t$-digit complement gives $s_3(k-u_i)=2t-s_3(u_i)$. This is the uniform estimate that goes beyond the finite 35-triple certificate.

Twice the score loss from $3k$ is $2B+\sum s_3(q_{e,i})$. At $B=18$, a nonnegative deficit is at most 27 and has digit sum at most six, giving loss at least $4t+25$ using at least one high digit. For $B\ge24$, use $\ell=\ell_3(3B/2)$, the digit length. The lower bound is $4t+2B-4\ell$, at least $4t+32$. At $B=24$ the bound follows from $\ell=4$. As $B$ increases by six, the digit length increases by at most one. This excludes every positive odd level beyond 3 from the optimum and its runner-up whenever that comparison is used below.

**Small shells.** At $B=0$ the fixed configuration has loss $6t$. For $B=6$ the level-3 counts $(c,d,f)$ are rotations of $(1,0,0)$, and the low counts are

$$
 (k-9c+3f-d,\ k-9d+3c-f,\ k-9f+3d-c).
$$

The digit loss plus price is $4t+14$ for $t\ge3$. Indeed the two nonnegative deficits are 9 and 1 with digit sum one each, and the third low count is $3^t+2$ of digit sum three. At $B=12$, two level-3 letters can be at one start or at different starts, giving losses $4t+26$ and $4t+24$. The nonnegative reductions are 18 and 2 in the first case, with complemented digit sums subtracting four, and 10 and 6 in the other case, also subtracting four. The escaping counts are $3^t+5$ and $3^t+1$ respectively, and the two high letters add digit sum two. These shells are feasible for $t\ge3$. For $t=0,1$ no higher count fits. At $t=2$ each high place count is at most one, since its level-3 column is $28\mathbf e_i$; one or two high counts give an infeasible low vector, and $(1,1,1)$ gives low $(1,1,1)$ and loss 42. No level $e\ge5$ fits at these tiny targets.

| Parameter | Minimum loss | Optimizers | Next distinct loss |
| --- | --- | --- | --- |
| 0, 1 | $6t$ | one fixed | none |
| 2 | 12 | one fixed | 42 |
| 3–6 | $6t$ | one fixed | $4t+14$ |
| 7 | 42 | one fixed plus one free 3-orbit | 52 |
| $t\ge8$ | $4t+14$ | one free 3-orbit | $\min(6t,4t+24)$ |

**Exact valuation.** For $t\le7$ the actual valuation is the minimum $-3k+3t$. At $t=7$ the free orbit vanishes in the leading residue, leaving the fixed term. The smallest threshold for a unique free minimizing orbit is $t=8$. For all $t\ge9$ the next term gap is $\min(t-7,5)\ge2$, and the exactly equal minimizing triple proves

$$
 m_t=-3(3^t-1)+2t+7,\qquad v(C_t)=-3(3^t-1)+2t+8.
$$

This corrects the proposed slope in $t$; the two formulas coincide with the previously tested value at $t=9$. The smallest robust threshold for this exact depth-one law across the allowed coefficient units is $t=9$. At $t=8$ the score formula still holds, but the actual valuation depends on the coefficient unit. [Two finite-ring certificates and a Hensel lift](higher-cancellation-depth.md)
