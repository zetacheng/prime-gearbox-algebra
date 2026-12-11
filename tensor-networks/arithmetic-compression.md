# Polynomial contraction of exchangeable strands

**Theorem V [K], symmetric-power and weighted lumping specialization.** Take n ordered binary strands, all with transition matrix A=(a_ij), on t+1 layers. The initial weight and each following diagonal layer factor depend only on the Hamming weight, with explicit supplied tables f_l(0),…,f_l(n). Terminal contraction sums all states. Assume arithmetic in Z/MZ with precision B=⌈log₂(M+1)⌉. The same result allows differing matrices per layer at corresponding setup cost.

Aggregate state masses by orbit under S_n. From a state with k ones to destination weight j, choose l of its existing ones to remain ones and j−l zeros to change. Hence the row sum is

```text
K[k,j] = sum_l binom(k,l) binom(n-k,j-l)
  * a11^l * a10^(k-l) * a01^(j-l) * a00^(n-k-j+l).
```

Here max(0,k+j−n)≤l≤min(k,j). Initialize masses to binom(n,k)f_0(k), update by this K and multiply by the new fence. The quotient recurrence follows from [weighted lumping](symmetry-quotients.md). No division by group size occurs. The sum defining K has exactly binom(n+3,3) terms over all k,j, by the four transition-type counts summing to n. Modular powers and a Pascal table can be obtained by O(n²) ring operations. Even using unreduced Pascal coefficients uses polynomial bit complexity. Total ring cost O(n³+tn²) and working residues O(n²), including construction of K. Explicit full-state transfer using bitwise application of A to each strand takes Θ(t n 2^n) modular arithmetic slots and Θ(2^n) materialized positions. With explicit fence tables the quotient runtime is polynomial in the compact input length and hence subexponential there. This comparison is to the stated full-state algorithm. Symmetric tensor powers and lumping already explain the compression, and optimized baselines can exploit the same symmetry.

Orbit terms with known valuation ≥h above a common exact scale can be dropped entirely from a modular sum. If the only requested output is a normalized jet, retain the original minimum separately or prove that pruning cannot erase it. An exact sign-reversing fixed-point-free symmetry permits eliminating all its pairs with one structural proof. Discovering an arbitrary orbit quotient or such an involution can dominate contraction.

The competing classical symmetry-aware algorithm computes the same kernel on the occupancy-count quotient. In the divided orbit-sum basis the matrix is the induced action of the identical one-strand operator on symmetric tensors (or variants using invariant tensors over arbitrary coefficient rings). In any characteristic the orbit-mass pushforward is verified by the displayed transition sums, without dividing by orbit sizes. For identity fences, independently contract each strand and raise the scalar result to the strand count. The exponential comparison is solely with materialized bitwise states. No advantage over either classical symmetry-aware baseline is established.
