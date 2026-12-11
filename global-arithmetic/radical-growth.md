# Forced prime support at the least-height return

**Theorem V [V,N? as a combined estimate].** In Theorem IV, let E_u consist of 1 and the actual exceptional orders for u^d−1 in Bang–Zsigmondy. For every feasible exponent n and its target period L,
```text
rad(u^n−1) ≥ product_{d|L, d not in E_u} (d+1).
```
For each such d, u^d−1 divides u^n−1 because L|n. Its primitive prime p_d has order d, so p_d≥d+1, and distinct orders give distinct primes. At least τ(L)−|{d|L : d∈E_u}|−|S| such primes lie outside S, when this expression is positive. Writing rad_outside_S for the product of prime divisors outside S, the separate bound is rad_outside_S(u^n−1) ≥ (product_{d|L, d not in E_u} (d+1)) / (∏_{p∈S}p). This follows by removing the selected primitive primes in S from the proved product. The preceding bound concerns the full radical. The inequality applies at n=L, the exact minimum-height realization, as well as every other realization. From ∏_{d|L}d=L^(τ(L)/2) it gives
```text
log rad(u^n−1) ≥ (τ(L)/2) log L − sum_{d in E_u, d|L} log d.
```
Since τ(L)≥∏_{p∈S}(k_p−h_p+1), this converts several independently prescribed depths into an explicit support and radical bound. For a single active prime increasing depth implies at least linear-in-depth distinct prime count and a quadratic-in-depth lower estimate for log radical. The height at the minimum grows exponentially in that depth. In particular this estimate supplies no fixed positive lower bound for log radical/log height. The same local requirements cannot be met with all output prime factors confined to any fixed set as the active depths go to infinity.

The classical input is the primitive-divisor theorem, and multiplication of the distinct-order primes is elementary. The target-vector formulation and its combined optimal-return estimate warrant priority comparison. No claim of a first general radical estimate is made.
