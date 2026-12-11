# Constrained coefficients and superposition

**[V] Weighted fiber bound.** Let $K$ be a discretely valued characteristic-zero field extending the $p$-adic valuation with $v(p)=1$. Let $A_e\ne0$ have nonnegative integer exponent entries, and let $c_e\ne0$ be the coefficients in a finite labelled exponent. For a specified constrained fiber define

$$
 C_{\mu,b}=\sum_{q\in F(A,M,\mu,b)}\prod_e c_e^{q_e}/q_e!,\qquad
 G(q)=\sum_e [-v(c_e)q_e+v_p(q_e!)].
$$

The empty sum has value zero and valuation $+\infty$. Otherwise

$$
 v(C_{\mu,b})\ \ge\ -\max_{q\in F(A,M,\mu,b)}G(q).
$$

Each summand has valuation exactly $-G(q)$. The valuation inequality for their finite sum proves the claim. If $v(c_e)\ge-(p-2)/(p-1)$ for every $e$, then the bound weakens to $v(C_{\mu,b})\ge-D_p(M,b)\ge-b^T\lambda$ for every feasible dual price. When all coefficients have the inherited valuation, the tight constrained budget uses $G=S$. Recover equality with that bound precisely when the leading residues of the minimizing terms sum to a nonzero residue, after scaling by a uniformizer power. Equal coefficient values or conservation of degree cannot certify this. Additional integral factors give a nonnegative term shift and formal multiplication introduces a further finite convolution. The same uniform term bound survives if the complement coefficients are integral and all relevant tooth configurations satisfy the resource bound.

Calling $C_{\mu,b}$ the coefficient of an ordinary exponential requires that the resource cut be automatic at $\mu$, or that omitted terms be included separately. A resource bookkeeping variable for each row makes this precise: use $\exp(\sum_e c_e z^{A_e}u^{M_e})$, then sum coefficients in the resource variables over multidegrees at most $b$. Full labels can be kept even when some pairs $(A_e,M_e)$ agree. Product convolves both degrees and resource usages.

**[V] Five distinct calculations.** Joint feasible counts can lower a worst-case **negative** arithmetic deduction. Carrying multiplicities can increase the arithmetic score. Several term decompositions can give the same exponent. Their leading residue sum can raise the valuation above the predicted minimum. Finally, intermediate compatibility in a composition can improve a lower bound even with a unique leading term. For finite profiles $L_j,R_j$ indexed by the same nonempty intermediate set,

$$
 \min_j L_j+\min_j R_j\le\min_j(L_j+R_j),
$$

with equality exactly when the two argmin sets intersect. A composite entry $\sum_j u_jv_j$ has valuation at least the latter when $v(u_j)\ge L_j$, $v(v_j)\ge R_j$. Cancellation may give a further increase. T1.18 uses this mechanism for minimum valuations of intermediate Weyl blocks and proves the optimal diagonal-gauge identity $\max_\gamma[\min(L-\gamma)+\min(R+\gamma)]=\min(L+R)$ for finite profiles, attained by $\gamma=L$. This bracket has no general determinant-spectrum consequence. See [archived T1.18](../archive/rh-collision/explorations/claude-t1-18-cross-layer.md).

**[H]** Explaining the actual minimum and cancellation for inherited multiple-label fibers and tracking arithmetic gains across the full RH composition remain future problems. P5 circuit factoring in [PGA-001](superposition.md) retains exact operations. Using a resource bound does not establish a computing speedup.
