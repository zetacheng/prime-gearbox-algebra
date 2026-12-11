# Admissible coordinate changes and valuation dependence

Let \(H=w+\sum_{i\ge1}h_iw^{n_i}\in R[[w]]\) be strict integral with \(n_i=1+i(q-1)\). Its inverse is strict integral and commutes with the same scalar roots of unity, so does \(g_H=H g H^{-1}\). This admissibility preserves the Teichmüller scalar action; the rest of the CM action is conjugated through \(H\). It does not assert that \(H(T)\) remains the pin's specific projection of the chosen translated Weierstrass coordinate.

Write \(B_i=[w^{n_i}]g_H\). Comparing \(H(g)=g_H(H)\) gives
\[
\begin{aligned}
 B_1&=b_1+(p^q-p)h_1,\\
 B_2&=b_2+h_1q p^{q-1}b_1-B_1q h_1+(p^{n_2}-p)h_2,\\
 B_3&=b_3+h_1(qp^{q-1}b_2+\tbinom q2p^{q-2}b_1^2)
       +h_2n_2p^{n_2-1}b_1\\
 &\qquad -B_1(qh_2+\tbinom q2 h_1^2)-B_2 n_2h_1+(p^{n_3}-p)h_3.
\end{aligned}
\]
The general rule is triangular coefficient comparison. The degree-\(q\) coefficient stays a unit and the new normalized root uses \(\varpi_H^m=-p/B_1\). Then \(Y_H(z)=\varpi_H^{-1}H(T(\varpi_H z))\) and \(E_H=Y_H-Y_H^q-z\). The first residual coefficient and the floor \(p^2\) are invariant within these hypotheses. Individual higher valuations are not. Starting with the sparse chart and \(H=w+w^{n_2}\) gives \(B_1=b_1\) and \(B_2=p^{n_2}-p\) of valuation one, hence \(v_p(e_2)=2\). Conversely, in any chart with \(b_2\in pR\), take \(h_1=0,\ h_2=-b_2/(p^{n_2}-p)\) to set \(B_2=0\) and raise the second error to valuation \(2q\). This comparison is integral with the same normalized root. It gives sharpness of the uniform \(p^2\) **within the enlarged admissible coordinate class**, not sharpness for every pinned projection.

The formal logarithm in the new coordinate is \(\log_T\circ H^{-1}\). A fixed theta series written in the new coordinate is likewise composed by \(H^{-1}\), with the corresponding scaling if the root changes. Integral invertibility alone says nothing about preserving that theta normalization or the same test polynomial. The exact target change is addressed in [charged jet costs](charged-jet-coordinate-change-cost.md).
