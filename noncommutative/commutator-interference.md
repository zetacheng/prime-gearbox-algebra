# Exact fixed-generator commutator depth

**[V]** Let \(p\) be odd, \(D=K+K\pi\) with \(K/\mathbb Q_p\) unramified quadratic, \(\pi a=\sigma(a)\pi,\ \pi^2=-p\). Fix an integral unit \(\alpha\in K\) with \(\alpha-\sigma(\alpha)\) a unit. Let \(U=1+p\pi\). For every \(n\ge0\),
\[
v_D([U^{p^n},\alpha])=n+\tfrac32 .
\]
Both products in the difference are units of valuation zero. Their difference is nonzero, so this gives actual finite cancellation of arbitrarily large depth with two fixed generators \(U,\alpha\) and fixed representation. It is an ordered two-term difference in the geometric examples, where addition of maps uses the elliptic group law.

Write \(U^{p^n}=a_n+b_n\pi\). Its odd binomial terms are \(b_n\pi\); term \(j=1\) has \(v_D=n+3/2\), whereas every odd \(j\ge3\) has order at least \(n-v_p(j)+3j/2\) using \(\binom{p^n}{j}=(p^n/j)\binom{p^n-1}{j-1}\). Since \(v_p(j)\le(j-1)/2\) at odd primes, all are strictly higher. Thus \(v_p(b_n)=n+1\). The commutator is \(b_n(\sigma(\alpha)-\alpha)\pi\), proving its exact order. For \(p\ge5\) one can take \(U=1+\pi\) because for odd \(j\ge3\), \(v_p(j)<(j-1)/2\), giving \(n+1/2\). At \(p=3\), \((1+\pi)^3=-8\) is central, so the shallow statement genuinely fails.

For arbitrary filtered algebras \(v([X,Y])\ge v(X)+v(Y)\); if the leading graded classes commute their difference lifts the order. In the local graded skew ring leading terms \(u t^r,v t^s\) commute exactly when \(u\sigma^r(v)=v\sigma^s(u)\). This is an equality test at the minimum grade, not a formula for all higher coefficients. For actual supersingular maps the intrinsic valuation also gives the [exact lowest formal degree](../applications/elliptic-curves/noncommutative-formal-groups.md).
