# Recovering a restricted anisotropic growth model

Suppose that measured lengths are known to have the form
\[
F(x,k)=\sum_{S\subseteq[d]}(c_S+k d_S)\prod_{i\in S}x_i,\quad x_i=p^{n_i}.
\]
The coefficient vector is determined by any design with full column rank, and unrestricted rational coefficients cannot be distinguished on a rank-deficient design. Even integral coefficients have a nontrivial ambiguity there by clearing denominators. A grid of two distinct levels per axis and two precisions meets the lower bound \(2^{d+1}\) among scalar observations. Interpolate successively using \((bf(a)-af(b))/(b-a)\) and \((f(b)-f(a))/(b-a)\). Tensoring these two-point inversions yields the inverse grid matrix. If every observation has absolute error at most \(\epsilon\), the \(i\)th coefficient error is at most \(\epsilon\) times the absolute row sum of that matrix. Integral coefficients are certified by rounding if every such bound is strictly less than \(1/2\).

The two distinct elementary modules killed by \(T_1\) or by \(T_2\) have identical counts along every diagonal, even with variable \(k\). Their lengths differ on unequal levels. The coupled length \(k p^{\min(n_1,n_2)}\) cannot have the proposed separated form over all levels. For any fixed second level the function of \(x_1\) eventually becomes constant, forcing all \(x_1\)-terms of a proposed polynomial to vanish identically. It nevertheless changes with \(x_1\) when both levels range above zero. Saturating terms \(\min(k,a)\) require separately specified precision regimes.
