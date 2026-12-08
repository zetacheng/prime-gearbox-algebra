# Factorial units

**[K, V] Classical recursion.** Set $U_p(n)=n!/p^{v_p(n!)}$, $B_p(n)=\prod_{1\le i\le n,\ p\nmid i}i$, and write $n=pq+r$. The multiples of $p$ contribute $p^q q!$ to $n!$. Removing the full power of $p$ gives $U_p(n)=B_p(n)U_p(q)$ as integers. Each length-$p$ block of $B_p(n)$ contains the nonzero residues once. Pairing inverses leaves product $-1$ by Wilson, which is also $1$ for $p=2$. The final block contributes $r!$. Hence

$$
 U_p(n)\equiv(-1)^q r! U_p(q)
  \equiv(-1)^{v_p(n!)}\prod_j d_j!\pmod p,
$$

where the last equality iterates through the radix digits. Inverting gives the leading $p$-adic unit of $1/n!$ after its power of $p$ is removed. The same rule gives factorial ratios and Lucas and Anton-type residues by taking quotients and retaining the carry-derived powers of $p$.

**[K, V] Higher precision.** Modulo $P=p^h$, the restricted product has a prefix table $B_p(r)\bmod P$ for $0\le r<P$, and each complete length-$P$ block contributes $B_p(P-1)$. Thus the exact same quotient recursion now uses modular unit blocks, with a quotient-dependent sign or unit determined by that product. Pairing inverses proves that the full unit-group product is $-1$ for odd prime powers. For $p=2,h\ge3$ the four self-inverses $1,-1,1+2^{h-1},-1+2^{h-1}$ give product $1$. At $h=1,2$ direct products give $1,-1$, respectively. The prefix implementation uses $O(p^h)$ scalar preprocessing/storage and logarithmically many quotient steps. It is unsuitable at high precision without further structure. Morita's convention has $\Gamma_p(n+1)=(-1)^{n+1}B_p(n)$ on natural $n$; iteration uses the arguments $\lfloor n/p^j\rfloor+1$. Granville's prime-power congruences give more specialized ways to track factorial ratios. [Granville](https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/binomial.html) · [Morita exposition](https://numdam.org/item/GAU_1977-1978__5__A1_0.pdf)

Lean proves exact factorial splitting, recursively removes the Legendre power, and proves the modular recursion with the restricted product. The simplification of that product via Wilson and the digit formula are written proofs. The exact script compares precision through $p^3$ with direct integer factorials.
