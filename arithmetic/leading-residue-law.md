# Leading residue law

**[K, V] Formula.** Let $c_i=\pi^{k_i}u_i$ and $p=\pi^{e_K}\eta$ with $u_i,\eta$ units. Write $V_i=v_p(q_i!)$. The rescaled unit of a configuration at its valuation $s(q)=-e_K G(q)$ reduces to

$$
 r(q)=\prod_i \bar u_i^{q_i}\bar\eta^{-V_i}
  (-1)^{V_i}\left(\prod_j d_{ij}!\right)^{-1}.
$$

This uses $q_i!=p^{V_i}U_p(q_i)$ exactly. If an exponent coefficient includes a multinomial $N!/\prod \beta_t!$, add $e_K(v_p(N!)-\sum v_p(\beta_t!))$ to the integral order and multiply its normalized unit from the same factorial formula. Equivalently first include that coefficient in $c_i$. Signs reduce in the residue field, even for ramified characteristic two. $\eta$ cannot generally be replaced by 1. In the Eisenstein model $\pi^{e_K}=-p$, it equals $-1$.

For $s=-e_KG^*$, reduce $\pi^{-s}C$ modulo $\pi$. Contributions of higher order vanish, and the reduction equals $R^*=\sum_{q\in Q^*}r(q)$. Thus $v_\pi(C)=s$ exactly when $R^*\ne0$. When $R^*=0$, $v_\pi(C)\ge s+1$, including infinity. This is the classical initial-form criterion. The useful structural step here is identifying $Q^*$ or simplifying its weighted residue sum.

**[V] Uniform specialization.** Below the P1 threshold use the grouped base fiber, as proved in [expansion](inherited-gearbox-expansion.md). Given $Q^*$, the complete individual base-$p$ digits, the common $\bar u$, and $\bar\eta$ determine the sum. The chart factor just multiplies it by $\bar\xi^{|\mu|}$. It can be represented as evaluation of a polynomial in $\bar u$, with exponents $\sum q_i$. At a tie total counts can differ, so factoring out a single unit power needs equal totals. Even when total counts and digit sums agree, the factorial units can differ. For $p=5$ the repeated-column fiber $q_1+q_2=4$ includes $(4,0)$ and $(3,1)$, whose factorial products reduce to 4 and 1. Both have digit sum 4 and no carry. Orbit size describes multiplicities but does not specify the factorial unit products for different orbits. Exact residues of a lift above the first layer require further digits and higher unit precision.
