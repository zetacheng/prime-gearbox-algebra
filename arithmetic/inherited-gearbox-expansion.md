# Exact inherited gearbox expansion

**[V] Source.** Round 142's [higher-partner note](https://github.com/zetacheng/riemann-zeros-angles-radii/blob/a3d7585f4709352766a91fa9ae81a35b0ae30155/explorations/round142-higher-partner-structure.md) and the [corrected P1 archive](../archive/rh-pr64-reviewed/explorations/prime-gearbox-algebra-literature-map.md) give $F_f(\varpi z)=U_f(z)\exp(Q)$ in the pinned positive rank-one level-one chart for odd inert $p\nmid dq_1$. The full places are $(\mathbb Z/q_1)^\times$, $g$ is multiplication by $-p$ for $p\nmid q_1$, and $v(\varpi)=1/(p^2-1)$. Let $m_{e,t}=z_t^{p^e}z_{g^et}$ and $\Gamma_e=\sum_t m_{e,t}$. Levels $e$ are positive odd and $j\ge0$. Here $\lambda,\xi$ are the chosen chart units, $v(c)=-(p-2)/(p-1)$, and

$$
 Q=c\sum_{e,j}\xi^{(p^e+1)p^j}\lambda\,\Gamma_e^{p^j}
   =a\sum_{e,j}\Gamma_e(\xi z)^{p^j},\qquad a=c\lambda .
$$

Thus the homogeneous coefficient at $\mu$ picks up $\xi^{|\mu|}$. The independent permutation model below uses this exact exponential on the specified place set and rotation. Applications to a pinned chart additionally require its arithmetic data and integral remainder $U_f$. The remainder convolves with the exponent coefficients, and may change their leading term. RH degree restrictions may kill whole terms or restrict surviving places before extraction. In the independent model, degree $|\mu|$ truncates to $(p^e+1)p^j\le|\mu|$. If the permutation has disjoint cycles, the base columns preserve these supports. Mixed powers of $\Gamma_e$ may still combine contributions from different cycles.

For the fully expanded exponent, labels are $(e,j,\beta)$ with $\sum_t\beta_t=p^j$. Their exponent is $\sum_t\beta_t A_{e,t}$, for $A_{e,t}=p^e\mathbf e_t+\mathbf e_{g^et}$, and their coefficient is $a\xi^{(p^e+1)p^j}\binom{p^j}{\beta}$. Resources attached to base letter counts pull back as $\sum_t\beta_tM_{e,t}$. Independent cap conditions on the eliminated labels need a separate proof before regrouping. In characteristic $p$, absolute Frobenius sends coefficients to their own $p$th powers and acts additively. Here $\Gamma_e$ has coefficients one. Its Frobenius powers reduce to the sum of dilated monomials mod $p$. In characteristic zero the mixed terms have actual multinomial coefficients. For example $\Gamma_e^p$ contains $p\,m_{e,x}^{p-1}m_{e,y}$ for distinct base letters when the columns are independent.

**[V] Exact regrouping.** Define $f_n=[Y^n]\exp(a\sum_{j\ge0}Y^{p^j})$. For a vector $q=(q_{e,t})$ in the base fiber of the $A_{e,t}$, let $N_e=\sum_t q_{e,t}$. The contribution at this vector is exactly

$$
 \xi^{|\mu|}\prod_e f_{N_e}\binom{N_e}{(q_{e,t})_t}.
$$

This follows by substituting $\Gamma_e(\xi z)$ into each single-variable series and expanding ordinary powers. It is convenient to use independent formal marking variables for the base letters before the substitution. Any resource cut on their counts survives exactly. If $v(a)<1/(p-1)$, corrected P1 gives $f_N=(a^N/N!)(1+r_N)$ with $v(r_N)\ge\delta=1-(p-1)v(a)>0$. Consequently each grouped term has exactly the valuation and initial residue of $\xi^{|\mu|}a^{\sum_eN_e}/\prod_{e,t}q_{e,t}!$. This proves the **initial-residue reduction** of the full mixed-power model to its base fiber. The difference between the full coefficient and the base coefficient has valuation at least $-G^*+\delta$ for $\xi$ a unit. At the inherited scale, $\delta=p-1$. When the leading residues vanish, the reduction alone does not determine the full depth.

**[V] P1 regression.** At $p=3$, take $\varpi^8=-3$, $a=\varpi^4$, so $a^2=-3$ and $v(a)=1/2$. For $Y^9$ the five contributions, divided by $a^9/9!$, are $1,-168,3360,-2240,4480$. The least layer consists of the first, fourth and fifth, all reducing to 1 mod 3. Their sum together with the other layers is $5433=3\cdot1811$. Thus the base valuation $1/2$ increases to $3/2$, with no exact cancellation. This verifies the corrected P1 restriction to $v(a)<1/(p-1)$. The archived verifier is retained and rerun. A one-level two-place test independently checks $q=(p-1,1)$, whose exact coefficient is $a^p/(p-1)!+pa$ at $\xi=1$.
