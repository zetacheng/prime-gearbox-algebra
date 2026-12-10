# Sharp global budgets

**Theorem II [K,V].** For integer inputs a,b, let g=gcd(|a|,|b|) and H=max(|a|,|b|). The full mass satisfies I≤log(2H/g), with equality exactly when a=b. For opposite signs and nonzero sum, |a+b|=H−min(|a|,|b|)≤H−g, attained when the smaller absolute value equals g. For same-sign primitive inputs with H>1 the sharper bound is 2H−1, attained at consecutive positive or consecutive negative integers. These follow from the triangle inequality and the equality conditions. For r terms the general bound is rH/g with equality exactly when all terms have the same sign and absolute value H. With both signs and no zero inputs, the larger sign group's cardinality s gives |sum|≤sH−(r−s)g, since every input has absolute value at least g. The all-term gcd must be used.

For a finite prime set S, the identity is exact:
```text
exp(I_S) * exp(I_complement) = |x+y|.
```
In particular ∏_{p∈S}p^k_p divides |x+y| whenever κ_p≥k_p, giving H_in≥(∏ p^k_p)/2. Relative to the full primitive triple height H_3, the same bound drops the factor 2. These universal estimates can be attained or approached without fixed-base restrictions. Congruences and fixed-family structure can force much greater height, as in [the exact return theorem](minimum-height-cost.md).
