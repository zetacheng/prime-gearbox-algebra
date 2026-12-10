# Exact local quaternion quotients

Write W=O_K, K the unramified quadratic extension of Q_p, with σ its nontrivial automorphism. In the cyclic division algebra use πa=σ(a)π and π²=−p. The reduced norm of a+bπ is N_K(a)+pN_K(b). The two nonzero summands have different valuation parity and cannot cancel, so w(a+bπ)=v_p(Nrd(a+bπ))=min(2v_p(a),1+2v_p(b)), with ∞ at zero. The ordinary division valuation used in PGA-010 is v_D=w/2. Multiplicativity follows from the reduced norm; equivalently the graded leading products below are nonzero. The maximal order is O_D=W⊕Wπ, with maximal ideal P=πO_D=O_Dπ. These are the classical structure of the local division order. Normalize w(π)=1 and w(p)=2.

**Theorem II.** Put r=2k+ε, ε∈{0,1}. Then P^r=p^(k+ε)W⊕p^kWπ, hence
```text
Q_r = W/p^(k+ε)W ⊕ (W/p^kW)π   as an additive group
|Q_r| = p^(2r)
|Q_r^×| = (p²−1)p^(2r−2).
```
Units are precisely the nonzero reductions at Q₁=F_p². This follows from multiplicativity and the inverse at valuation zero, or from inversion by the finite geometric series on the nilpotent ideal. The reduction Q_{r+1}→Q_r has kernel P^r/P^(r+1) with p² elements, a two-dimensional F_p space. At higher gaps the ring and unit reduction fibers have size p^(2Δ), for r≥1. The compatible inverse limit of the Q_r is the complete O_D. For an embedded global order the inverse limit is its local completion and may contain elements without a given bounded global lift.

Choose θ∈W with nonfixed residue. Then θ−σ(θ) is a unit and W=Z_p[θ]. An element a+bπ commutes with θ iff b vanishes modulo p^k. After this, it commutes with π iff a−σ(a)≡0 mod p^k. In the basis 1,θ the latter is exactly that its θ-coefficient vanishes mod p^k. Hence the center has p^(k+2ε) elements. At even r the center is the scalars, at odd r it has the additional highest even grade, and r=1 is commutative.

Two elements a+bπ and c+dπ commute precisely when both congruences hold:
```text
p(bσ(d)−dσ(b)) ≡ 0 mod p^(k+ε),
d(a−σ(a)) − b(c−σ(c)) ≡ 0 mod p^k.
```
At r=2 the first is automatic. A nonfixed a gives p² choices of (c,d) commuting, a fixed a with b≠0 gives p³, and central elements give p⁴. The total number of ordered commuting pairs is p·p⁴+(p²−p)p⁴+p(p²−1)p³. At r=1 every pair commutes. The exact general congruences also give centralizer counts by a finite additive kernel computation, without a closed count claimed here for every r.
