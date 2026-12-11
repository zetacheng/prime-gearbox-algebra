# T1.19 — Cross-layer residual cancellation and image–kernel compatibility (Claude, exploratory)

Builds on T1.18 (#75), not merged. Pinned upstream: 5b395ff.
Script: `scripts/claude_t1_19_residual_cancellation.py` (exact, deterministic). Output: `explorations/claude-t1-19-residual-cancellation-output.txt`, which records the commands used.
Labels: **[P]** proved here; **[K]** checked by exact computation; **[H]** hypothesis or reading; **[C]** conditional.

**Scope warning.** All models are one-row (Sym) weights on the rank chain 1 → N → N+1. They are **not** taken to represent the pinned multi-row Schur weights (§5). Only minimum valuations are studied; determinant spectra are not computed or inferred. No Count, M3 or RH conclusion is drawn.

## 1. Closed forms: the composite is an apolar pairing [P]

For the PR #62 chain (prev: Sym^A ⊗ Sym^B on Hom(C¹, C^N) at two places; last: Hom(C^N, C^M); A = kp, B = k; forward teeth), the jet factor μ! cancels the multinomials. With Γ(u) = Σ_c u_{τ,c}^p u_{g,c} (intermediate variables) and X(x) = Σ_b x_{τ,b}^p x_{g,b} (output variables):

- K_prev[α, ν_p] = A!B!·ϖ^{−(A+B)}·c^n/n!·[Γ^n]_{α−ν_p};
- K_last[r, (α, (ρ, β))] = α!·ϖ^{−(A+B)}·c^m/m!·κ_m(r − ρ)·[Γ^m]_{α−β}, where κ_m = [X^m], and a column νl enters only through (ρ, β) = (row sums, column sums);
- **composite[r, (ρ, β, ν_p)] = A!B!·ϖ^{−2(A+B)}·c^{m+n}/(m!n!)·κ_m(r−ρ)·S, with S = ⟨u^β Γ^m, u^{ν_p} Γ^n⟩ = Σ_α α!·[Γ^m]_{α−β}·[Γ^n]_{α−ν_p}**, the apolar (Fischer) pairing.

*Proof.* Use functoriality, S_l(z)·S_p(w) = S(zw). Then substitute z_{bc} = x_b u_c in the last layer's exponential. Its coupling factorizes as Σ_{b,c}(x_b u_c)^p(x′_b u′_c) = X(x)·Γ(u), so exp(c·X·Γ) is an exponential in the same intermediate invariant Γ as the previous layer. The α-sum of the composite becomes the pairing J_u. ∎

[K] The closed forms agree with `layer_K` entry by entry for (3,1) and (3,2). They reproduce the T1.18 totals exactly: 0 / 0 / −15 and 84 / 81/2 / −87/2.

**Each composite column has a single (m, n)**, fixed by the degrees of β and ν_p. So:
- the tropical (termwise) value of a column replaces v(S) by the minimal valuation of a term of S;
- **the residual cancellation at a column is exactly v(S) − min_term v**: cancellation inside one apolar pairing of Γ-powers. It never comes from ties between different m, nor from the κ (output) side.

[K] At (3,2): all 366 columns where the termwise minimum lies below the row minimum cancel inside a single pairing; 0 cancel across m.

## 2. Why the minimal terms cancel: Wilson + Kummer [P]

**Lemma W.**
- For 0 ≤ b₀ < p, (b₀ + p·b′)! = (−1)^{b′}·p^{b′}·b′!·b₀!·(1 + O(p)). This holds because (pb′)!/(p^{b′}b′!) ≡ ((p−1)!)^{b′} ≡ (−1)^{b′} (Wilson), and the extra factors pb′ + i, 1 ≤ i ≤ b₀, are ≡ i.
- Consequently every term of S, indexed by a composition (m_c) of m with n_c = m_c + δ_c, has the form
  T(m_c) = ±p^{Σb′_c}·m!·n!·Π b₀_c!·Λ(m_c)·(1 + O(p)),
  with the **same sign and the same prefactor for every m_c**, where Λ(m_c) = Π_c (b′_c!/m_c!)·((β_{g,c} + m_c)!/n_c!) and b_c = β_{τ,c} + p·m_c = b₀_c + p·b′_c.

**Theorem R (residual cancellation criterion).** S has valuation above its smallest terms iff the residues mod p of the minimal-valuation Λ(m_c) sum to 0. ∎

**Special case.** For β = ν_p = 0 we get Λ ≡ 1, so
⟨Γ^m, Γ^m⟩ ≡ C(m+N−1, N−1)·(−1)^m·(m!)²·p^m (mod p^{m+2v(m!)+1}).
A gain occurs iff p ∣ C(m+N−1, N−1), i.e. iff adding m and N−1 in base p carries (Kummer).

[K] The special case holds on 192 cases (p = 3, 5, 7; N ≤ 5; m < 16). The full predictor of Theorem R agrees with the actual gain on **all 11 699 pairings** of ten models (836 of them gain).

**The 43.5 at p = 3, k = 2, explained.** The cancelling pairings are:
- (m,n) = (2,2), β = ν_p = 0: three compositions of m = 2 into N = 2 parts, and C(3,1) = 3 ≡ 0 mod 3. Terms 1440, 144, 1440 each have v = 2, residues 1 + 1 + 1, and S = 3024 has v = 3.
- (1,1) with β = ν_p = (1,2,1,0): Λ-residues 2 + 1 ≡ 0 (S = 216).
- (1,2) / (2,1) with β = (3,0,1,0): residues 2 + 1 ≡ 0 (S = 1512).

Every composite row whose minimal column passes through such a pairing gains 1/2. That accounts for the whole 43.5. **The cancellation is a prime-digit (carry) relation between the multiplicity m and the intermediate rank N**, forced by Wilson's theorem. It is not a Frobenius or antisymmetry identity: the Sym model has no antisymmetry.

## 3. Image–kernel reading [P]

Normalize each kernel by its row (resp. column) minima and reduce modulo the maximal ideal: that is the associated graded at the minimal level. The leading part of a composite column is the leading part of one pairing. By Theorem R it vanishes **iff** the image of the normalized leading K_prev-part lies in the kernel of the normalized leading K_last-row, in the graded module. So "image ⊆ kernel" in gr holds exactly at the pairings where the Λ-sum vanishes mod p. This is a reformulation, not new information. It does say that the inclusion is **forced by digit relations** in this model, not by a structural identity valid for all k.

## 4. Asymptotics at fixed rank: the two gains separated (items 1, 4) [K]

These are actual composite values, computed exactly from the closed forms (not structural bounds):

| model | k | residual per row: max (mean) | tropical gain per row: max (mean) | uniform minimum: actual / tropical / plain |
|---|---|---|---|---|
| p=3, N=2 | 1 | 0 (0) | 1/2 (0.50) | 0 / 0 / −1/2 |
| | 2 | 1/2 (0.26) | 1/2 (0.50) | 1/2 / 0 / −1/2 |
| | 3–7 | ≤ 1/2 | 3/2 | see output (k = 5: 5/2 / 2 / 3/2) |
| | 8 | 3/2 (0.97) | 3/2 (1.34) | 11/2 / 4 / 7/2 |
| | 9 | 3/2 (0.91) | 5/2 (2.50) | 8 / 8 / 11/2 |
| | 10–12 | 1 (0.83 → 0.52) | 5/2 | 8/8/11/2, 17/2/8/13/2, 10/10/15/2 |
| p=5, N=2 | 1–3 | 0 | 3/4 | 0 / 0 / −1/4 |
| | 4 | 1 (0.78) | 3/4 | 1 / 0 / −1/4 |
| p=7, N=2 | 1–3 | 0 | 5/6 | 0 / 0 / −1/6 |
| p=3, N=3 | 4 | 1 (0.60) | 2 | 2 / 2 / 0 |
| p=5, N=3 | 3 | 1 (0.50) | 3/2 | 1 / 0 / −1/2 |

(For p = 3 and k ≥ 3 the partner degree reaches p, so the forward-teeth model is the forward-only partner structure of T1.14.)

- **The residual gain is sporadic.** It appears exactly when the dominant multiplicities produce a base-p carry: for p = 3, N = 2 at k = 2, 3, 5, 6, 8–12, and none at k = 1, 4, 7. For p = 5 it first appears at k = 4 (m + 1 = 5); for p = 7 not before k = 6.
- **Observed size:** at most 3/2 per row up to k = 12. **No boundedness is claimed.** The range is finite, and Theorem R shows the gain is tied to carries, so growth with the number of carries (logarithmic in k) is not excluded.
- **The tropical gain grows in steps at k = p^j** (1/2 → 3/2 at k = 3 → 5/2 at k = 9 for p = 3). This is consistent with logarithmic growth. It is a measurement on actual values, not inferred from the structural bound.
- **The uniform minimum** (what a uniform per-stage bound sees) gains 1/2 to 5/2 over plain in the range. The residual part of that is nonzero only at k = 2, 5, 8, 11 (k ≡ 2 mod 3 for p = 3, N = 2).

## 5. Height 2 and multi-row shapes (item 5) — open [H]

The closed form rests on the rank-one substitution z = x ⊗ u, which is special to one-row weights. For a column of height h the jet runs over h × h minors, and the coupling Γ_e = Σ z^{p^e} z′ is not a polynomial in the Plücker coordinates of the intermediate module, because the Frobenius twist mixes them. A column-wise factorization would need the pairing [β, β′]_e on h-planes, as in the pinned `newDirection`.

Two expectations, neither verified here:
- Lemma W still controls each factorial.
- The counting sums become **signed** (antisymmetry), so leading-term cancellation could be more frequent than in Sym.

**Not done.** Item 5 remains open, and the Sym results above must not be read as representing multi-row shapes.

## 6. Two-layer composite raises lemma (item 6) [P]/[C]

**Lemma (two-layer tropical raise).** Assume the following:
- (C1) a common intermediate basis;
- (C4) constituent class bounds with total b;
- (C5) a common output factor;
- row-dependent per-layer bounds L_r(α) ≥ λ_r(α), R(α) ≥ ϱ(α).

Then v_min(row r of the composite) ≥ min_α (λ_r(α) + ϱ(α)) + b. Where the closed forms of §1 are available, this improves to min over columns of [... + v(S)] (Theorem R).

*Proof:* the non-Archimedean inequality, plus the #61 reorganization identity. ∎

**Necessary conditions, as found:**
- **Gauge.** Every diagonal junction gauge cancels in the tropical bound (T1.18 identity), so gauges add nothing beyond it. Torus gauges gave 0 in every toy.
- **Class sums.** With class-dependent, non-scalar M_x (case C2b), the bound must be taken per class and minimized over x. Cancellation across classes cannot be used.
- **Junctions.** A Hecke junction (the scaled operator p^{A_𝔩}·T_{𝔩,𝔯}) inserts a non-diagonal operator between the layers. The bound becomes a three-term min-plus product, and the pairing structure of §1 is lost unless the Hecke matrix is itself brought into closed form. **Not done.**
- **Multi-layer.** Min-plus products are associative, so tropical bounds compose. But **gains do not simply add**: each junction's residual needs its own pairing analysis. **Accumulation is not established.** [H]

## 7. Against the pinned budget (item 7)

- The pinned chain uses, per stage, one bound **uniform over fillings**, composed in the GaugeLe exponent. So the relevant quantity is the **uniform minimum improvement**, not the row-wise one: 1/2 to 5/2 in the models above, against per-stage pinned budget items of order boxes·γ_p and fN³·log B. **[H]** absorbed, at least in these models. Pinned multi-row weights are not covered (§5).
- **Row-wise** improvements (residual mean 0.26–0.97 per row) matter only if a row-dependent per-stage lemma is introduced. The pin has none.
- **Determinant spectra**: not studied here. The #62 ED figures (ceiling 69, actual 84) are a separate statement and are not connected to these minima.

## 8. Status

| item | status |
|---|---|
| 1. tropical vs residual | separated; tropical grows in steps at k = p^j; residual is sporadic, tied to carries |
| 2. image–kernel in gr | **[P]** equivalent to vanishing of the Wilson–Lucas Λ-sum mod p |
| 3. the 43.5 | **[P]** apolar pairing + Wilson + Kummer; every cancelling pairing identified |
| 4. boundedness | ≤ 3/2 per row up to k = 12 (actual values); **not** claimed bounded |
| 5. height 2 / multi-row | open **[H]** |
| 6. composite raises lemma | **[P]** under (C1)/(C4)/(C5) with row-dependent bounds; necessary conditions listed; Hecke junctions and multi-layer accumulation open |
| 7. pinned budget | uniform gains are small in the models; **[H]** absorbed; no Count statement |
