# Global interference identity and local rules

**Theorem I [K,V].** At each p, use m=min(v_p(a),v_p(b)) and write a=p^m u, b=p^m v with u,v p-integral and at least one a unit. Then κ_p=v_p(u+v)≥0. It is zero when the input valuations differ. At a tie, the sum of the two unit residues detects the first cancellation, and their residues modulo p^h test κ_p≥h. Common nonzero scaling shifts all three valuations equally and preserves κ_p. A simultaneous sign change preserves depths, while changing only one sign replaces the unit sum with a difference. For odd p both sum and difference cannot cancel at a tie. At p=2 the sum and difference of two units, if nonzero, have one depth exactly one and the other at least two. This follows by examining the odd units modulo four.

For the primitive (x,y), at each p at least one of x,y is a unit. Thus κ_p=v_p(x+y), and
```text
product_p p^κ_p = |x+y|,
I(a,b) = log |x+y|.
```
Only the prime factors of x+y contribute. For integer a,b this is log(|a+b|/gcd(|a|,|b|)). With normalized |r|_p=p^(-v_p(r)), the product formula |r|∏_p|r|_p=1 for r∈Q× gives the same identity applied to r=x+y. Equivalently exp(I)=|a+b|∏_p max(|a|_p,|b|_p). For rationals the finite-place factor records denominator clearing and removal of common factors.

For an r-term list use the minimum over the original inputs. The same proof gives κ_p=v_p(primitive total). In sequential addition with no zero partial sum, the j-th partial valuation is the minimum of the previous partial and the new input, plus the new two-term depth. Summing such depths naively can overcount relative to the original minimum. For example at p=2, (1+1)+1 has first depth one, then total depth zero relative to the three original terms. For products of two sums with independent summands and nonzero totals, the minimum across all product terms and the resulting valuations both add. In convolution a coefficient sums only competing cross products; (1+x)(1+(p^k−1)x) has middle coefficient p^k despite unit contributions.
