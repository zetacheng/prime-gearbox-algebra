# T1.15 — PGA carry optimization and asymptotic divisibility (Claude, exploratory)

Builds on T1.14 (#71) and T1.12–T1.13 (#69, #70), none merged. Pinned upstream: 5b395ff.
Script: `scripts/claude_t1_15_carry_asymptotics.py`. It is exact, except for the float logarithms in part D, and deterministic. The T1.9–T1.14 scripts it imports are carried as copies, identical to the #71 branch.
Output: `explorations/claude-t1-15-carry-asymptotics-output.txt`.
Labels: **[P]** proved here; **[K]** checked by exact computation; **[H]** hypothesis or reading; **[C]** conditional (proved mathematics whose use in the pinned chain still needs a formal re-proof).

Units: v(p) = 1. For p inert:
- ρ_p = 1/(p²−1);
- γ_p = p/(p²−1);
- v(d_q) = q − s_p(q)/(p−1).

No Count, M3 or RH conclusion is drawn. Count, v50 and the Lean results are unchanged.

## A. M_p(c,h) as a maximal-carry problem [P]

Recall M_p(c,h) = max_{d_1+…+d_h=c} Σ_k s_p(d_k), from T1.14 Theorem A.

**Lemma A1 (carries).** For any composition, add the h numbers digit by digit. Let κ_i be the carry into position i, with κ_0 = 0, and let S_i = Σ_k d_{k,i} be the column sum of digits at position i. Then S_i + κ_i = c_i + p·κ_{i+1}, and

Σ_k s_p(d_k) = Σ_i S_i = s_p(c) + (p−1)·Σ_i κ_i.

So M_p(c,h) = s_p(c) + (p−1)·K_max(c,h), where K_max is the maximal total carry. (Σκ_i equals v_p of the multinomial c!/Πd_k!, by Kummer.)

**Theorem A2 (closed formula).** Write r_i = c mod p^i. Then

K_max(c,h) = Σ_{i≥1} min(⌊c/p^i⌋, h − ⌈(h + r_i)/p^i⌉).

Each term is ≥ 0, and the terms vanish for p^i > c.

*Proof.*
1. **Upper bound.** κ_i·p^i + r_i = Σ_k (d_k mod p^i). This is ≤ c, and ≤ h(p^i − 1). So κ_i ≤ ⌊(min(c, h(p^i−1)) − r_i)/p^i⌋. That equals min(⌊c/p^i⌋, g_i) with g_i := ⌊(h(p^i−1) − r_i)/p^i⌋ = h − ⌈(h + r_i)/p^i⌉. Also g_i ≥ 0, because r_i ≤ p^i − 1 ≤ h(p^i − 1).
2. **Attainment.** Put T_i = min(c, U_i), where U_i is the largest integer ≤ h(p^i−1) with U_i ≡ c mod p^i. Then T_i = r_i + m_i p^i with m_i = min(⌊c/p^i⌋, g_i). We need column sums S_i = (T_{i+1} − T_i)/p^i ∈ [0, h(p−1)].
   - U_{i+1} ≡ U_i mod p^i, and U_{i+1} > h(p^{i+1}−1) − p^{i+1} ≥ U_i − p^i (this uses h ≥ 1). Hence U_{i+1} ≥ U_i and T_{i+1} ≥ T_i.
   - If T_i = U_i, then T_{i+1} − T_i < h(p^{i+1}−1) − (h(p^i−1) − p^i) = (h(p−1) + 1)p^i. The difference is a multiple of p^i, so it is ≤ h(p−1)p^i.
   - If T_i = c, then T_{i+1} = c as well.
   - T_0 = 0, and T_i = c once h(p^i−1) ≥ c.
   - Every S_i ∈ [0, h(p−1)] splits into h digits ≤ p−1. This gives h numbers with the prescribed carries κ_i = m_i. ∎

**Digit DP.** An equivalent algorithm: keep the carry κ as the state and walk through the digits of c, with transitions S = c_i + p·κ′ − κ ∈ [0, h(p−1)] maximizing Σκ′. It costs O(log_p c · h²) and avoids compositions.

[K] The formula, the DP and brute force over compositions agree on 4880 cases (p = 2, 3, 5, 7; h ≤ 5; c < 300).

**Growth.** K_max(c,h) ≤ (h−1)·⌊log_p c⌋, and also ≤ Σ_i ⌊c/p^i⌋ = v_p(c!). Hence M_p(c,h)/(p−1) ≤ s_p(c)/(p−1) + (h−1)⌊log_p c⌋ ≤ h⌊log_p c⌋ + 1. When n ≥ c, M_p(c, n) = c (all parts equal to 1).

## B. Generalizing Theorem B; determinant antisymmetry

**Theorem B′ (any diagrams, any partner permutation)** [P]. Let F be in normal form, with W and l integral and inert p. Take the edges τ → pr_e τ for e ∈ I_p°. Let deg_σ be the number of boxes at σ below N, and B = Σ deg_σ. Then for every filling and every integral y,

v(P_y(∂)F(0)) ≥ min_{μ∈supp P_y} v(μ!) − ρ_p·B − D_orbit,

D_orbit = max{Σ_edges v(d_{q_edge}) : q ≥ 0 integers, Σ_{edges out of σ} p^e q + Σ_{edges into σ} q ≤ deg_σ for every σ}.

*Proof.* This is the T1.14 proof, run with one forward tooth family z_{τ,x}^{p^{e+j}} z_{pr_e τ,x}^{p^j} per edge. Use the collision sum, the non-Archimedean inequality, E = E_teeth·E_cross (Kummer, #67), superadditivity of v(d), and v(d_n) ≤ v(d_{np^j}). Integrality of y makes every coefficient of P_y integral. ∎

This covers heights ≥ 2, gap (low) columns and the full partner orbit (e ≥ 3 edges and non-involutive pr_e).

[K] **Height-2 toy** (n = 2, n′ = 3, two places swapped, y = identity, all semistandard fillings, 11 diagram cases, two of them with height-2 columns at both places):
- S0 ≥ max(Theorem B′, pinned deduction + exact Legendre) ≥ pinned final, on every filling.
- Theorem B′ beats the pinned deduction on every filling of these cases. For example, (3 height-2 | 3 height-2): D_orbit = 1 vs D_trunc = 6.

**Where determinant antisymmetry limits Theorem B′** [K]+[P]. Theorem B′ uses coefficients only. It charges by boxes (degrees). The pinned `exists_newDirection_dvd` rotates the h directions of a column (g ∈ GL_h) and charges once per column: r/p^e for low columns, and min(B_σ/p^e, B_σ′).
- *Structural table* (place 0: r height-2 columns; place 1: B height-1 columns). The pinned deduction is **smaller** than D_orbit once r is large and B ≈ 2r/p … r. Examples:
  - p = 3, r = 27, B = 18: 16.67 < 17.00;
  - p = 5, r = 90, B = 36: 26.21 < 35.00.
  - For small or large B, D_orbit is smaller.
  - Neither deduction dominates.
- *Large n.* In z-variables a column minor mixes all n input directions. M_p(c, n) = c once n ≥ c, so min v(μ!) can be 0, and the digit deficit of Theorem B′ grows like O(n log c) per (place, row). The pinned proof avoids this by passing to the h directions of each column, the s-variables of Theorem A.
- [H] A hybrid is the natural next step: a **digit-graded newDirection**, i.e. congruences whose cost is v(d_q)-type instead of a full v(π) per congruence, keeping the per-column rotation. This is not done here.

## C. Asymptotic gains

| improvement | growth (fixed N, \|Φ\|, p) | status |
|---|---|---|
| Theorem A vs the pinned Legendre + card step: (a) support (only heights present in κ) | Θ(log B) × (\|Φ\|N³ − \|Φ\|N·Σ_{present h} h) | [P], elementary |
| Theorem A: (b) digit refinement | O(1) per present (τ, h, b) in the worst case; Θ(log B) per term when c_{τhb} = O(1) | [P] (via A2) |
| Theorem B vs the pinned deduction, Sym family on A = pB | D_trunc − D_pga ≥ B/p + s_p(B)/(p−1) (+ e ≥ 3 terms) = Θ(B) | [P] |
| Theorem B bound vs predictedDivisibility, same family | Θ(B): bound = B/(p−1) − s_p(B)/(p−1) − K_max(pB,2) − K_max(B,2) ≥ B/(p−1) − 3⌊log_p B⌋ − 2, while predicted = 0 | [P] (two-place swap) |

[K] On the balanced line A = pB:
- The closed form equals the matrix computation for B ≤ 10 (p = 3) and B ≤ 5 (p = 5).
- The worst-row S0 exceeds the bound on every model computed. S0 grows only slowly at these sizes (−1/2 → 3/2 for p = 3, B = 1…10), because the −O(log B) digit term dominates while B is small.
- The closed form is positive for all B ∈ [14, 214) at p = 3, [19, 219) at p = 5 and [27, 227) at p = 7.
- Large B, p = 3: B = 100 gives 39 (B/(p−1) = 50), and B = 10⁴ gives 4979.

So in this family the pinned predicted term is beaten by Θ(B). The source is the deduction: the pinned proof charges the reverse direction and the e ≥ 3 edges independently, and charges a full unit per tooth instead of v(d_q). This is a statement about this family only.

## D. Pinned column multiplicities, structurally (no matrices)

The pinned κ = Data.columnCount has:
- height 1 with multiplicity a at a-places;
- height k with multiplicity κ₁(τ) − ⌊(k+t+1)/2⌋;
- heights k + i(t+1) with multiplicity Δ − (t+1);

with N = n_{j+1} = k + (j+1)(t+1), k = r+1−m, t = 5r, Δ = 2r⁸.

The Theorem A error is at most Σ_τ Σ_{present h<N} N·(h⌊log_p κ_h⌋ + 1) (by §A). The pinned error is fN³(1 + log_p B).

[K] With placeholders a = weight = r⁸, f = 4, all places a-places (these are **assumptions**, not pinned values), m = r:

| p | r | j | pinned error | Theorem A bound | ratio | pinned error / (γ_p·B) |
|---|---|---|---|---|---|---|
| 3 | 10 | 9 | 1.4e10 | 8.0e7 | 5.6e−3 | 2.1e−2 |
| 3 | 100 | 99 | 2.5e16 | 1.7e13 | 6.7e−4 | 3.4e−7 |
| 3 | 1000 | 999 | 3.6e22 | 2.5e18 | 6.9e−5 | 4.9e−12 |
| 101 | 10 | 0 | 3.0e6 | 8.3e2 | 2.8e−4 | 0.75 |
| 101 | 10 | 9 | 3.8e9 | 1.9e7 | 5.0e−3 | 0.21 |

- **Most of the reduction is the support refinement**: only the heights that actually occur (j + 1 of them) enter, instead of all N(N−1)/2 directions. The "present-heights crude" column in the output shows this. The digit refinement adds at most a factor of about 1.5.
- The pinned error is already lower-order relative to γ_p·B, except when p is large relative to r: 0.75 at p = 101, r = 10, j = 0.
- Theorem B / B′ are **not** evaluated at pinned weights. There n = n_j ≫ 1 (the large-n caveat of §B), the partner structure is P.partner on the actual places, and the pinned deduction exploits determinant rotation. **[H]**

## E. Transfer to the pinned GaugeLe / Count budget

The pinned path, read at the pin:
- `norm_jet_minorProd_le_of_isChargeExponent` (step 4 = `norm_jet_le_of_isHomogeneous`)
- → `norm_jet_minorProd_jetSeries_le` / `_of_charges`
- → `mem_raises_predictedDivisibility` (ThetaLiftGauge.lean)
- → `Data.mem_raises_neg_divisibilityBound`, and with marked places `IsMarked.ω_ofSplitPlaces_mem_raises`, through `divisibilityBound p j ev` (JetExponent.lean)
- → `liftLoss Λ j = 𝔯·Σ lowColumns − divisibilityBound(placesInducing Λ)`
- → `IsWeakChainDatum.gaugeLe_scaledHeckeOperator_pow`: GaugeLe 1 (p^{Σ_j (#Λ·transferExponent + liftLoss Λ j)}).

Statements:
- **[P]** Theorem A is a valid strengthening of step 4 for every filling, with or without charges. Charges and marking enter steps 1–2, not step 4, and B and the columnDetProd are those of κ itself. Its error never exceeds the pinned one (T1.14 Proposition A′).
- **[C]** *If* the Lean chain is re-proved with the exact-Legendre step, then divisibilityBound p j ev may be replaced by divisibilityBound + Δ_j. Here Δ_j := fN³(1 + log_p max(B,1)) − Err_A(j) ≥ 0, with Err_A the worst-filling Theorem A error at stage j. Every liftLoss Λ j then decreases by Δ_j, and the GaugeLe exponent decreases by Σ_{j<m} Δ_j. This re-proof has **not** been done.
- **[H]** Whether this changes any Count inequality is **not assessed**. In `le_divisibilityBound` the error term is lower-order relative to the gain except at large p (§D). A smaller error relaxes the budget by Σ_j Δ_j, but no claim about the final margin is made.
- Theorem B is restricted to its family (n = 1, Sym, two-place partner). Theorem B′ is general but is not shown to beat the pinned deduction at pinned weights. **No transfer of B/B′ is claimed.**

## Answers to the five items

| item | status |
|---|---|
| A. M_p as maximal carry | **[P]** M_p = s_p(c) + (p−1)K_max; closed formula A2 (proved); digit DP; verified 4880 cases |
| B. height 2 / gap / full orbit, antisymmetry | **[P]** Theorem B′ for any diagram and any partner permutation; **[K]** height-2 toy; antisymmetry: the pinned per-column rotation beats the per-box coefficient deduction in a range (table), and large n hurts B′; hybrid **[H]** |
| C. asymptotic growth | Theorem A: Θ(log B) (support) + O(1)/Θ(log) (digits); Theorem B on the Sym family: Θ(B) over both the pinned deduction and predictedDivisibility **[P]** |
| D. pinned multiplicities | structural estimate with stated placeholders; the reduction is mostly support; the error is lower-order except at large p |
| E. GaugeLe / Count | path traced; Theorem A transfer **[C]** (needs a formal re-proof); Count impact not assessed; no transfer for B/B′ |
