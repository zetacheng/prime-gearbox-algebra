# Asymptotic prime resource law

**Lean coverage L2.** The finite rounding and score estimates have supporting lemmas. The real-polytope and floor interface, LP duality and the asymptotic law are supplied by the written proof.


**[V] Theorem.** For fixed $p,M,b$ as in the [bounded model](definitions.md), let $x^*$ attain $L=L(M,b)$. Let $J^*=\{e:x_e^*>0\}$, $r=|J^*|$, and $C_0=2r+\sum_{e\in J^*}\log_p\max(1,x_e^*)$. For every integer $n\ge1$,

$$
 0\le nL-D_p(M,nb)\le C_0+r\log_p n .
$$

If $L=0$, $r=0$ and the equality is exact. Any zero-capacity row merely forces its consuming coordinates to zero.

**Proof.** Homogeneous scaling gives $L(M,nb)=nL$. For $q_e=\lfloor nx_e^*\rfloor$, nonnegativity gives $Mq\le nMx^*\le nb$. Rounding loses less than one count per positive coordinate. Since $D_p\ge S(q)$,

$$
 nL-D_p(M,nb)\le \sum_e(nx_e^*-q_e)+\sum_e s_p(q_e)/(p-1).
$$

The digit correction is zero for $q_e=0$ and otherwise bounded by $1+\log_p q_e\le1+\log_p n+\log_p\max(1,x_e^*)$. Add the rounding and digit bounds. The lower bound is the linear relaxation. For exact checks one can use the sharper directly computed right side above or a pure-integer bound $\sum_{e\in J^*}[1+\ell_p(n)+\ell_p(\max(1,\lceil x_e^*\rceil))]$, where $\ell_p$ is the digit length. The latter follows by multiplying strict power-of-$p$ upper bounds for the two factors. ∎

For any arithmetic optimizer $q$, $nL-\sum q_e\le nL-D_p$. Thus its lost throughput is at most logarithmic even when the chosen vector differs from any linear optimizer.

**[V] Sharpness and fluctuations.** With a single unit operation, $D_p=w_p(n)$, so the gap is $s_p(n)/(p-1)$. At $p^k$ it is $1/(p-1)$, and at $p^k-1$ it is $k$. Multiple competing identical unit operations give the same gap by concentration. Even when the LP is integral the uniform logarithmic order can be sharp. In the other direction, choose a rational LP optimizer $x^*$ and a fixed positive denominator $d$ with $dx^*$ integral. Along $n=dp^k$, rounding loss vanishes and the digit correction is bounded by the fixed sum $\sum_e s_p(dx_e^*)/(p-1)$. This includes rational noninteger vertices, e.g. three pair constraints of unit capacity and $x^*=(1/2,1/2,1/2)$. A bound on digit correction for some throughput-near feasible vector at each scale is sufficient for uniform $O(1)$. No general such mechanism follows from these examples.

In the single-operation case, the unbounded, logarithmic digit sequence cannot be eventually periodic. An eventual quasi-polynomial of logarithmic growth would have degree zero on every residue class and would be bounded, so no eventual quasi-polynomial correction holds generally. The recurrence $s_p(pn+r)=s_p(n)+r$ for $0\le r<p$ gives the classical $p$-regular behavior for this particular sequence. **[H]** The exact optimal correction for general $M,b$, where several competing optima may exchange roles with $n$, needs additional analysis.

**[V] Asymptotic saving and dichotomy.** The proper continuous independent sum is $L_{\rm ind}=\sum_e a_e$, with scale-$n$ integer capacities $c_e(nb)=\lfloor na_e\rfloor$. The same digit and rounding estimate, applied directly to these coordinates, gives $D_{\rm ind,p}(M,nb)=nL_{\rm ind}-O(\log n)$. Consequently

$$
 \Delta_p(M,nb)=n(L_{\rm ind}-L)+O(\log n).
$$

The leading coefficient vanishes exactly if $a\in P_b$: each feasible coordinate is bounded by $a_e$, and attaining their summed upper bound requires equality in every coordinate. If $a\in P_b$, then $M\lfloor na\rfloor\le nb$ for every $n$, and $\Delta_p=0$ at every scale. If $a\notin P_b$, the coefficient is strictly positive and the arithmetic saving is eventually linear, also for $p=2$. For this fixed pure resource model, nonzero sublinear saving and strict finite-scale saving with zero linear coefficient are impossible. Added exponent constraints or hybrid objectives require separate arguments.

**[V] Weighted variant.** For common $\alpha$, set $h=\alpha+1/(p-1)$. If $h>0$, the same argument gives $D_{p,\alpha}(M,nb)=h\,nL-O(\log n)$ with $C_0$ replaced by $(h+1)r+\sum_{e\in J^*}\log_p\max(1,x_e^*)$. If $h\le0$, the maximum is zero at every scale since each score is at most zero and zero is feasible. The independent-budget equality and saving laws in the other notes assume $\alpha\ge0$ when the independent budget is defined by evaluating at the full coordinate capacities.

Lean checks the scaled digit identity, upper price bound and the arithmetic bound given rounding and digit errors. The compactness, real flooring, logarithmic bound and asymptotic dichotomy are written proofs.
