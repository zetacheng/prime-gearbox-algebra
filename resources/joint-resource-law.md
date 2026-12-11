# Joint resource functional

**[V] General laws.** Fix $M,p$ as in the [model](definitions.md). The joint maximum is nonnegative for every real $\alpha$ by the feasible zero vector. Capacity increases enlarge the feasible set. Adding resource rows or tightening existing rows shrinks it. These comparisons hold even for negative $\alpha$. Adding a redundant row, including a duplicated row at equal or greater capacity, leaves the functional unchanged. A duplicate row at smaller capacity enforces the smaller cap. Disjoint row and operation blocks give the product of feasible sets and the sum of their optima by separability.

Feasible vectors at $b,c$ add to a feasible vector at $b+c$. The score is superadditive at every $\alpha$, hence $D_{p,\alpha}(M,b+c)\ge D_{p,\alpha}(M,b)+D_{p,\alpha}(M,c)$. Subadditivity fails already for $M=(1),b=p-1,c=1$, since the carry into the $p$-slot makes the gain one. Thus integer scaling satisfies $D_{p,\alpha}(M,kb)\ge kD_{p,\alpha}(M,b)$. For the standard score and a vector maximizing at $b$, multiplying every count by $p^j$ yields the lower bound

$$
 D_p(M,p^jb)\ge p^j D_p(M,b)+\frac{p^j-1}{p-1}\sum_e s_p(q_e).
$$

It is strict against the scaled baseline for a nonzero optimizer and $j>0$. Dividing all entries of a row and its capacity by the same positive factor leaves its inequality unchanged. Scaling capacities alone need not give homogeneity.

**[V] Operation duplication.** Splitting one identical resource column into two labels does not change the maximum: merging counts into one original label preserves feasibility and weakly increases score by the carry law. An original optimum can be lifted by using only one copy. The independent budget generally changes. If there is a coupled exponent condition, this argument preserves it only when the two exponent columns are identical. A required distribution across distinct labels may invalidate the result. Two labels with different resource columns cannot in general be represented by a single count with a fixed consumption column.

**[V] Special structures.**

- Independent rows by operation give the full integer box, hence the independent budget exactly.
- With one shared row and positive consumptions, put $m_0=\min_e M_{1e}$. Superadditivity bounds the score by $w_p(\sum_e q_e)\le w_p(\lfloor b/m_0\rfloor)$. Concentrating all counts on a cheapest column attains that value.
- Row capacity one with $0/1$ incidence yields a set-packing feasible family. Pairwise rows $q_u+q_v\le1$, with individual caps, encode general graph independent sets. Arbitrary rows encode hypergraph conflicts. For odd $p$ the score on binary counts is the positive constant $w_p(1)$ per selected operation, so these cases include the classical NP-hard independent-set problem. At $p=2$ this binary model has identically zero score.
- Pure pairwise cycle constraints $q_i+q_{i+1}\le b_i$ with individual finite bounds admit exact dynamic programming. Fix the first count, sweep using the previous count as state and check the closing constraint. For $k\$ operations and count bound $U$ it uses at most $O(k(U+1)^3)$ transitions over all first values. More general multidimensional packing admits the usual dynamic program on remaining resource vectors, trying counts for one next operation. The state space is capacity-dependent, so these are pseudopolynomial bounds in the displayed parameters. Sparse incidence alone does not remove the graph obstruction.

The proof uses separability, Kummer and packing in a down-set. The general leading growth is in the [asymptotic law](asymptotic-resource-law.md).
