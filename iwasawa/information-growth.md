# The arithmetic information growth law

**Theorem VI.** Use the setup of the observation theorem and Q=M/K. If the exhibited embedding j:Q→N^t has finite cokernel C, then the minimal finite observed quotient S_I satisfies
```text
0 ≤ length(Q/IQ)−length(S_I) ≤ l·length(C),
```
when lengths are finite and I has l specified generators. Indeed S_I is exactly the image in N^t/IN^t, and the inclusion lemma in the simultaneous growth proof bounds its loss. More generally it suffices that these inclusion kernels have uniformly bounded lengths, even if the cokernel is infinite. Taking Q torsion with finite ordinary coinvariants gives the base-p information requirement
```text
I_n = μ(Q)p^n + λ(Q)n + O(1).
```
For simultaneous levels (k,n) in the stated cone one instead gets I_(k,n)=μ(Q)p^n+λ(Q)k+O(1), with explicit absolute error at most length H+2 length C_model+2 length C_obs for the given model and observation embedding. This formula compares actual finite outputs and does not infer control from notation.

Any deterministic representation preserving all future observations needs at least |S_I| states, since two distinct output profiles differ on some test; storing one state per class attains the bound. The least fixed-width bit count is ceil(I log₂ p). This gives matching information bounds, not a statement about runtime, encoding a representative, or discovery of a usable observation set.

Concrete example sets are M=A⊕A with projection to one coordinate, before and after allowing the swapping endomorphism. The minimal quotient changes from A to A². For A=Λ/(p) this increases μ by one. For A=Λ/(T−p) with odd p, it increases λ by one, and the ordinary lengths at each n are n+1 before and 2(n+1) after by LTE. For A=Λ/(p,T) it only changes a bounded exact count. The joint image after swapping is the whole target, so no finite reduction error occurs. These examples are explicit abstract modules. The cyclotomic measure reconstruction in this round provides a different genuine arithmetic module example without inventing Selmer operations.
