# Local division order quotients

**[K,V]** Use \(W+\Pi W\) or \(W+W\Pi\) with a fixed convention, where \(W\) is the unramified quadratic integer ring, \(\Pi w=\sigma(w)\Pi\) and \(\Pi^2=u p\) for a suitable central unit (\(-p\) for the chosen geometric Frobenius in the CM models). In the left-coefficient form,
\[
(a+b\Pi)(c+d\Pi)=(ac+u p b\sigma(d))+(ad+b\sigma(c))\Pi.
\]
The first coordinate modulo \(p^{\lceil r/2\rceil}\) and second modulo \(p^{\lfloor r/2\rfloor}\) give the additive quotient, each with two unramified coordinates. This follows from the half-integral valuation and parity of the norm terms. Each successive quotient has dimension 2 over \(\mathbb F_p\); the associated graded multiplication is twisted by the residue Frobenius, so order matters even when the additive quotient splits. The odd-level quotient has two extra cyclic \(p\)-digits on the even coordinate. There are \(p^{2r}\) classes, but quotient enumeration is unnecessary for the extraction algorithm.
