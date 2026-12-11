# Prime Gearbox Algebra: literature map and precise problem definitions

*Independent mathematical side line, started by Claude at the author's and ChatGPT's request. It is not assumed to serve the RH programme. If a general algebraic law comes out of it, it can be applied back to the collision, cross-tooth independence and determinant-gap questions afterwards. This note is a literature map and a set of problem definitions. It also contains one elementary proved result, the P1 theorem in §4 (not new; a consequence of Legendre's formula), with an exact numerical verification (`scripts/claude_pga_p1_check.py`). No change to Count, M3, Level IV, v50 or the RH status.*

**Labels used throughout:**
- **[K]** known theorem in the literature, with a reference;
- **[V]** verified in this repository, with the PR or round that verified it;
- **[H]** research hypothesis, not established;
- **[N?]** would be a possible new contribution if the corresponding [H] were proved and found to be absent from the literature.

Nothing labelled [H] or [N?] is claimed.

## 1. The objects in this repository [V]

These are the structures that the side line is about, as they occur in the RH work. All are already reviewed and merged.

- **The gearbox normal form** (Round 142, PR #55):
  - F_f(ϖz) = U_f·exp(Q), with Q = c′·C(ξz) and C = Σ_{e odd} Σ_{j≥0} Γ_e^{p^j}.
  - The teeth are Γ_e(z) = Σ_t z_t^{p^e}·z_{g^e t}, where g rotates the places.
  - v(c′) = −ε with ε = 1 − 1/(p−1), and v(ϖ) = 1/(p²−1).
  - The coefficients l′_{ej} = ξ^{(p^e+1)p^j}λ are uniform: they do not decay with j.
- **The leading term at a p-th power** (Round 143, PR #57). In exp(c′(C₀w + C₁w^p)), the coefficient of w^p is c′^p/p! + c′·(unit). The first term leads by (p−1)ε + 1 > 0, and this produces the scales v(H_r) = 1 + rε.
- **Cross-tooth accumulation** (Round 143). The mixed monomials w_i + w_j of different teeth carry the second-order term c′². The filtered gap lies between N(1+3ε) + 2Mε and 4N + 2M.
- **Arithmetic interference** (Prime Chain, PR #59).
  - The valuations of the edges alone do not determine the elementary divisors: the smallest tested counterexample is R142 at p = 3.
  - Fixed-seed evidence says coefficients are needed modulo p (Hom models) or modulo p² (R142).
  - Modulo p, the skeleton is I − φ², where φ combines Frobenius with the rotation.
- **Composites** (PRs #61, #62). In the two computed models, relative interference in one layer appears as a uniform absolute level in the two-layer composite. In those models the linear exponential terms suffice for this.

## 2. Literature map

### 2.1 Base-p digits and carries ("prime carries") [K]

- **Legendre's formula:** v_p(n!) = (n − s_p(n))/(p − 1), where s_p is the base-p digit sum.
- **Kummer's theorem:** v_p of a binomial coefficient is the number of carries when the two parts are added in base p. The multinomial version is v_p(n!/(k₁!⋯k_r!)) = (Σ s_p(k_i) − s_p(n))/(p − 1).

*Relevance.* Every coefficient of exp(c′C) is a sum of terms c′^N·(multinomial)/(factorials). So the valuation of each **single term** is a digit-sum expression. Whether terms **tie** and **cancel** is the interference question (§4, P2).

### 2.2 Artin–Hasse, Dieudonné–Dwork and Dwork's splitting function [K]

- **Artin–Hasse exponential.** It is E_p(X) = exp(Σ_{i≥0} X^{p^i}/p^i). It has coefficients in ℤ_p, so it converges on a larger disc than exp ([math/0511168](https://arxiv.org/pdf/math/0511168v1.pdf); Robert, *A Course in p-adic Analysis*, VII.2.2).
- **Dieudonné–Dwork criterion.** A series f ∈ 1 + xℚ_p[[x]] has p-integral coefficients exactly when f(x^p)/f(x)^p ≡ 1 mod p ([Wikipedia, Artin–Hasse exponential](https://www.wikipedia.org/wiki/Dwork%27s_lemma); Robert VII.2.3).
- **Exponential form of the criterion (corrected after ChatGPT's review).** For G ∈ Xℚ_p[[X]],

  exp(G) ∈ 1 + Xℤ_p[[X]]  ⇔  G(X^p) − p·G(X) ∈ pXℤ_p[[X]].

  This follows from the Dieudonné–Dwork criterion with f = exp(G), since f(X^p)/f(X)^p = exp(G(X^p) − pG(X)), and exp(pXℤ_p[[X]]) ⊂ 1 + pXℤ_p[[X]]. The converse direction uses that the logarithm of a series in 1 + pXℤ_p[[X]] lies in pXℤ_p[[X]] (Robert VII.2; Hazewinkel 1978).
  - In coefficients, with G = Σ c_jX^j: c_j ∈ ℤ_p for p ∤ j, and c_{j} − p·c_{pj} ∈ pℤ_p for every j ≥ 1.
  - **This couples adjacent p-power coefficients.** The earlier version of this note stated a coefficient-by-coefficient condition on j·c_j, taken from an excerpt of [math/0511168](https://arxiv.org/pdf/math/0511168). That condition is not equivalent in general and is withdrawn.
  - For a in a ramified extension, use the version with a Frobenius lift ([arXiv:2501.16281](https://arxiv.org/pdf/2501.16281), §3.2).
  - *Example used below.* G = a·Σ_{j≥0} X^{p^j} with a ∈ ℚ_p gives G(X^p) − pG(X) = −paX + (1 − p)a·Σ_{j≥1} X^{p^j}. So **exp(G) is integral exactly when a ∈ pℤ_p**. This is checked numerically as a control in `claude_pga_p1_check.py`.
- **Truncated versions.** Krattenthaler and Müller prove lower bounds for the valuations of the coefficients of exp(S) under weaker hypotheses than Dwork's lemma ([arXiv:1412.7014](https://arxiv.org/pdf/1412.7014)). *This is the closest known tool to our situation, where exp(c′C) is not integral.*
- **Dwork's splitting function.** θ(X) = exp(π(X − X^p)), with π^{p−1} = −p, converges for v_p(x) > −(p−1)/p² ([arXiv:1206.1387](https://arxiv.org/pdf/1206.1387)). Equivalently, its radius is p^{(p−1)/p²} > 1 ([arXiv:2509.26295](https://arxiv.org/pdf/2509.26295)).
- **Principal parts of splitting-function coefficients.** These are known explicitly, with products of factorials of base-p digits, close to Stickelberger's congruence ([arXiv:1206.1387, Lemma 1.2](https://arxiv.org/pdf/1206.1387)).
- **Artin–Hasse-type series and roots of unity.** K. Conrad's expository note ([AH and roots of unity](https://kconrad.math.uconn.edu/blurbs/gradnumthy/AHrootofunity.pdf)) covers the truncated series AH_n and their convergence discs.

### 2.3 Witt vectors [K]

- **Ghost components and the "miracle".** The ghost components are w_n = X₀^{p^n} + pX₁^{p^{n−1}} + ⋯ + p^nX_n. The addition and multiplication polynomials are determined by the ghost equations, and they have integer coefficients (Hazewinkel, [Witt vectors, Part 1](https://arxiv.org/pdf/0804.3888), §5; Rabinoff, [The Theory of Witt Vectors](https://www.arxiv.org/pdf/1409.7445)).
- *Relevance.* The Witt addition polynomials are the universal "carry" rule for sums of p-power terms.
- **Artin–Hasse exponential relative to a Witt vector.** For λ ∈ W(𝒪_L), E(λ, X) is integral because E is integral ([arXiv:1107.1120](https://arxiv.org/pdf/1107.1120), Def. 5.4).

### 2.4 Formal groups [K]

- **Hazewinkel's functional equation lemma.** A logarithm that satisfies f(X) = g(X) + (s/p)·σ_*f(X^q), or a multi-term variant, yields an integral formal group. The lemma also controls the integrality of related series. Two logarithms with "the same" functional equation give isomorphic groups ([Hazewinkel 1977](https://ir.cwi.nl/pub/9959/9959D.pdf); [Hazewinkel 1979](https://ir.cwi.nl/pub/10382/10382D.pdf); [arXiv:1201.4023](https://arxiv.org/pdf/1201.4023), Thm 1.5).
- **Lubin–Tate and Honda.** These are the standard constructions of one-dimensional formal groups over local rings; Hazewinkel's approach recovers Lubin–Tate.

### 2.5 Frobenius-semilinear algebra [K]

- Dieudonné modules, isocrystals and the Dieudonné–Manin classification by slopes are the standard language for linear algebra twisted by Frobenius.
- Dwork theory and Adolphson–Sperber relate Newton polygons of L-functions of exponential sums to Hodge polygons.
- These enter only through hypothesis H3 below.

## 3. Dictionary between our objects and the classical ones

| Ours | Classical | Status |
|---|---|---|
| exp(c′·Σ_j Y^{p^j}) for one tooth Y = Γ_e | exp(Σ_j b_j Y^{p^j}/p^j) with b_j = p^j·c′: an Artin–Hasse exponential "relative to" the ghost vector (c′, pc′, p²c′, …) | formal identity, immediate from the definitions **[V]** (definitional) |
| v(c′) = −ε < 0 | The classical integrality theorems assume an integral Witt vector. Here λ₀ = c′ is **not** integral, so E is not integral, and only the truncated (Krattenthaler–Müller) or rescaled (Dwork) versions apply. | **[K]** for the tools; their application here is open |
| the leading term c′^p/p! at w^p, with lead (p−1)ε + 1 | the special case n = p of P1 below: a^p/p! against a, with gap (p−1)|v(a)| + v(p!) | **[V]**: Round 143, and P1 below |
| valuations of the single terms of a coefficient | Legendre and Kummer: digit sums | **[K]** |
| ties and cancellations between terms (#59 interference) | carries beyond the first digit; Witt addition polynomials | **[H]**, see H1 |
| mod p skeleton I − φ² | σ-linear operator; slopes | **[H]**, see H3 |

## 4. Precise problems

**P1. Exact profile of a single tooth (solved for v(a) < 1/(p−1)).**
- *Setting:* f_a(Y) = exp(a·Σ_{j≥0} Y^{p^j}), with a in a finite extension of ℚ_p.
- **Theorem [V].**
  - (i) If v(a) < 1/(p−1), then v_p([Y^n] f_a) = n·v(a) − v_p(n!), and a^n/n! is the **unique** term of least valuation.
  - (ii) Moreover [Y^n] f_a = (a^n/n!)(1 + r), with r = 0 for n < p and v(r) ≥ 1 − (p−1)v(a) for n ≥ p. Equality is attained at n = p.
  - Credits: ChatGPT derived the formula for v(a) < 0, and then the residue-gap bound together with the extension to v(a) ≤ 0. Claude reviewed both proofs and noticed that the same argument works up to v(a) < 1/(p−1).
- *With v(a) = −ε:* by Legendre, the valuation is −n + s_p(n)/(p−1). The gap in (ii) is (p−1)ε + 1, which is the gap of Round 143.
- *Proof.*
  - Expansion: f_a = Π_j exp(aY^{p^j}). So [Y^n] f_a = Σ a^N/Π_j k_j!, summed over (k_j) with Σ_j k_j p^j = n, where N := Σ_j k_j.
  - The term for (k_j) has valuation N·v(a) − Σ_j v(k_j!). Its excess over a^n/n! is

    Δ = (n − N)(−v(a)) + v(n!) − Σ_j v(k_j!).

  - By Legendre, v(n!) − Σ_j v(k_j!) = [n − N + Σ_j s_p(k_j) − s_p(n)]/(p−1).
  - The digit sum is subadditive and s_p(k·p^j) = s_p(k). Since n = Σ_j k_j p^j, this gives s_p(n) ≤ Σ_j s_p(k_j).
  - Hence Δ ≥ (n − N)·(1/(p−1) − v(a)).
  - If N < n, then n − N = Σ_j k_j(p^j − 1) ≥ p − 1. So Δ ≥ 1 − (p−1)v(a), which is > 0 exactly when v(a) < 1/(p−1). This proves (i), and (ii) for n ≥ p. For n < p, the only decomposition is k_0 = n.
  - Equality: at n = p with k_1 = 1, both inequalities are equalities, since n − N = p − 1 and s_p(p) = 1 = s_p(1). ∎
  - *Review notes.* The only inputs are Legendre's formula and the subadditivity of s_p. At v(a) = 1/(p−1) the bound gives only Δ ≥ 0, so ties are possible (see below).
- *Numerical verification* (`scripts/claude_pga_p1_check.py`, output `explorations/prime-gearbox-algebra-p1-output.txt`; exact ℚ(ϖ); fixed seed 20261207):
  - Cases: p = 3, 5, 7 up to n = 60, 40, 30, with seven valuations each. These are four negative ones (including −ε), v(a) = 0, and two with 0 < v(a) < 1/(p−1). Random unit factors.
  - The formula holds for every n.
  - The residue is exactly 1 for n < p.
  - The minimum residue gap equals 1 − (p−1)v(a) in every case, as (ii) predicts.
- *Boundary and controls (outside the theorem):*
  - At v(a) = 1/(p−1) with a = ϖ^{p+1}, the formula fails for p = 3: at 36 of 61 n, first at n = 9. For p = 5 and 7 it held in the tested range. **The p = 3 boundary is a genuine instance of valuation ties with residue cancellation (levels L2 and L3 of H1) in one variable.** It is a useful test case for P2.
  - With a = p and a = p/(p+1), so v(a) = 1, exp(G) is integral and the formula fails, as the Dieudonné–Dwork criterion predicts.
  - a = 1 and a = 1/(p+1) are covered by the theorem.
- *Status:* proved and verified. **Not new:** it is an elementary consequence of Legendre's formula.
- *Consequence for P2:* a **single** tooth has no **minimal-valuation** ties when v(a) < 1/(p−1), which includes our v(c′) = −ε. Terms of equal non-minimal valuation may still occur, but they do not affect the valuation of the coefficient. So minimal-valuation ties in P2 can come only from the multivariable structure: several teeth, the rotation, the multinomial expansion of Γ_e^k, and the permutation sums in Schur determinants (§4, P2).

**P2. Teeth, collisions and carries.**
- *Setting:* C = Σ_t z_t^{p^e}·z_{gt} (or the full Σ_{e,j}), and the coefficient of z^μ in exp(a·C).
- That coefficient is a sum over **decompositions** of μ into tooth monomials. Each term is a^N times multinomial factors, and its valuation is given by digit sums (§2.1).
- *Questions:*
  - (a) when is the term of least valuation unique, so that the coefficient's valuation is exact;
  - (b) when several terms tie, how large is the cancellation?
  - (c) **Schur determinants** (added at ChatGPT's suggestion). For an r×r Schur minor M, the standard expansion det M = Σ_{σ∈S_r} sgn(σ)·Π_{i=1}^{r} M_{i,σ(i)} is a second sum on top of the coefficients. Valuation ties can occur **between permutation terms** even when every entry has an exact, tie-free valuation. *Question:* when do several permutations attain the least valuation (L2 at the determinant level), and when do their leading residues cancel (L3)? This is a plausible main source of the interference seen in #59, where the edge valuations alone did not determine the elementary divisors.
- **H1 [H]** (falsifiable, stated in three separate levels; a counterexample at any level refutes that part):
  - **L1, digit carry:** a combinatorial property of the base-p digits of the exponents in a decomposition of μ along the rotation orbit.
  - **L2, valuation tie:** two or more decompositions attain the least valuation.
  - **L3, residue cancellation:** the tied leading residues sum to 0 modulo the next valuation step, so the true valuation is higher than the least term valuation.
  - *H1a:* L2 occurs exactly when a specified L1 carry pattern occurs.
  - *H1b:* given L2, whether L3 occurs, and how deep the cancellation goes (modulo p^r), is governed by the Witt addition polynomials S_r of the ghost vector of a.
  - L1 ⇒ L2 and L2 ⇒ L3 are separate claims. Neither is assumed.
  - The same three levels apply at the determinant level of (c), with permutations in place of decompositions.
- This would explain the mod-p versus mod-p² precision found in #59.
- *Status:* hypothesis. **[N?]** if proved and not already in the literature on Dwork exponential sums.

**P3. A functional-equation characterisation.**
- *Question:* does log F (or the generating series of the gearbox jets) satisfy a Hazewinkel-type functional equation f(X) − Σ_i (s_i/p)·σ_*^i f(X^{q^i}) ∈ integral, with σ given by the rotation g?
- **H2 [H]:** yes, with s_i determined by l′_{ej}. If so, the functional equation lemma would give integrality and isomorphism statements for free.
- *Status:* hypothesis.

**P4. Frobenius rotation and slopes.**
- *Question:* are the valuation thresholds that appear (1 + rε, and the bounds (1+3ε) and 2ε of the gap) slopes of a σ-semilinear operator built from the I − φ² skeleton?
- **H3 [H]:** speculative. Lowest priority. Kept so that the broad direction stays recorded.

## 5. What would and would not be new

- **Not new:**
  - the P1 theorem (an elementary consequence of Legendre's formula and the subadditivity of digit sums);
  - integrality of Artin–Hasse-type series;
  - the Dieudonné–Dwork criterion and its truncations;
  - Kummer/Legendre;
  - Witt vector carries;
  - the functional equation lemma.

  Results in §1 that reduce to these should be **cited**, not re-proved.
- **Possibly new [N?]:** P2 (H1), an exact interference criterion for multivariable Frobenius-rotated exponentials with uniform, non-decaying coefficients and negative-valuation scale. Possibly also P3 (H2), if the rotation enters the functional equation in a way that is not covered by the standard multi-dimensional lemma.
- **Before claiming novelty:** both need a targeted literature check, in particular of
  - Krattenthaler–Müller and its citations;
  - the Adolphson–Sperber and Dwork literature on exponential sums and Newton polygons;
  - Hazewinkel's multi-dimensional functional equation lemma.

## 6. Proposed first steps (separate PRs)

1. **P1: done.** The formula, its proof and the verification are in §4.
2. **P2, small cases.** One rotation orbit, o = 2 or 3. First calibrate on the one-variable boundary case (p = 3, v(a) = 1/2), where L2 and L3 are known to occur. This case is kept as a standing counterexample to any statement that would claim no ties at the critical valuation. H1 is **not** assumed: every case is recorded whether it supports H1a/H1b or refutes them. List all decompositions for small μ, and record the three levels separately for each μ: L1 carries, L2 ties and L3 residue cancellation. Do the same for the permutation terms of small Schur minors built from these coefficients. Keep every case, including failures of H1a and H1b.
3. Only after P1 and P2: test whether the resulting criterion reproduces the #59 interference examples.

## References

- A. M. Robert, *A Course in p-adic Analysis*, GTM 198, ch. VII.
- M. Hazewinkel, *Formal Groups and Applications* (1978); [Witt vectors, Part 1](https://arxiv.org/pdf/0804.3888); [Constructing formal groups I](https://ir.cwi.nl/pub/9959/9959D.pdf); [The functional equation lemma](https://ir.cwi.nl/pub/10382/10382D.pdf).
- J. Dieudonné, [On the Artin–Hasse exponential series](https://www.ams.org/journals/proc/1957-008-02/S0002-9939-1957-0087034-9), Proc. AMS 8 (1957).
- C. Krattenthaler, T. W. Müller, [Truncated versions of Dwork's lemma](https://arxiv.org/pdf/1412.7014).
- J. Rabinoff, [The Theory of Witt Vectors](https://www.arxiv.org/pdf/1409.7445).
- [Congruences for L-functions of additive exponential sums](https://arxiv.org/pdf/1206.1387).
- K. Conrad, [Artin–Hasse-type series and roots of unity](https://kconrad.math.uconn.edu/blurbs/gradnumthy/AHrootofunity.pdf).
- [Exponential functions in prime characteristic](https://arxiv.org/pdf/math/0511168).
- [Abel's problem, Gauss and Cartier congruences over number fields](https://arxiv.org/pdf/2501.16281).
- [Exponential power series, Galois module structure and differential modules](https://arxiv.org/pdf/1107.1120).
- [Formal group exponentials and Galois modules in Lubin–Tate extensions](https://arxiv.org/pdf/1201.4023).
