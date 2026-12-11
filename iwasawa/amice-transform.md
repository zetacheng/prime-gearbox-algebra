# Sharp finite Amice reconstruction thresholds

**Theorems VIII–IX [V].** The Amice transform is A_μ(T)=Σ_j (∫binomial(x,j)dμ)T^j. Uniform Mahler expansion gives the bounded measure correspondence with Λ, and the binomial addition identity gives convolution→multiplication. A Dirac mass at a has transform (1+T)^a. In particular coset masses at resolution p^n and coefficient precision p^k are exactly its class modulo I=(p^k,ω_n).

For arbitrary measures there are two sharp finite thresholds. Put q=p^n and assume n≥1,k≥1:
```text
known masses imply first A=p^max(0,n−k+1) consecutive moments mod p^k;
first B=q+(k−1)(q−q/p) consecutive moments imply all masses mod p^k.
```
The first A moments count from degree zero. By the exact binomial law ω_n has first nonzero mod p^k at degree A. Thus I⊆(p^k,T^A), and at degree A, the signed measure δ_q−δ_0 gives the matching ambiguity. To prove the reverse implication, let e=q−q/p. The exact nilpotence index of T in Λ/I is B. For the proof, weight a term cT^j by e v_p(c)+j. Reducing T^q via ω_n is weight-nondecreasing. For 1≤j<q the weight of its coefficient in the relation equals q only at j=q/p: valuation one terms have j≥q/p, and when valuation at least two, 2e+j>q. Give zero coefficient infinite weight. Repeated monic reduction of T^B leaves no coefficient of degree <q with valuation <k, since their weights are at most (k−1)e+q−1. For T^(B−1), a unique branch of exactly the initial weight repeatedly takes degree q/p in the relation; each step lowers the exponent by e and the branch ends at T^(q−1) after k−1 steps. Its coefficient mod p^k is (−binomial(q,q/p))^(k−1), nonzero. All other branches have strictly larger weight and cannot affect this coefficient mod p^k. Therefore B is exact, and (p^k,T^B)⊆I. Any shorter initial window admits ambiguity from a monomial T^D with D<B and T^D nonzero modulo I. For n=0 both thresholds are one.

This is an exact arithmetic–analytic interface on the completed group ring of the cyclotomic Γ. It gives compact precision certificates about what observations recover. The thresholds are for consecutive moments and arbitrary Z_p-valued measures; sparse special families can admit less data. No identification with a particular Selmer module follows.

The cyclic nilpotence index is a special case of the finite abelian p-group result of [Clark–Schauz](https://arxiv.org/abs/2201.02763). The finite-window comparison also uses the separate first visible coefficient of the cyclic relation.
