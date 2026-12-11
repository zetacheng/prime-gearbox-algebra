# Joint resource saving

**[V] Equality and strictness.** Let $c$ be the vector of individual integer capacities. For a weakly increasing score, $S(q)\le S(c)$. Define $t_e=\min\{r\in[0,c_e]\cap\mathbb N:w(r)=w(c_e)\}$. The weak increase makes the equality set on this interval $[t_e,c_e]\cap\mathbb N$. Then

$$
 \Delta_p=S(c)-D_p\ge0,\qquad \Delta_p=0\iff Mt\le b .
$$

Indeed if the maximum equals $S(c)$, each nonnegative coordinate deficit in score vanishes, hence its optimizer dominates $t$. Downward closure gives feasibility of $t$. Conversely a feasible $t$ has the independent score. For $w_{p,\alpha}$ use $\alpha\ge0$; $\alpha>0$ gives $t=c$. At $\alpha=0$, $t_e=p\lfloor c_e/p\rfloor$, by the factorial step formula. In particular binary $t_e=c_e-(c_e\bmod2)$. The independent formula at $\alpha<0$ should maximize each coordinate separately, since $w(c_e)$ can fall below the value at zero.

The joint region is a proper subset of the integer independent box exactly if $Mc\not\le b$. Shared support is necessary for this and can coexist with feasible $c$, for example the rows $(1,0),(0,1),(1,1)$ with caps $1,1,2$. At a single shared resource of capacity one with two unit columns, $c=(1,1)$ is infeasible, and binary arithmetic saving is zero. Pairwise compatibility of individual maxima does not certify joint compatibility: three individually capped unit operations can have one shared capacity two.

**[V] Quantitative bounds.** Put $K=\sum_e c_e$, $\delta=K-J=\min_{q\in F_b}\sum_e(c_e-q_e)$, and $C=\max(\{1\}\cup\{c_e\})$. For $\alpha\ge0$, each lost unit at level $n$ costs between $\alpha$ and $\alpha+\lfloor\log_p C\rfloor$. Every feasible vector loses at least $\delta$ units, and a throughput optimizer loses exactly $\delta$. Consequently

$$
 \alpha\delta\le D_{\rm ind,p,\alpha}-D_{p,\alpha}\le
 (\alpha+\lfloor\log_p C\rfloor)\delta .
$$

A sharper binary lower bound is $\Delta_2\ge\min_{q\in F_b}\sum_e\max(0,t_e-q_e)/2$: the interval from $q_e+1$ to an even $t_e>q_e$ contains at least half as many even integers, each costing at least one. Also a positive $\Delta_2$ is at least one. Exact prime-digit correction is the minimum over $F_b$ of

$$
 \sum_e(c_e-q_e)+\frac{\sum_e s_p(q_e)-\sum_e s_p(c_e)}{p-1}.
$$

For a nonnegative row weight vector $\lambda$ put $H=\max_e(\lambda^TM)_e$. If $H>0$, every deficit vector $d=c-q$ satisfies $H\sum_e d_e\ge\lambda^TMd\ge\lambda^T(Mc-b)$. Taking the positive part and rounding up lower-bounds $\delta$. Using one row recovers the resource overload divided by its largest per-unit consumption. Extra overlap matters through the capacities and the whole incidence pattern, rather than the count of overlapping pairs.

**[V] Inherited comparison.** The regular RH collision case realizes the linear comparison between columnwise independent continuous capacities and the joint relaxation. Its additional low-column and marking terms are outside $\Delta_p$. Including them is essential for the inherited hybrid result. See [rotation and hybrid costs](../dynamics/rotation-resource-coupling.md).
