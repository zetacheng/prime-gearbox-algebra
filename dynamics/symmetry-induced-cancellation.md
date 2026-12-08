# Symmetry-induced cancellation

**[K, V] Orbit sums.** A permutation of labels given by $R$ preserves the constrained fiber when $AR=PA$, $MR=SM$, $P\mu=\mu$, $Sb=b$, where $P,S$ permute the corresponding rows. Preservation of coefficient valuations preserves the score. Equal coefficients and factorial data make residues invariant. If a coefficient automorphism is involved, check its action on the uniformizer and rescaled coefficients and include the resulting unit multiplier in the residue action. For invariant residues an orbit contributes $|O|r(q)$. If a finite $p$-group acts, non-singleton orbit sizes are divisible by $p$, so only configurations fixed by the entire group contribute. This also holds over residue-field extensions of characteristic $p$.

If $r(hq)=\chi(h)r(q)$ for a multiplicative character, a nonzero residue forces the stabilizer into $\ker\chi$. The coset sum vanishes if $\chi$ is nontrivial, since translating it multiplies it by some $\chi(h)\ne1$. A finite $p$-group has no nontrivial character into a characteristic-$p$ field's multiplicative group. The sign character is trivial in characteristic two. For a cyclic action with $r(gq)=\sigma(r(q))$, the orbit sum is a trace on the fixed field of the appropriate power of $\sigma$, possibly multiplied by a repetition count if the residue period divides the orbit length. A trace can be nonzero when its length is divisible by $p$. For instance in $\mathbb F_4=\mathbb F_2[\omega]/(\omega^2+\omega+1)$, $\omega+\omega^2=1$. For general twisted semilinear actions, use the actual orbit sum in the representation, or its norm operator if the stabilizer permits it. Averaging by division by the group order requires that order invertible. Rotation of the gearbox only gives a fixed-fiber action in the stabilizer of the target and resource cuts. A target supported at the start of just one asymmetric tooth is generally moved to a distinct fiber.

## Two-place all-level theorem

**[V]** Take $p=2$, the permutation exchanging two places, common $v(a)=0$, and all positive odd levels with all $j$, in the normalized gearbox exponential. Set $k=2^t-1$ and $\mu=(3k,3k)$, $t\ge5$. The two minimizing grouped configurations are the exchanged copies of $(k-5,k+2,1,0,0,\ldots)$, with counts ordered by level then place. The predicted valuation is $-(2k-t-3)$, and the actual valuation is **$-(2k-t-3)+1$**. This dyadic permutation model is the uniform formal family. The reviewed Round 142 chart itself is stated for odd inert primes.

**Proof.** For $e\ge3$ let $c_e,d_e$ be the two higher-level counts and $K_e=(2^e+1)/3$. Solving the level-1 block gives the first two counts $k-u,k-v$, where

$$
 u=\sum_{e\ge3}[(2K_e-1)c_e-(K_e-1)d_e],\qquad
 v=\sum_{e\ge3}[(2K_e-1)d_e-(K_e-1)c_e].
$$

The total count is $2k-B$ with $B=\sum_{e\ge3}(K_e-1)(c_e+d_e)$. Each $K_e-1$ is even, is 2 at $e=3$, and is at least 10 at larger levels. The score loss from $2k$ is $B$ plus the total bit count. When $B=0$ the loss is $2t$. When $B=2$ there is one $e=3$ letter and the two configurations have loss $t+3$, since the low counts are $2^t-6,2^t+1$. When $B=4$, the cases of two letters at one place or one at each have losses $t+6$ and $2t+2$. When $B=6$, all higher counts lie at level 3 and their two bit counts sum to at least 2. One of $u,v$ is positive and at most 15, so the corresponding low count has bit count at least $t-4$. The other low count is positive for $t\ge5$, hence the loss is at least $t+5$.

For $B\ge8$, interchange the places if needed to take $u>0$, since $u+v>0$. Then $u\le(5/2)B$ and feasibility implies $u\le k$. A positive integer with $d$ one-bits is at least $2^d-1$. Since $(5/2)B+1<2^{B-3}$ for $B\ge8$, the bit count of $u$ is at most $B-4$. The complement $k-u$ therefore has at least $t-B+4$ one-bits, and at least one higher letter has nonzero bit count. This gives loss at least $t+5$. These cases certify a gap of at least 2 between the two top configurations and all others. By exact regrouping the two top terms retain their original valuations and are *exactly equal*, including all mixed-power contributions. Their sum multiplies one term by 2, so gains one valuation unit. The higher layers cannot affect that order. ∎

At $t=3$ exact computation finds three tied minima and depth zero. At $t=4,a=1$ the next layer is only one unit away and the exact depth is two. Thus rotation invariance alone gives neither cancellation nor its depth.

## An odd-prime full-family certificate

**[V]** Take $p=3$, a three-cycle $P$, all positive odd levels with all $j$, $k=3^9-1=19682$, $\mu=(4k,4k,4k)$, and the inherited $v(a)=-1/2$. The predicted valuation is $-59021$, and the actual valuation is **$-59020$** for any common coefficient of that valuation and unit coordinate scale. This is an exact result for the odd-prime exponential form on the specified orbit. Its use in an actual theta coefficient additionally needs the admissible chart and control of its remainder.

**Finite proof.** All configurations satisfy $4\sum q_{1,i}+\sum_{e\ge3}(3^e+1)\sum_i q_{e,i}=12k$. Thus the uncorrected count deficit is at least 60 per occurrence of any $e\ge5$, and exactly six per occurrence at level 3. Work with twice the corrected score. The loss from $6k$ is at least 120 with any $e\ge5$ count, and at least 60 with five or more level-3 counts. The remaining 35 triples $c,d,f\ge0$, $c+d+f\le4$, determine all low counts through $(3I+P)^{-1}(28I)=9I-3P+P^2$. They give the precise loss

$$
 12(c+d+f)+\sum_i s_3(q_i),\qquad
 q=(k-9c+3f-d,\ k-9d+3c-f,\ k-9f+3d-c,\ c,d,f).
$$

The minima on shells $c+d+f=0,1,2,3,4$ are $54,50,60,72,84$, respectively. These finite numbers follow from substituting the triples, or from the complete list in the exact output. The three terms at loss 50 form one rotation orbit of size 3, and their grouped contributions are exactly equal. All other grouped terms have valuation at least two above the minimum. Thus multiplication by 3 gains exactly one. Modulo 9 the rescaled sum is verified independently by factorial units for $a=\pi^{-1}$, $\pi^2=-3$. This demonstrates structural cancellation at an odd prime without adjusting the coefficient valuation or discarding mixed terms.
