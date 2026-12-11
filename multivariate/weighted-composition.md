# Weighted composition and exact leading cancellation

Let \(R\) be a complete DVR with integral valuation \(v\), and let \(w\) be a strictly positive real weight vector. For integral formal series set \(v_w(f)=\min_\alpha(v(f_\alpha)+w\cdot\alpha)\) with infinity at zero. Each bounded weight range contains finitely many exponents. Let \(G_i\) be nonzero integral series with zero constant term. Put \(x_i=v_w(G_i)>0\). Then
\[
v_w(f(G))\ge v_x(f).
\]
The degree-\(v_x(f)\) component of the composed series in the weighted associated graded ring is \(\operatorname{in}_x(f)(\operatorname{in}_w(G_1),\ldots,\operatorname{in}_w(G_g))\). Equality holds exactly when this component is nonzero, for nonzero \(f\).

To prove this, work at weight at most \(v_x(f)\). Terms of greater outer weight cannot contribute. For a surviving term of minimum outer weight the product's component at that weight uses precisely the individual initial terms. This expansion is finite because all \(x_i\) and \(w_i\) are positive. Leading coefficients are taken in the valuation graded coefficient ring, so terms with different coefficient valuations are compared with their correct graded degree. If a component of \(G\) is zero, first specialize its outer variable to zero.

For \(p\) prime, \(f=X_1X_2-X_1^2\), \(G=(T_1,T_1+p^sT_2)\) and \(w=(1,1)\), the predicted minimum is 2 and the result is \(p^s T_1T_2\), of weight \(s+2\). Taking identical inner components gives exact zero. A nonzero substituted initial form certifies equality even with many ties. The test extends the one-direction calculation using the full graded substitution map.
