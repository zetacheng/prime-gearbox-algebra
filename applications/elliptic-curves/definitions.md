# Elliptic and formal arithmetic

**[K]** For a smooth generalized Weierstrass model over $R$, complete at the identity. The parameter $T=-x/y$ and $w=-1/y$ satisfy $w=T^3+a_1Tw+a_2T^2w+a_3w^2+a_4Tw^2+a_6w^3$. The implicit equation uniquely solves for $w\in T^3R[[T]]$ by degree. Completion of the multiplication and inversion maps gives $\widehat E=\operatorname{Spf}R[[T]]$ and a commutative associative law $F(X,Y)=X+Y+O((X,Y)^2)$. Inversion is induced by $(x,y)\mapsto(x,-y-a_1x-a_3)$. The formal topology is the parameter-degree topology.

Let $\omega=(1+\sum_{i>0}c_iT^i)dT$ be the normalized invariant differential, obtained from $dx/(2y+a_1x+a_3)$. Over $R\otimes\mathbb Q$, define $L(T)=\sum_{n\ge1}c_{n-1}T^n/n$. Invariance in the second variable gives $\partial_Y L(F(X,Y))=L'(Y)$ and evaluation at $Y=0$ yields the logarithm identity. Its linear term gives a unique inverse $G$. Thus $F=G(L(X)+L(Y))$, $[n]=G(nL)$, and the inverse is $G(-L)$. Division by $n$ can leave the coefficient DVR.

**[K,V]** With $v(p)=1$, $L$ converges for $v(T)>0$ because $v(c_{n-1}/n)\ge-v_p(n)$. On $v(T)\ge s>1/(p-1)$ the nonlinear part is strictly contracting relative to the identity. The valuation of $(T^n-S^n)/(T-S)$ is at least $(n-1)s$, and $v_p(n)\le(n-1)/(p-1)$. Iteratively solve $T=Y-(L(T)-T)$ on that complete ball, which gives its analytic inverse and an isometry there. The larger disk may contain torsion, where the logarithm is not injective. Formal identities alone do not enlarge the analytic inverse domain.

[Classical reference and implementation scope](../../explorations/pga-006-literature-review.md)
