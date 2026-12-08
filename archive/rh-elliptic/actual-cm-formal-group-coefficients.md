# Exact coefficients for a genuine pinned-type CM curve

The previously audited CM-\(-7\) elliptic curve \(y^2=x^3-35x/16-49/32\) scales by \(x\mapsto4x,\ y\mapsto8y\) to \(y^2=x^3-35x-98\), of \(j=-3375\). The explicit degree-two endomorphism and its differential from the earlier audit generate \(\mathcal O_{\mathbb Q(\sqrt{-7})}\), already maximal, so the complex endomorphism ring is exactly that order. The discriminant has prime support \(2,7\) and the point \((7,0)\) is nonzero 2-torsion. Euler's criterion selects \(3,5,13,17,19\) as inert among the sampled primes. These are good supersingular primes by CM reduction. The example uses \(d=7\), including its \(p=13\) row. The separate \(d=230999,p=13\) datum from Round 124 was not evaluated; its higher coefficients are unknown here. [Earlier explicit CM endomorphism](cm-tame-twist-selector-models.md)

Choose \(c^4=112=3\cdot7^2-35\), a unit fourth root at these odd primes, and normalize the differential by \(c\). Set \(r=x_{\rm norm}-7/c^2\), \(v=y_{\rm norm}\), \(a=21/c^2\). Then \(v^2=r+ar^2+r^3\), \(dr/dz=2v\), and \(a^2=63/16\). This gives \(\wp''(t)=2\), \(a_1^2=4a\) as in the pinned `CMLattice`. The pinned \(y=v-(a_1/2)r\) has the same \(1\bmod(q-1)\) projection as \(v\) since \(r\) is even. Thus the coefficients computed below use the projected *pinned* parameter following this choice of point and differential. Ordinary Weierstrass multiplication coefficients would not suffice.

Write \(r(z)=\sum_{k\ge1}a^{k-1}c_k z^{2k}\). From \(r''=2+4ar+6r^2\),
\[
 c_1=1,\qquad
 (2k)(2k-1)c_k=4c_{k-1}+\frac6{a^2}\sum_{i+j=k-1}c_i c_j\quad(k\ge2).
\]
Thus \([z^{2k-1}]v=k a^{k-1}c_k\). At supported degrees \(k-1\) is even, so the \(T\)-coefficients and the \(b_i\) are rational. Use \(T(pz)=g(T(z))\) recursively and check \(y_i=[z^{n_i}]T\,(-p/b_1)^i\) against the scaled recursion. Independently at \(p=3\) set \(r=u^2\), integrate \(dz/du=(1+au^2+u^4)^{-1/2}\) and apply Lagrange inversion to \(v=u(1+au^2+u^4)^{1/2}\). A second Lagrange calculation from \([w^n]T(pT^{-1}(w))=[z^{n-1}]pT'(pz)(z/T(z))^n/n\) checks all five multiplication coefficients at \(p=3\). Computations are rational exact, with no finite \(p\)-adic rounding.

| \(p\) | \(v_p(b_1,\ldots,b_5)\) | \(v_p(y_1,\ldots,y_5)\) | \(v_p(e_1,\ldots,e_5)\) |
| --- | --- | --- | --- |
| 3 | 0, 3, 2, 2, 2 | 0, 2, 2, 1, 2 | 8, 4, 4, 5, 4 |
| 5 | 0, 3, 2, 1, 2 | 0, 2, 2, 2, 2 | 24, 4, 4, 4, 4 |
| 13 | 0, 3, 2, 1, 2 | 0, 2, 2, 2, 2 | 168, 4, 4, 4, 4 |
| 17 | 0, 4, 3, 1, 1 | 0, 2, 2, 2, 2 | 288, 5, 5, 4, 4 |
| 19 | 0, 3, 2, 1, 1 | 0, 2, 2, 2, 2 | 360, 4, 4, 4, 4 |

For this chart one can strengthen the reduction to a monomial in *all* degrees. Undo the output scaling by using \(T_0=c^3T\) with additive input \(z=c z_{\rm old}\). As a function of the old translated local uniformizer, it is the projected odd \(y_{\rm old}\) composed with its inverse additive chart. It has rational coefficients by the untranslated ODE \(r_{\rm old}''=224+84r_{\rm old}+6r_{\rm old}^2\); the strict unit coordinate comparison above and the pinned integrality show these coefficients are in \(\mathbb Z_p\). Its linear coefficient relative to \(y_{\rm old}\) is one. The curve and \((7,0)\) descend to \(\mathbb F_p\), and \(T_0\) is odd for negation on the translated completion. At good inert \(p\) its Frobenius has trace zero by the CM reduction theorem (or the supersingular trace criterion for \(p\ge5\) and a direct point count at \(p=3\)). Hence \(\mathrm{Frob}_p^2=[-p]\). On a coordinate defined over \(\mathbb F_p\) it is the \(q\)-th power map, so \([p]_{T_0}\equiv -w^q\bmod p\). Transporting across the unit scalar gives \(g_T\equiv-c^{3(q-1)}w^q\bmod p\) over the unramified extension. This supplies the monomial property for this example; general height two gives only the relative factorization without this descent and symmetry. None of the finite valuations is asserted as an infinite pattern.
