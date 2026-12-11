# Strict coordinate changes and precision limits

## Chart substitution without constructing the inverse chart

Let \(b(T)=a(T)\in Tk[[T]]\) and \(W=\phi(T)=TU(T)\) with \(U(0)=1\). Put \(N=p^s\). Formal residue substitution gives
\[
[W^N]\phi(b(\phi^{-1}(W))) =
[T^N]\phi(b(T))U(T)^{-N}\left(1+\frac{TU'}{U}\right).
\]
The power \(U^{-N}\) is a series in \(T^N\) with constant one. The other factors have zero constant term in product. For this particular coefficient, only the constant of \(U^{-N}\) contributes. Thus **the chart correction needs no explicit inverse series**:
\[
[W^{p^s}]\phi(b(\phi^{-1}(W))) =
[T^{p^s}]\phi(b(T))\left(1+\frac{TU'}{U}\right).
\]
The formal identity holds in arbitrary strict charts in the stated characteristic. A sufficiently long finite lift proves the residue rule as in the original-chart proof. Evaluating the right-hand side for an arbitrary chart is a separate problem.

## Exact sparse reduction for explicit rational charts

For \(b(T)=T R(z)\), \(T^2=z/P(z)\), suppose \(U=F/G\) is a supplied rational function with \(F(0)=G(0)\ne0\). Evaluate \(\phi(T R(z))(1+T(F'/F-G'/G))\) in the two-coordinate representation \(k(z)[T]/(T^2-z/P(z))\). For \(a+bT\), conjugation changes \(T\) to \(-T\) and the product with its conjugate is \(a^2-b^2 z/P(z)\). Hence denominators can be handled by this norm. Every denominator evaluated from the chart has unit constant at \(z=0\). The constant and linear parts in this representation are rational in \(z\), regular at zero. The even part contributes no odd powers of the original \(T\), and the odd part has form \(T\widetilde R(z)\). Run the same section recurrence with \(\widetilde R\). This proves sufficiency of an explicit bounded-degree rational chart, even when it is not odd. The actual degrees of all intermediate rational polynomials in the conversion are charged.

## A sharp input-precision obstruction

Consider the CM automorphism \(b(T)=\eta T\), of order 4 or 3 respectively. The charts \(T\) and \(T+c T^N\) agree through degree \(N-1\), and the raw coefficient at \(W^N\) in the second chart is \(c(\eta^N-\eta)\), by formal conjugation or by the residue formula. For odd \(s\), \(N=p^s\) and an inert prime, \(\eta^N=\eta^p\ne\eta\). Varying \(c\) varies the raw output while every lower chart coefficient is fixed. Consequently a chart known only through a smaller prefix cannot determine the requested coefficient. If the chart is supplied densely that prefix already has exponential length in \(s\). This argument does not impose that cost on an oracle allowing random access, or on a sparse or other symbolic representation.

Under any strict chart the first nonzero coefficient and the order of a morphism remain unchanged. Later raw \(p\)-power coefficients need not. Under conjugation a Frobenius map keeps the monomial form if the chart coefficients are fixed by the relevant Frobenius power. The shift shortcut in the code is in the original \(T\)-chart and should not be used unchanged after an arbitrary chart transformation.
