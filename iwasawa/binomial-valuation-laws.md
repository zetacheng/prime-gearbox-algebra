# Exact binomial valuation

For 1≤j≤p^n,
```text
v_p(binomial(p^n,j)) = n−v_p(j).
```
Indeed binomial(p^n,j)=(p^n/j)binomial(p^n−1,j−1). The latter factor is a unit because (1+T)^(p^n−1) mod p is the alternating geometric sum through degree p^n−1, by Frobenius and division by 1+T. This is the prime-power case of the classical carry theorem and gives the full multiplicative formal-group spectrum for [p^n]. It gives no coefficient formula for arbitrary elliptic formal groups.

Modulo p^k the first nonzero term of ω_n is at degree p^max(0,n−k+1). This includes n=0. The unique minimal weight relation used below additionally depends on the valuations of every coefficient, not just this first term.
