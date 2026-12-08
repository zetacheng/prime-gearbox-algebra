# Common-core amicable constructions

**[K,V]** With \(A=GP,B=GQ\) and \(\gcd(G,PQ)=1\), write \(\lambda=\sigma(G)/G\). The exact equations are \(\sigma(P)=\sigma(Q)\) and \(\lambda\sigma(P)=P+Q\), along with distinct \(P,Q\). If \(G=\gcd(A,B)\), then \(P,Q\) are coprime, but may still share primes with \(G\). In the overlapping case write \(g_\ell=v_\ell(G)\) and \(u_\ell=v_\ell(P)\). Then \(\sigma(GP)/\sigma(G)=\prod_{\ell\mid P}S_\ell(g_\ell+u_\ell)/S_\ell(g_\ell)\); use the analogous expression for \(Q\). The coprime formula does not apply to these cases. For instance 1184 and 1210 have gcd 2, but both sides need not have their full power of 2 contained in that gcd.

For squarefree coprime sides, equality of divisor sums requires equality of products of shifted primes, while the sum condition depends on the unshifted products. A collision among the shifted products is only a first filter.

## [K,V] Two-prime versus one-prime tails

For distinct primes \(p<q,r\), all away from \(G\), first enforce \(r+1=(p+1)(q+1)\). The second exact equation becomes
\[
\delta=2-\lambda=\frac1{p+1}+\frac1{q+1}.
\]
Indeed \(pq+r=2(p+1)(q+1)-(p+q+2)\). It follows that \(\lambda\ge2\) is impossible. Write \(\delta=A/B>0\) reduced. Then
\[
(A(p+1)-B)(A(q+1)-B)=B^2.
\]
Each factor is positive; every divisor pair \(d<B<e\) of \(B^2\) gives \(p=(d+B)/A-1\), \(q=(e+B)/A-1\), after integrality and primality checks, followed by the test for \(r\) and all coprimality requirements. The strict bounds \(1/\delta<p+1<2/\delta\) give an independently valid scan. This is Euler-type shifted-product arithmetic with the stated core inputs and output conditions.

For \(G=2^n\), \(\delta=2^{-n}\). Taking \(d=2^{n-1},e=2^{n+1}\) yields Thābit's \(p=3\cdot2^{n-1}-1\), \(q=3\cdot2^n-1\), \(r=9\cdot2^{2n-1}-1\). For \(n>1\) they are distinct odd integers, and if prime are coprime to \(G\). The formula verifies the classical \(n=2,4,7\) examples. Other shifted divisors may work, even when the Thābit choice fails. At \(G=256\) the exact search gives \((257,33023,8520191)\); it is a computed Euler-type example, with no discovery or novelty claim. Breeder methods can introduce extra parameters from a seed and need their own primality conditions. Neither the present reduction nor a conditional family gives infinitely many admissible parameters.

## [V] Finite recursive certificate for prescribed exponent templates

Fix \(G\) and prescribe finite multisets of positive exponents for the prime-power slots of \(P,Q\). Require all tail primes to be distinct across and within the sides and away from \(G\). There are finitely many pairs in the template, and the following branch bounds provide a complete search with no externally imposed prime cutoff.

For any assembled prefix in ascending tail-prime order, let \(R_1=P_0/\sigma(P_0)\), \(R_2=Q_0/\sigma(Q_0)\), and let \(k_i\) be the number of unused slots on side \(i\). If at least one slot is unused, every solution has \(H=R_1+R_2-\lambda>0\), since a finite extra prime power lowers that side's ratio strictly and \(\lambda=P/\sigma(P)+Q/\sigma(Q)\) for a solution. If the next prime is \(\ell\), then necessarily
\[
\ell\le\frac{k_1R_1+k_2R_2}{H}.
\]
To prove it, each remaining factor on a side is \(u=p^a/S_p(a)\) with \(0<1-u<1/p\le1/\ell\); the inequality follows from \(S_p(a)/p^a<p/(p-1)\). A product of these factors satisfies \(1-\prod u\le\sum(1-u)\), by induction. A valid completion therefore loses at most \((k_1R_1+k_2R_2)/\ell\) from the prefix sum. Branch over primes in the bound and all remaining roles. Reject nonpositive \(H\), and at complete nodes check both exact equations. Each node is finite, depth is fixed and the bound contains every valid next prime. This works for positive exponents beyond 1, without replacing geometric sums by shifted primes. Uniform complexity in binary core size is not established. Variable unbounded exponents, overlapping cores and size-dependent numbers of slots are outside this proof.

The experiments include an exhaustive no-pair certificate for \(G=2\) with one square versus one prime, and for \(G=4\) with two squarefree primes on each side recover exactly the ordered versions of \((2620,2924)\) and \((5020,5564)\) in this template. Borho proves a stronger qualitative finiteness theorem with bounded prime counts and bounded common-factor multiplicity. The result here gives an explicit recursive cutoff specialized to supplied exponent templates. Priority for this exact branch bound is unestablished. [Exact output](../../explorations/pga-008-exact-output.txt)
