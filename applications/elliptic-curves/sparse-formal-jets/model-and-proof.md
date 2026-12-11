# Sparse formal jets from explicit endomorphism maps

## Inputs and scope

Let \(p\) be prime and odd. The implemented models are \(E:y^2=x^3-x\) for \(p\equiv3\bmod4\) and \(E:y^2=x^3+1\) for \(p>3,\ p\equiv2\bmod3\). These are the inert supersingular reductions used in PGA-012. The proofs about a supplied rational map work for any nonsingular short Weierstrass equation \(y^2=x^3+Ax+B\) over \(\mathbf F_p\), over a specified finite coefficient field. The implementation uses \(k=\mathbf F_{p^2}\) with the checked CM polynomial for the primitive root \(i\) or \(\zeta_3\), so field setup needs no root search. Primality is an input assumption. The input precision is an output count \(r\). The algorithm emits field elements in index order, with the indices understood as \(p^s\).

There are distinct input interfaces.

| Representation | Conversion and output costs |
| --- | --- |
| Explicit rational functions with a known endomorphism provenance | Read numerator and denominator coefficients. Normalize the parameter ratio at infinity. The arithmetic correctness of coefficient extraction does not require certification that a supplied map is an endomorphism. |
| Four integer coordinates in the generated order \(1,\alpha,\pi,\alpha\pi\) | Compute actual maps by the rational point group law and scalar double-and-add. Degree growth is charged. This path does not implement conversion of arbitrary maximal-order coordinates involving the denominators of PGA-012. |
| Compact supported circuits | Compose or add explicit generic point maps, or preserve external Frobenius powers as shifts without expansion. General succinct conversion depends on all intermediate degrees and may be exponential. |
| Unknown-map oracle | The algorithm does not acquire observations from this oracle. A way to evaluate an unknown map, point calibrations and inversion of an observed class are separate tasks. Supplied quaternion coordinates already give the corresponding class by local arithmetic. |

## Reduction to a univariate implicit equation

Write \(T=-x/y\), \(u=T^2\), \(z=1/x\), and \(P(z)=1+Az^2+Bz^3\). The curve equation gives \(u=z/P(z)\). Thus \(z=z(u)\) is the unique solution \(z=uP(z)\) with zero constant term. Its linear coefficient is one. The field involution of the curve corresponding to negation fixes \(x\) and changes the sign of \(y\). A nonzero endomorphism commutes with negation. Hence on the generic point it has the form
\[
(x,y)\longmapsto (f(x),y\,g(x)).
\]
Here \(f\in k(x)\) because it is fixed, and \(g\in k(x)\) because the quotient of the two anti-invariant functions is fixed. The zero map is treated directly. The local parameter of the image is \(T R(z)\), where \(R(z)=f(1/z)/((1/z)g(1/z))\). This ratio has no pole at zero. Indeed the morphism fixes \(O\), and its local parameter has order at least one, while a pole of order \(j>0\) in \(R\) would give order \(1-2j<0\). A rational ratio supplied directly may therefore be normalized to a denominator with nonzero constant term.

For the conversion implementation on two generic image points \((f_i,y g_i)\), put \(C=x^3+Ax+B\). The secant slope is \(y\ell\) for \(\ell=(g_2-g_1)/(f_2-f_1)\). The tangent uses \(\ell=(3 f_1^2+A)/(2C g_1)\). The new maps are \(C\ell^2-f_1-f_2\) and \(\ell(f_1-f_{\rm new})-g_1\). Opposite points sum to zero. The implemented CM and Frobenius maps in this representation are respectively \((-x,i)\) or \((\zeta_3 x,1)\), and \((x^p,C^{(p-1)/2})\). All computations use exact field operations and polynomial gcd reductions. The dense cross-check uses the independent Weierstrass formal addition from Phase I.

## Division-free residue reduction and shared sections

For every \(n\ge0\),
\[
[u^n]R(z(u))=[Z^n]H(Z)P(Z)^n,\qquad
H=R\,(P-ZP')/P.
\]
Apply formal residue substitution \(u=Z/P(Z)\) to \(R(z(u))\,du/u^{n+1}\). The identity uses no factor \(1/n\). Formal residue substitution in this proof is valid after reduction modulo \(p\). One can lift the finitely needed coefficients to a characteristic-zero integral ring localized at the unit constant denominators, apply the classical residue identity, and reduce the resulting integral finite coefficient expressions. This also covers \(n=0\) and characteristic-divisible \(n\).

Let \(m=(p-1)/2\) and \(n_s=(p^s-1)/2\). Then \(n_{s+1}=m+pn_s\). Define the \(k\)-linear operation
\[
\mathcal S_m \sum_j b_j Z^j=\sum_{j\ge0} b_{pj+m} Z^j.
\]
It commutes with multiplying by a dilated series in the sense that \(\mathcal S_m(A(Z)B(Z^p))=\mathcal S_m(A(Z))B(Z)\). Compare coefficients to prove this. Since \(P\) is over \(\mathbf F_p\), \(P^{n_{s+1}}=P^m P(Z^p)^{n_s}\). Iterating the same operation \(H\mapsto\mathcal S_m(HP^m)\) therefore gives the desired sequence by reading each successive constant coefficient, starting with \(H\). All queries share the same path.

For \(H_i=A_i/B_i\), put \(G_i=P^m B_i^{p-1}\). Because \(B_i(Z)^p=B_i^{(p)}(Z^p)\), where the superscript acts on coefficients, the exact update is
\[
A_{i+1}=\mathcal S_m(A_iG_i),\qquad B_{i+1}=B_i^{(p)}.
\]
The output is \(A_i(0)/B_i(0)\). Use \(D=\max(\deg A_0,\deg B_0+\deg P,1)\). If \(\deg A_i\le D\), then the new numerator degree is at most \(\lfloor(D+(p-1)\deg B_0+m(\deg P-1))/p\rfloor\le D\). This bounds all intermediate states. Over the implemented quadratic field there are at most two denominators, and no expansion through degree \(p^{r-1}\) is necessary. Over a field of degree \(f\) the denominator phases divide \(f\). Precompute only the phases used. The state set is finite, of size at most \(f\,|k|^{D+1}\), but the algorithm follows one trajectory and does not construct this state set.

## Frobenius and the intrinsic filtration

In the original chart the \(p\)-Frobenius endomorphism acts as \(T^p\). For \(\pi^L\circ a\circ\pi^R\) the support is dilated by \(p^{L+R}\). The output is zero for \(s<L+R\) and is the \(p^L\)-power of the original coefficient at \(s-L-R\) otherwise. This follows by monomial substitution and characteristic-p powering. In a supersingular endomorphism ring the intrinsic filtration is by inseparable order, with the first nonzero local term at \(p^k\) when the local radical depth is \(k\). This is the geometric input from Phase I and can also be seen by factoring the map through relative Frobenius until it is separable. In the fixed models over \(\mathbf F_p\) the successive twists are canonically the same model. Removing a factor can be inexpensive when it is supplied explicitly. Obtaining a rational representation of the remaining map is a separately charged cost.

Only the leading coefficient is additive for maps already in the same filtration layer. In particular if the orders of both parameters are at least \(p^s\), all terms of \(F(X,Y)-X-Y\) contribute above degree \(p^s\). Without that hypothesis raw coefficients do not add. On \(y^2=x^3-x\) at \(p=3\) the independent formal model and section calculation give \([T^9][2](T)=-1\), while \([T^9][1](T)=0\). This also follows from \([2]=[-1]+[3]\), \([3]=-\pi^2\), and \(F(X,Y)-X-Y\) being divisible by \(XY\). The comparison between already known maps and calibrated digits is a correctness control. It is not an oracle-acquisition or reconstruction speed claim.


## Adversarial leading cancellation

For every \(j\ge1\), the two genuine summands \([1]\) and \([p^j-1]\) have orders one and leading coefficients \(1,-1\), respectively. Their formal sum is \([p^j]\). In the two trace-zero models, \([p]=-\pi^2\), so the first surviving coefficient is exactly \((-1)^j\) at \(T^{p^{2j}}\). The competing summands have fixed leading data for all \(j\). No rule that retains only those data can determine the post-cancellation order. Alternatively \([1]+[-1]\) has the same leading data and is exactly zero. The regression checks the finite cancellation case \(j=1\) on both models by adding the actual generic point maps. The formula for arbitrary \(j\) uses the known relation before expansion, and does not give an algorithm for finding cancellation in arbitrary words.
