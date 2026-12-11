# ABC and an explicit restricted inequality

For every ε>0, ABC asserts the existence of K_ε with c≤K_ε rad(abc)^(1+ε) uniformly over positive primitive triples. Taking logarithms gives log c−(1+ε)R≤log K_ε. Since R=R_a+R_b+R_c, it is equivalent to W_c≤R_a+R_b+εR+log K_ε. Equivalently the quality satisfies q≤1+ε+log K_ε/R. The bounded term may depend on ε only. None of these identities bounds that term.

**Theorem VI [K].** Classical square-triple and squarefree-sieve specialization. For even x≥4 the quality is strictly below one. This family supplies no improvement toward the uniform ABC conjecture.

For even x≥2 with x−1 and x+1 squarefree, the triple
```text
a=(x−1)^2,  b=4x,  c=(x+1)^2
```
is primitive and satisfies c≤(3/2)rad(abc), and c≤rad(abc) for x≥3. For every fixed k≥1, infinitely many such x satisfy v₂(x)=k and consequently κ₂(c,−a)=k+2.

Indeed a+b=c. The odd numbers x±1 are coprime since their difference is two. Their gcd with x is one, and the triple is primitive since gcd((x−1)^2,4x)=1. As x±1 are squarefree, rad(abc)=(x²−1)rad(x)≥2(x²−1). The claimed inequalities follow from (x+1)/(2(x−1))≤3/2, and ≤1 for x≥3. Since both squares are odd, the depth for c−a=4x is exactly 2+v₂(x). To show infinitude, take x≡2^k mod 2^(k+1) and count x≤X. For each odd prime p≤√(X+1), at most 2(X/(2^(k+1)p²)+1) members are forbidden by p²|x±1. The sum over odd m≥3 of 1/m² is at most 1/4 by 1/(2j+1)^2≤1/(4j(j+1)), j≥1. Thus at least X/2^(k+2)−O(√X+1) survive for each fixed k. More explicitly, with q=2^(k+1) take X=64q². There are at least X/q−1 candidates and at most X/(2q)+2√(X+1) forbidden, so a qualifying x≤X exists for every k. Thus log c≤2 log(64q²+1)=4k log 2+O(1), while x≥2^k gives log c≥2k log 2. This elementary proof gives simultaneous squarefreeness and a repeated square output. This is a restricted classical-sieve consequence.

Fixed support on all three entries has S-unit finiteness. Fixing only support on the addends allows new output primes and gives no such finiteness directly. A fixed offset is likewise insufficient to treat both varying entries as S-units. Fixed power patterns can sometimes be handled by identities or Diophantine methods once extra structure is supplied. A uniform bound on the number of prime factors does not fix a finite set S. Prime-power inputs are a restricted search format; a general ABC inequality for that format is not derived here.
