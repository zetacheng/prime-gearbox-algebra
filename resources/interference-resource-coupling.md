# Interference and resource coupling

**[V] Decomposition.** With standard uniform PGA score and a nonempty exponent fiber, let $D$ be the unrestricted resource optimum, $J$ the integer throughput maximum, and $L$ the relaxation value. Then for a nonzero coefficient of the constrained exponential the valuation above $-L$ is

$$
 v(C)+L=(L-J)+(J-D)+(D-G^*)+\kappa(C).
$$

The terms are nonnegative. They record fractional throughput loss, arithmetic penalty after allowing reoptimization, exponent-fiber restriction, and cancellation. The grouped inherited family below P1 uses the same $G^*$, with $\xi$ unit. For a weighted score, a matching linear envelope and the corresponding benchmarks are needed. Saturation $G^*=D$ is equivalent to the exponent fiber meeting the set of unrestricted resource optimizers.

**[V] Certified pruning.** For a nonnegative feasible price $\lambda$ with $M^T\lambda\ge\mathbf 1$, the exact identity

$$
 S(q)=b^T\lambda-\lambda^T(b-Mq)
       -\sum_i((M^T\lambda)_i-1)q_i-\sum_i s_p(q_i)/(p-1)
$$

holds in the standard model. Bounds below on the three subtractions provide upper bounds on the score over any remaining set. If an upper bound is strictly below a known witness score, the whole set can be discarded. Equality cannot justify discarding tied candidates. The odd-prime certificate uses the same principle with total degree as a throughput price, followed by exact scoring of 35 candidates. A resource certificate alone may be weak or leave a tie; an exact search, the digit DP or a full optimizer certificate can recover all minimizing configurations.

For feasible $q,q+h$ with $Ah=0$,

$$
 G(q+h)-G(q)=\sum_i(1/(p-1)-v(c_i))h_i
   +\sum_i[s_p(q_i)-s_p(q_i+h_i)]/(p-1).
$$

Equivalently telescope signed increments of $v_p(n!)$ on each changed coordinate. Markov moves can connect an unrestricted fiber and still leave a resource cut upon traversal. A lattice basis need not be a Markov basis. Even with a Markov basis, local maxima may be strictly suboptimal. At $p=2$, $q_1+q_2=4$ has scores $3,1,2,1,3$ along its unit move. The center is a strict local maximum but not global.

**[V] Determinants.** For an actual finite matrix $B$, minimum permutation cost is the least sum of entry orders over nonzero permutation products. Entrywise lower bounds only give a lower bound on it. In the leading residue sum use $\operatorname{sgn}(\sigma)$ times the product of the rescaled entry units for each minimal permutation. The residue criterion and layer method then apply verbatim to that finite sum. For example $\left(\begin{smallmatrix}1&1\\1&1+p^h\end{smallmatrix}\right)$ has two permutation costs zero but determinant $p^h$. One determinant's valuation and row minima alone do not determine valuations of all minors or the elementary-divisor spectrum. The archived T1.18 lower bounds concern composite row minima. No transfer to pinned determinant spectra follows.
