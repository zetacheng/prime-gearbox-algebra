# Radical and multiplicity

For positive primitive a+b=c, gcd(a,b)=1 implies pairwise coprimality. Write R_x=log rad(x), W_x=log x−R_x and R=R_a+R_b+R_c. Prime factorization gives log(abc)=R+W_a+W_b+W_c. The output has I=log c and W_c=Σ_{p|c}(κ_p−1)log p. Therefore ABC quality is
```text
q = (R_c+W_c)/R
  = 1 + (W_c−R_a−R_b)/R
  = (log c)/(log(abc)−W_a−W_b−W_c).
```
These are identities. Local depth tells how much of output mass lies at specified primes. It gives no upper bound on R_a+R_b and does not determine R_c.

By Bertrand's postulate, for fixed p and large k choose a prime a with c/2<a<c for c=p^k (apply the postulate at ⌊c/2⌋), and put b=c−a. Since a is larger than p, the triple is primitive. Depth at p is k, but q≤log c/log(c/2)→1 from above as an upper bound. To get growing output support with simultaneous selected growth, take c=L^k times the product of k new primes outside L and again choose a prime in (c/2,c). Then the selected valuations grow while support grows by k. In (1,u^n−1,u^n) the output radical is fixed, yet the input contributes new primes along suitable exponents. The square-based family in the ABC note has unbounded cancellation in the difference c−a and quality at most one for x≥3.

For a finite-set equality control, 1+26=27 and 2+25=27 have the same entire output valuation profile. Their radicals are 78 and 30 respectively, so their qualities differ. Empirical correlations over small primitive triples give neither a tail bound nor a Diophantine inequality.
