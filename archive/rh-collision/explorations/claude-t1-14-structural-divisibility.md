# T1.14 — PGA structural divisibility and the pinned proof interface (Claude, exploratory)

Pinned upstream: leanprover-community/riemann-hypothesis@5b395ff.
Scripts:
- `scripts/claude_t1_14_structural_divisibility.py`
- `scripts/claude_t1_14_partner_support.py`

Both are exact and deterministic. Output: `explorations/claude-t1-14-structural-divisibility-output.txt`. The T1.9–T1.13 scripts they import are carried as copies, identical to the #70 branch.
Labels: **[P]** proved here; **[K]** checked by exact computation; **[H]** hypothesis or reading.

No Count, M3 or RH conclusion is drawn. Count, v50 and the Lean results are unchanged. The #70 dual-lattice / threshold-cost results are kept as they are, for the ColengthDvd work.

**Units.** v(p) = 1. For p inert:
- ρ_p = v(ϖ) = 1/(p²−1);
- γ_p = 1/(p−1) − ρ_p = p/(p²−1);
- v(π_p) = piPrimeValuation = 1;
- I_p° = odd e;
- v(c_ϖπ_p) = 1/(p−1) (pinned `norm_pow_succ_div_mul_piPrimeInt`).

ε = (p−2)/(p−1) = −v(c_ϖ). The prime-digit grading of T1.12 is v(d_q) := q − s_p(q)/(p−1) = −v(c_ϖ^q/q!).

## 1. The pinned proof, step by step

There is no lemma named `norm_jet_schurJet_le` at the pin. The Schur-entry statement is `norm_schurJet_jetSeries_le_of_charges` (Vacuum/Divisibility.lean). It composes `exists_norm_schurJet_le_norm_jet_minorProd` with `norm_jet_minorProd_le_of_charges` (Count.lean). `norm_jet_minorProd_jetSeries_le` is the case with no marked places and zero charges. The core is `norm_jet_minorProd_le_of_isChargeExponent` (Count.lean L583). Its chain, for a filling i′ (one **row** of the Schur matrix):

| # | lemma | valuation inequality | conditions | information lost |
|---|---|---|---|---|
| 0 | `exists_hasNormalForm_jetSeries` | F(ϖz) = W·exp(c_ϖ Σ_{e∈I_p°} Σ_j l_{ej} Γ_e^{p^j}), W and l integral | p non-split, standard data of level 1, c integral | only integrality of W and l is kept |
| 6 | `exists_norm_schurJet_le_norm_jet_minorProd` | v(schurJet i′ i) ≥ v(P_y(∂)F(0)) for some integral y | FitsRanks | entry bounded by the **row** norm: the bound is a row minimum (operator norm on row i′) |
| 1 | `exists_newDirection_dvd` | new directions β = g·y make every non-exempt pairing [β, β′]_e ≡ 0 mod π, with Σ_{τ,h} κ τ h·v(det g τ h) ≤ v(π)·D, D = Σ_{e≤log_p B} Σ_τ deductionTerm | π ∣ p; cost via `colengthDvd_iInf_comap_span` | (a) congruences are charged additively over e and over the two directions; (b) a full unit of v(π) is charged per congruence, although an exponential term of order q needs only v(d_q); (c) charges are made even for directions whose teeth do not fit in degree B |
| 2 | `norm_jet_columnDetProd_subst` | ‖jet_G(columnDetProd)‖ = ‖ϖ‖^B·p^{−m}·Π‖det g‖^κ·‖jet_F(minorProd)‖ | — | none (an identity) |
| 3 | `HasNormalForm.norm_coeff_subst_le_one` | coefficients of G in degree ≤ B are integral | v(c_ϖπ) ≥ 1/(p−1); π ∣ Γ_e(Z) for e ≤ log_p B | the Kummer gain s_p(n)/(p−1) of (c_ϖπ)^n/n! is discarded. For the worst W this step itself is sharp: the ν = μ term W_μ·1 can be a unit |
| 4 | `norm_jet_le_of_isHomogeneous` + `norm_prod_factorial_le` | v(jet) ≥ B/(p−1) − card σ·(⌊log_p B⌋ + 1) | G integral in degree B, Q integral homogeneous | Legendre's exact v(d!) = (\|d\| − Σs_p(d_x))/(p−1) is replaced by its worst case over all card σ variables |
| 5 | `card_directionVar_le`, `mul_sum_deductionTerm_le`, error conversion | card σ ≤ \|Φ\|N³; v(π)·D_{≤log_p B} ≤ γ_pB − predictedDivisibility; ⌊log_p B⌋ ≤ log_p max(B,1) | — | card σ = \|Φ\|·N·N(N−1)/2 replaced by \|Φ\|N³; truncated deduction replaced by the full series |

**Result of the chain.** v_row(i′) ≥ γ_pB − v(π)D − (Legendre error) ≥ predictedDivisibility − |Φ|N³(1 + log_p max(B,1)).

## 2. Normalization, admissibility, Frobenius partner support

- **Same normalization.** The quantity bounded by the pinned theorem, for the worst integral W, is the **row minimum** S0(μ) = min_ν v(ϖ^{−|μ|}·μ!·[z^{μ−ν}]E). It is computed directly; no determinant sums are used (item 5).
  - With n = 1, minorProd = Π_{boxes} y·z_{τ,b} has coefficient 1. The Schur entry of Sym^A additionally carries a multinomial coefficient, so v(Schur entry) = v(multinomial) + (minorProd jet) ≥ S0.
  - The T1.10–T1.13 kernels used Schur entries. That is why their v_min (e.g. 0 at (3; A=3, B=1)) differs from the row minimum of minorProd jets here (−1/2).
- **Rank/weight admissibility vs a full pinned admissible datum** (corrected wording).
  - What is checked [P] is only the **rank/weight predicate** `IsLiftWeight n n′ κ eb e` = FitsRanks ∧ card n < card n′ ∧ e = eb + κ(card n). For Sym^A × Sym^B with n = 1 and n′ = 2 or 3 it holds for every A, B (eb free): all columns have height 1 = card n < n′, and no height lies strictly between card n and card n′.
  - This is **not** a full pinned admissible datum. In the pinned chain the theorem is applied through `mem_raises_predictedDivisibility` → `Data.mem_raises_neg_divisibilityBound` with D : Data P. There:
    - κ = D.columnCount: heights 1, k and k + i(t+1), with multiplicities a, κ₁(τ) − ⌊(k+t+1)/2⌋ and Δ − (t+1);
    - N = n_{j+1} = k + (j+1)(t+1), with k = r + 1 − m, t = 5r, Δ = 2r⁸;
    - Φ = P.Φ s and the partner map is P.partner (−p^e acting on the places of E);
    - φ is standard data of level one, with c = star piMBar.
  - The toy κ (pure Sym, n = 1), its two-place partner map (which needs p² to act trivially on Φ), and its W = 1, l = 1 are none of these. No Parameters/Data instance realizing the toy has been exhibited.
- **Error terms** [K]: |Φ|N³(1 + log_p B) ≈ 36–149 on these models, while card DirectionVar = 4 (n′ = 2) or 18 (n′ = 3).
- **Frobenius partner support — a correction to T1.10–T1.13** [P]+[K].
  - For a two-place swap (pr e τ = τ′ and pr e τ′ = τ for all odd e, which needs p² to act trivially on Φ), Γ_e sums over both places. So the reverse teeth z_{τ′}^{p^{e+j}} z_τ^{p^j} occur.
  - The T1.10 toy exponential (used in T1.11–T1.13) contains only the forward teeth. The reverse teeth fit in degree only when B ≥ p.
  - [K] With them added, the spectra of (p=3, k=1, 2), (5, 1) are unchanged. But (3,3,2×1) changes, Σs 124 → 239/2, and (3,4,2×1) changes, 217 → 205; v_min stays 1 in both.
  - So the k = 3, 4 tables of T1.11–T1.13 describe a **forward-only** model. That model is still a legitimate normal-form instance, for a partner map with τ → τ′ → τ″ and observation degree 0 at τ″. But it is not the two-place swap that the T1.13 predictedDivisibility dictionary assumed. Under the τ → τ′ → τ″ structure the toy value of predictedDivisibility would be Σ_{e odd} B/p^e, not 0.
  - The proved lemmas of those notes are statements about arbitrary matrices and are unaffected. **All T1.14 computations use both directions.**
  - Couplings with p^e + 1 > A + B vanish in degree ≤ A + B (pinned `dvd_coeff_subst_couplingSum`). So e ≥ 3 does not enter these sizes; the script includes e ≥ 3 teeth whenever they fit.

## 3. PGA strengthening of two local steps [P]

**Theorem A (exact Legendre step; any heights).** Let G be integral in degree l, and let Q be integral and homogeneous of degree l. Then
v(Q(∂)G(0)) ≥ min_{d ∈ supp Q} (l − Σ_x s_p(d_x))/(p−1).

For Q = columnDetProd of a filling i′, let c_{τhb} be the number of columns of height h at τ whose filling contains row b. Each column's determinant pairs row b with exactly one direction k, so Σ_k d_{τhkb} = c_{τhb}, and

v(jet_G(columnDetProd)) ≥ (B − Σ_{τ, h<N, b} M_p(c_{τhb}, h))/(p−1),  M_p(c,h) = max_{d_1+…+d_h=c} Σ_k s_p(d_k).

*Proof.* Legendre's formula, monomial by monomial (the proof of `norm_jet_le_of_isHomogeneous`, without the worst-case bound). ∎

**Proposition A′ (general error comparison)** [P]. For every filling and every B ≥ 1,

Σ_{τ, h<N, b} M_p(c_{τhb}, h)/(p−1) ≤ card(DirectionVar)·(⌊log_p B⌋ + 1) ≤ |Φ|·N³·(1 + log_p max(B,1)).

So Theorem A never loses against the pinned error term.

*Proof.*
1. For n ≥ 1, s_p(n) ≤ (p−1)·(number of base-p digits of n) = (p−1)(⌊log_p n⌋ + 1); and s_p(0) = 0.
2. For a composition d_1 + … + d_h = c, each d_k ≤ c, so Σ_k s_p(d_k) ≤ h(p−1)(⌊log_p c⌋ + 1). Hence M_p(c,h)/(p−1) ≤ h(⌊log_p c⌋ + 1) for c ≥ 1, and the term is 0 for c = 0.
3. c_{τhb} ≤ κ τ h ≤ B, so ⌊log_p c⌋ ≤ ⌊log_p B⌋.
4. Summing h over the index set {(τ, h < N, b)}: Σ_{τ,b} Σ_{h<N} h = |Φ|·N·N(N−1)/2 = card(DirectionVar). DirectionVar = (Σ_{h<N} Fin h) × Φ × n′, and N = card n′.
5. The last inequality is the pinned `card_directionVar_le` together with ⌊log_p B⌋ ≤ log_p max(B,1). ∎

The inequality is strict as soon as some (τ, h, b) has c_{τhb} = 0 (for example a height absent from κ), or some composition cannot have every part with all digits equal to p − 1. [K] Spot check: M_p(c,h)/(p−1) ≤ h(⌊log_p c⌋ + 1) for p = 3, 5, c < 200, h ≤ 3. T1.15 gives M_p in closed form. It is row-dependent and depends only on the filling counts c_{τhb}, not on the matrix dimension. For height 1, M_p(c,1) = s_p(c). For height 2, M_p(c,2) is tabulated in the output.

**Theorem B (structural deduction; Sym^A × Sym^B, n = 1, two-place swap).** For every F in normal form, with any integral W and l, and every row μ,

S0(μ) ≥ v(μ!) − ρ_p(A+B) − D_pga,  D_pga = max{v(d_{q_f}) + v(d_{q_r}) : q_f, q_r ∈ ℤ_{≥0}, p·q_f + q_r ≤ A, q_f + p·q_r ≤ B}.

*Proof* (written out as a finite collision sum; every sum below is finite because degrees are bounded by A + B).
1. Write [z^μ]F = ϖ^{−|μ|} Σ_{ν ≤ μ} W_ν [z^{μ−ν}]E.
2. By the Kummer argument of #67, E = E_teeth·E_cross with E_cross integral. This holds for both directions and integral l: Γ_e^{p^j} − Σ_x γ_x^{p^j} ∈ p·(integral), and v((pc)^n/n!) = s_p(n)/(p−1) ≥ 0.
3. A coefficient of E_teeth is Π_teeth (l·c)^{n}/n!, of valuation ≥ −Σ v(d_n).
4. Group the forward teeth by their partner degree q_f = Σ n·p^j, and the reverse teeth by their τ-degree q_r. Two facts give Σ v(d_n) ≤ v(d_{q_f}) + v(d_{q_r}):
   - superadditivity, v(d_{a+b}) ≥ v(d_a) + v(d_b), from s_p(a+b) ≤ s_p(a) + s_p(b);
   - v(d_n) ≤ v(d_{np^j}).
5. Degrees: a forward tooth uses τ-degree ≥ p·(partner degree), and a reverse tooth uses partner degree ≥ p·(τ-degree). So p·q_f + q_r ≤ A and q_f + p·q_r ≤ B.
6. **Coefficient collision sum.** For m = μ − ν,
   [z^m]E = Σ_{m₁+m₂=m} [z^{m₁}]E_teeth·[z^{m₂}]E_cross,
   [z^{m₁}]E_teeth = Σ_{n ∈ N(m₁)} Π_{teeth t} (l_t c_ϖ)^{n_t}/n_t!,
   where N(m₁) is the finite set of tooth-multiplicity vectors n with Σ_t n_t·(exponent of t) = m₁. Different n can give the same monomial m₁ ("collisions"), and the products of commuting exponentials are combined in the commutative ring of power series.
   - Each term of the inner sum has valuation ≥ −Σ_t v(d_{n_t}) ≥ −(v(d_{q_f(n)}) + v(d_{q_r(n)})) ≥ −D_pga, by steps 3–5 (the pair (q_f(n), q_r(n)) is feasible).
   - Each [z^{m₂}]E_cross and each W_ν has valuation ≥ 0.
   - By the non-Archimedean triangle inequality v(Σ x_i) ≥ min v(x_i), applied to the sums over n, over (m₁, m₂) and over ν, every coefficient has v([z^μ]F) ≥ −ρ_p|μ| − D_pga, with |μ| = A + B.
   Collisions can only raise the valuation (by cancellation), never lower it.
7. Multiply by μ! (exactly v(μ!)) and note that the minorProd coefficient is 1 for n = 1. ∎

[K] Equality is attained on some row of every model (§4). So at those rows no cancellation occurs among the colliding terms of minimal valuation.

It is **dimension-free**: n′ does not enter.

**Corollary** [P]. D_pga ≤ min(A/p, B) + min(B/p, A), which is the e = 1 part of the pinned D_trunc. Indeed v(d_q) ≤ q, and the constraints force q_f ≤ min(A/p, B) and q_r ≤ min(B/p, A). The gain D_trunc − D_pga ≥ s_p(q_f)/(p−1) + (fractional parts) + (charges for directions whose teeth do not fit, e.g. B/p when B < p). This is the #67 absorption gain: it does not survive in step 3, because there the worst W makes it sharp, but it does survive in the deduction step.

## 4. Validation on the unbalanced family [K]

All rows of every model satisfy S0 ≥ PGA bound ≥ S1 ≥ S2 ≥ S3 (asserted). Here S1 is the pinned deduction with exact Legendre, S2 the pinned Legendre lemma, and S3 the pinned final statement.

| p, A, B, n′ | worst-row S0 | predicted | D_trunc (pinned) | **D_pga** | rows attaining Theorem B | S3 (pinned final) |
|---|---|---|---|---|---|---|
| 3,3,1,2 | −1/2 | 0 | 4/3 | **1/2** | 2/8 | −36.2 |
| 3,4,1,2 | −5/8 | 1/3 | 4/3 | **1/2** | 4/10 | −39.1 |
| 3,6,1,2 | −3/8 | 1 | 4/3 | **1/2** | 8/14 | −43.3 |
| 3,8,1,2 | 3/8 | 5/3 | 4/3 | **1/2** | 12/18 | −46.3 |
| 3,9,2,2 | −3/8 | 1 | 8/3 | **1** | 12/30 | −49.9 |
| 3,9,3,2 | −1/2 | 0 | 4 | **5/2** | 2/40 | −52.2 |
| 3,12,3,2 | −3/8 | 1 | 4 | **5/2** | 8/52 | −54.4 |
| 5,7,1,2 | −1/3 | 2/5 | 6/5 | **3/4** | 6/16 | −36.3 |
| 5,10,1,2 | −5/24 | 1 | 6/5 | **3/4** | 12/22 | −38.8 |
| 3,6,1,3 | −7/8 | 1 | 4/3 | **1/2** | 30/84 | −148.7 |

(All 16 models are in the output.)

- **Theorem B is attained** (S0 = bound) on some row in every model, so D_pga cannot be lowered within this family.
- The structural deduction is v(d_{q_f}) + v(d_{q_r}). For B < p this is v(d_1) = ε, compared with the pinned 1 + 1/p.
- **Negative result kept (narrowed).** In **all 16** models the worst-row S0 lies **below** predictedDivisibility, by between 1/4 and 15/8. Examples: 3/8 < 5/3 at (3,8,1); −1/2 < 0 in the balanced cases. So at these sizes **some** allowance below predictedDivisibility is necessary. The amount shown necessary is only predicted − S0 ≤ 15/8. Theorem B shows that predicted − (Theorem B bound) suffices on these models. **No claim is made that the pinned allowance |Φ|N³(1 + log_p max(B,1)) ≈ 36–149 is necessary**, or that the error term is load-bearing in its full size.
  - [H] Reading: the γ_pB main term assumes v(μ!) ≈ B/(p−1), but the worst rows have large digit sums. Theorem A replaces this by the exact Σs_p.
  - No statement is made about the asymptotic regime in which Count uses the theorem.

## 5. Heights 2 and gap columns

- **Legendre part:** Theorem A covers all heights, through M_p(c_{τhb}, h).
- **Deduction part:** Theorem B is proved only for height-one columns with n = 1. For height-2 columns and "gap" (low, h ≠ 1) columns, the pinned deductionTerm charges r_σ/p^e and min(B_σ/p^e, B_σ′). A digit-graded replacement would need the coefficient structure of the pairings of h-dimensional direction blocks. It is **open** [H]; no formula is claimed.

## 6. Answers to the six items

| item | status |
|---|---|
| 1. step-by-step dissection | table §1; losses identified at steps 1, 4, 5 (and 6 = row norm) |
| 2. #67 / PGIT / #70 → dimension-free minor-product divisibility | **[P]** Theorem B (Sym family, height 1, n = 1), using #67's E_cross; PGIT's d_ν = ν!c^{−\|ν\|} grading appears as v(d_q); the #70 column-content idea transposes to the row minimum that the pinned theorem actually bounds |
| 3. height 1, 2, gap columns | height 1: Theorems A + B; height 2 / gap: Legendre part only (Theorem A); deduction open |
| 4. unbalanced family checks | normalization (row minimum, v(p) = 1), IsLiftWeight admissible, error terms computed; **partner support:** reverse teeth were missing in T1.10–T1.13, which changes the k = 3, 4 spectra |
| 5. v_min / operator norm first | all comparisons are row minima; no determinant sums |
| 6. strict local strengthening | **[P]** Theorem A (step 4) and Theorem B (step 1, in the family); **[K]** gains D_trunc − D_pga = 5/6, 5/3, 3/2, 9/20; tight. Generalization beyond the family **[H]** |
