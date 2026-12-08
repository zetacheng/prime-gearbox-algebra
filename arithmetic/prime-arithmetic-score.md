# Prime arithmetic score and carries

**[K, V] Legendre and Kummer.** Count the multiples of $p^j$ in $1,\dots,n$ for each $j\ge1$ to get $v_p(n!)=\sum_{j\ge1}\lfloor n/p^j\rfloor$. Writing $n=\sum_j d_jp^j$ and summing geometric series yields $n=s_p(n)+(p-1)v_p(n!)$. Hence

$$
 w_p(n)=n-\frac{s_p(n)}{p-1}=\frac{p-2}{p-1}n+v_p(n!),\qquad
 W_p(n)=(p-1)w_p(n)=(p-1)n-s_p(n).
$$

The positive factor $p-1$ preserves maximizing vectors and scales the optimal value. Lean proves the radix identity against the finite floor sum. The counting argument connecting the sum to factorial valuations is written here. See [Granville](https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/binomial.html).

For $\alpha\in\mathbb R$ (rational for exact numerical arithmetic), the step from $n-1$ to $n\ge1$ has size $\alpha+v_p(n)$. Thus global nonnegativity and weak monotonicity each hold exactly for $\alpha\ge0$. Strict monotonicity holds exactly for $\alpha>0$. At $p=2$, $w_2=v_2(n!)$. The only nontrivial plateaus are the pairs $2k,2k+1$. Standard $w_p(n)\le n$ follows from its digit expression. More generally that upper bound for every $n$ holds exactly when $\alpha\le(p-2)/(p-1)$, by evaluating at $n=p^k$ and letting $k$ grow. For any $\alpha$, $w_{p,\alpha}(n)\le(\alpha+1/(p-1))n$.

Adding $u,v$, the local carry equation is $d_i(u)+d_i(v)+\kappa_i=d_i(u+v)+p\kappa_{i+1}$ with zero initial and eventual carries. Sum in $i$ to get the digit difference divided by $p-1$ equal to $\sum_i\kappa_{i+1}=v_p\binom{u+v}u$. The linear terms cancel for any $\alpha$, so this is exactly the score gain under aggregation and proves superadditivity. For more than two inputs the same identity counts the carry magnitudes, including simultaneous carries, and gives a multinomial valuation. Also $w_p(p^j n)\ge w_p(n)$, since $s_p(p^j n)=s_p(n)$. The generalized score obeys $w_{p,\alpha}(p^j n)-w_{p,\alpha}(n)=(\alpha+1/(p-1))(p^j-1)n$.

**[V] Exact tooth convention.** Normalize $v(p)=1$, $v(c_\varpi)=-(p-2)/(p-1)$. An individual exponential factor with integral coefficient $\ell$, repeated $n$ times, contributes $(\ell c_\varpi)^n/n!$ of valuation $-w_p(n)+n\,v(\ell)$ for $\ell\ne0$. It equals $-w_p(n)$ when $\ell$ is a unit. In RH T1.14–T1.16 the aggregated edge count is $q_e=\sum_{j,x}p^j n_{e,j,x}$, with $p^e$ units at the source and one at the target per count. Superadditivity and dilation give $\sum_{j,x}w_p(n_{e,j,x})\le w_p(q_e)$. This may overestimate the true negative term valuation. The signed coefficient, integral factors, determinant and marking costs belong to the [full inherited interface](../dynamics/rotation-resource-coupling.md).

Aggregating labels is compatible with the inequality constraints if the columns of $M$ being identified agree. To preserve the exponent measurement too, require equality of their $A$ columns. Even then, merging labels changes the fibre data, and replacing summands by their aggregate coefficient can expose cancellation, e.g. $cz^a-cz^a=0$. The carry gain above is an identity on counts.
