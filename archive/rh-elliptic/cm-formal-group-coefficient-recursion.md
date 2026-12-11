# Exact recursion in the pinned CM parameter

Use the [upstream pin](https://github.com/leanprover-community/riemann-hypothesis/tree/5b395ffb49b628e2f373f664a8160f4fbfb7e88c/src). In the inert branch \(p\ne2\), \(q=p^2\), \(m=q-1\), \(R=\mathcal O_{\mathbb C_p}\). In `Lib/CM/FormalGroup/FormalParameter.lean:104–131`, \(T\) is the \(1\bmod m\) Taylor projection of `C.translatedY`, a strict integral parameter in the ring \(R[[y]]\). The CM units supply the roots-of-unity projection; \(T\) is uniquely specified after the lattice, 2-torsion point, differential and embedding are fixed. The direction of the specified square root \(a_1\) does not affect the odd-degree projection at odd \(p\), since the \(x\) correction is even. Strict Teichmüller-equivariant coordinates other than the pinned \(T\) are possible.

`CMLattice.exists_rescale_piPrime_formalParam_eq` (185–215) gives \(T(pz)=g(T(z))\), with \(g(w)=pw+\sum_{i\ge1}b_i w^{n_i}\), \(n_i=1+im\), \(b_i\in R\), and \(b_1\in R^\times\). Uniqueness follows by formal composition with \(T^{-1}\) over \(\mathbb C_p\). The pin states the coefficient ring \(R\); DVR descent needs its own argument. `exists_scaled_formalParam` (225–270) and `New.exists_rescale_eq_smul_X_sub_X_pow` (the lemma in `IntegralParameter.lean:505–541`) give
\[
 \varpi^m=-p/b_1,\quad Y=T(\varpi z)/\varpi,\quad
 Y(pz)/p=Y-Y^q+\sum_{j\ge2}a_jY^{n_j},\qquad a_j=b_j(-1/b_1)^jp^{j-1}.
\]
Changing only the root multiplies \(\varpi\) by an \(m\)-th root of unity and leaves \(Y\) unchanged.

Put \(X=z^m\), \(Y=zV(X)\), \(V=1+\sum_{i\ge1}y_iX^i\), \(u_i=p^{im}\), and define
\[
 C_i=[X^{i-1}]V^q,\quad A_i=\sum_{2\le j\le i}a_j[X^{i-j}]V^{n_j}.
\]
For every \(i\ge1\), \((1-u_i)y_i=C_i-A_i\) and \((1-u_i)e_i=u_i C_i-A_i\), equivalently \(e_i=u_i y_i-A_i=y_i-C_i\). Every right-hand side uses strictly earlier \(y\)'s. The denominator is a unit; this provides a sparse exact algorithm.

## First five symbolic expressions

For \(D_n=\binom n2,\ K_n=\binom n3,\ L_n=\binom n4\), define the following straight-line rational expressions. Set \(r_i=(C_i-A_i)/(1-u_i)\) in order, so the displayed \(r_i\) are abbreviations for rational functions of \(p,a_2,\ldots,a_i\).

| \(i\) | \(C_i\) | \(A_i\) |
| --- | --- | --- |
| 1 | \(1\) | \(0\) |
| 2 | \(q r_1\) | \(a_2\) |
| 3 | \(q r_2+D_qr_1^2\) | \(a_3+a_2n_2r_1\) |
| 4 | \(q r_3+2D_qr_1r_2+K_qr_1^3\) | \(a_4+a_3n_3r_1+a_2(n_2r_2+D_{n_2}r_1^2)\) |
| 5 | \(q r_4+D_q(2r_1r_3+r_2^2)+3K_qr_1^2r_2+L_qr_1^4\) | \(a_5+a_4n_4r_1+a_3(n_3r_2+D_{n_3}r_1^2)+a_2(n_2r_3+2D_{n_2}r_1r_2+K_{n_2}r_1^3)\) |

The five expressions are respectively \(u_1/(1-u_1)\), \((u_2q/(1-u_1)-a_2)/(1-u_2)\) and \((u_i C_i-A_i)/(1-u_i)\) with the explicitly tabulated rows for \(i=3,4,5\). They follow by binomial expansion in \(X\). In degree \(q\), the normalized \(Y^q\) has coefficient one and the higher monomials cannot occur, giving \(e_1=u_1/(1-u_1)\) and valuation \(q-1\). This is a normalization consequence on the class of charts with the stated support and a unit degree-\(q\) coefficient. Height two without the support or normalization does not determine such a coefficient in an arbitrary coordinate.
