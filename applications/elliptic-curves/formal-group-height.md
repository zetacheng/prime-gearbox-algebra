# Height and the coefficients of iterated multiplication

**[K]** Over a perfect field of characteristic $p$, the first term of the $p$-series of an elliptic formal group is $\bar u T^d$, $d=p^h$, where $h=1$ for ordinary and $h=2$ for supersingular reduction. The degree of an isogeny on the completion is its inseparable degree. Factor $[p]$ through relative Frobenius and Verschiebung, using that $[p]$ has degree $p^2$ and Verschiebung is separable precisely in the ordinary case. Composition adds height and the leading coefficient of $[p^k]\bmod p$ is $\bar u^{1+d+\cdots+d^{k-1}}$. Height provides an initial exponent dilation. A permutation period is separate data.

## [V] Divisibility and all breakpoint residues

Let $R$ be a mixed-characteristic DVR or a $p$-torsion-free coefficient ring. Let $f(T)=pT+\cdots\in R[[T]]$, with coefficients below degree $d\ge2$ divisible by $p$, and coefficient $u$ at degree $d$ a unit modulo $p$. For $f_k=f^{\circ k}$, $f_0=T$, and $n\ge1$, put $b(n)=\lfloor\log_d n\rfloor$. Then

$$[T^n]f_k\in p^{\max(0,k-b(n))}R.$$

For $0\le i\le k$, the stronger exact congruence is

$$[T^{d^i}]f_k \equiv p^{k-i}u^{1+d+\cdots+d^{i-1}}\pmod {p^{k-i+1}R}.$$

At $i=0$ use an empty exponent and the exact derivative $p^k$. For an unramified DVR with good elliptic reduction use $f=[p]_E$ and $d=p^h$, in every strict integral parameter. The breakpoint valuation is exactly $k-i$ with $v(p)=1$. In a ramified DVR the proof also applies with the stated mod-$p$ hypothesis. Height modulo the maximal ideal alone supplies divisibility by its uniformizer.

**Proof.** Expand $f_{k+1}=f_k(f(T))$. A term with outer degree $j$ and $\ell$ of its $j$ degrees below $d$ has total degree $n\ge j$ and is divisible by $p^{\max(0,k-b(j))+\ell}$. For $\ell\ge1$, use $n\ge j$ to obtain at least $\max(0,k+1-b(n))$. For $\ell=0$, $n\ge dj$ gives the same bound. The identity series starts the induction.

For $n=d^i$, $1\le i\le k+1$, terms with $\ell\ge2$ contribute at least $p^{k+2-i}$. If $\ell=1$, reaching the lower exponent requires $b(j)\ge i$, so $j=n$ and every factor has degree one. This contradicts $\ell=1$ because $n\ge2$. If $\ell=0$, then $j\le d^{i-1}$, with stronger divisibility except at $j=d^{i-1}$. At that degree every factor has degree $d$, so the surviving contribution is $[T^{d^{i-1}}]f_k\,u^{d^{i-1}}$. This gives the residue by induction. Strict integral conjugacy preserves the derivative $p$ and the first reduced coefficient $\bar u$. In an unramified DVR the lower Newton polygon through degree $d^k$ has vertices $(d^i,k-i)$.

The proof uses degree and number of factors as joint resources. One outer degree and degree tuple survives at each breakpoint. This is an elementary coefficient refinement of formal-group Newton polygon methods. Novelty relative to that literature is unestablished. Lean verifies the finite degree and slot inequalities. The geometric identification and full coefficient result have written proofs. [Exact checks](../../explorations/pga-006-exact-output.txt)
