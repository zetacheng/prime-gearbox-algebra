# Exact fixed-support amplification

**[V]** For a single fixed prime \(p\) and \(N=p^a\), \(a\ge1\), its proper divisor sum is \(S_p(a-1)\). If a prime \(r\ne p\) divides this output, then \(\sigma(N)=N+s(N)\) is an \(r\)-unit and the two input valuations are both zero. Thus \(\kappa_r(p^a)=v_r(S_p(a-1))\) whenever the output is divisible by \(r\). For instance \(p=3,r=2,a=2^t\), \(t\ge1\), gives exact depth \(t+1\) by dyadic LTE. This is an unbounded depth theorem in a fixed-support family for one aliquot step.

**[V] Simultaneous independent increments.** Let \(R\) be any nonempty finite set of primes excluding \(p\). Pick \(L>0\) divisible by each \(\operatorname{ord}_r(p)\) at odd \(r\nmid p-1\), by each odd \(r\mid p-1\), and by 2 if \(2\in R\). Then \(r\mid S_p(L-1)\) for every target. For any \(t_r\ge0\) take \(a=L\prod_{r\in R}r^{t_r}\). The exact result is
\[
\kappa_r(p^a)=v_r(S_p(L-1))+t_r\qquad(r\in R).
\]
For odd \(r\) either \(v_r(a)=v_r(L)+t_r\) or \(v_r(a/d)=v_r(L/d)+t_r\) when using the fixed order \(d\). For 2 the exponent remains even and \(v_2(a)\) gains \(t_2\). The tie and exact depth follow from the preceding lemma. Positive increments can be chosen independently despite the same input prime and single exponent. The proof is an elementary consequence of LTE and does not assert these states lie on cycles or that iterates along one trajectory grow.

With any fixed coprime core \(G\), \(p\nmid G\), the successor of \(Gp^a\) equals \(((p\sigma(G)-(p-1)G)p^a-\sigma(G))/(p-1)\). In primes where both coefficients and denominator are units, large depth becomes a congruence in powers of \(p\) relative to a fixed target unit. Such congruences need not have solutions at all precisions. This reduction scopes a possible higher-core extension.
