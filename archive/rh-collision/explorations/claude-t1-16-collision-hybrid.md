# T1.16 — Collision ceiling and the s-variable hybrid deduction (Claude, exploratory)

Builds on T1.14 and T1.15 (#71, #72), neither merged. Pinned upstream: 5b395ff.
Script: `scripts/claude_t1_16_collision_hybrid.py` (exact, deterministic). Output: `explorations/claude-t1-16-collision-hybrid-output.txt`.
Labels: **[P]** proved here; **[K]** checked by exact computation; **[H]** hypothesis or reading; **[C]** conditional.

Units: v(p) = 1, p inert, ρ_p = 1/(p²−1).

No Count, M3 or RH conclusion is drawn. Count, v50 and the Lean results are unchanged.

**Short answer.**
1. The joint-resource ("gear sharing") effect lands exactly on the pinned **collisionSum**. A hybrid deduction (pinned rotation plus the PGA joint-degree bound on the height-one s-variables) is proved. It strictly improves the pinned deduction on 7 of 8 toy diagrams and asymptotically recovers a fraction **p^{−o₀}** of the collision charge, i.e. about a/(p^{2o₀}−1) per a-place.
2. **Ceiling.** In the pinned budget, collisions are already absorbed:
   - for non-exceptional p: m·collisionSum ≤ (2/(log b)²)·loss(p) (see §6);
   - for exceptional p: marking (IsFullMark) makes collisionSum = 0.
   So this improvement **cannot change the status of any pinned budget inequality** as the budget is currently organized. It is a valid strengthening of divisibilityBound, not a main-term gain for Count.

## 1. The ceiling: where collisions sit in the pinned proof

From the pin (UpperBound/Size/ShortColumns.lean, UpperBound/Divisibility/JetExponent.lean):
- The places form (ℤ/q₁)^×. The a-places are the classes ≡ 1 mod q₀; each has a long row of a = x·b height-one columns.
- A **collision** is a pair (τ, e), e ∈ I_p, with τ and (−p^e)τ both a-places outside S. This forces e to be an odd multiple of o₀ = ord(−p mod q₀), so collisions exist only if o₀ is odd (`IsCollision.ne_and_odd_and_dvd`).
- collisionSum(S) = Σ_{collisions} a/p^e. Hence collisionSum(∅) = #aPlaces · a · p^{o₀}/(p^{2o₀} − 1) (an exact series, when all those e are in range).
- `le_divisibilityBound` ("only collisions lose"): divisibilityBound p j S ≥ gain/m − collisionSum(S) + v(π_p)·a/x₁·#(aPlaces ∩ S) − f·a·(log b)²/(mp).
- **Non-exceptional p** (`mul_collisionSum_le_loss`): m·collisionSum(∅) ≤ loss(p) = f(log b)²·a/p, times m if p ≡ ±1 mod m. The same proof chain gives the sharper m·collisionSum(∅) ≤ (2/(log b)²)·loss(p) uniformly (§6).
- **Exceptional p** (o₀ odd, o₀ ≤ ⌈log_p m⌉, p ≢ ±1 mod m): the marked route; `IsFullMark.collisionSum_placesInducing_eq_zero` gives collisionSum = 0 on the marked places.

[P] (reading of the pinned statements). Any improvement of the collision charge is bounded above by collisionSum. In the non-exceptional case this is O((log b)^{−2}) of the allowed loss. In the exceptional case the pinned proof avoids collisions altogether by marking. A hybrid that recovers only the fraction p^{−o₀} (§3) does not make marking unnecessary. Whether it could reduce the cost of the marked route is **not assessed** [H].

## 2. Hybrid Theorem H [P]

**Setting.** Run the pinned chain (new directions g, then the chain rule into the s-variables of columnDetProd, then G = F(ϖZ(s))). Change one thing: on a set U of collision edges (σ → pr_e σ between places that both carry height-one columns), **do not** impose the congruences covering the (height 1, height 1) pairings. Cover the pairs (1, h′ ≠ 1) by partner pairing on the low partner columns only, at cost r′ = lowColumns(pr_e σ). That this is a valid choice can be read off the pinned `CongruenceChoice.Covers`: partnerPairing h′ ∧ h = 1.

**Statement.** For every filling and every integral y,

v(P_y(∂)F(0)) ≥ min_{d∈supp columnDetProd} v(d!) − ρ_p·B − D_H,

D_H = min_U [ Σ_{edges ∉ U} min(t/p^e, r′ + t′) + Σ_{edges ∈ U} r′ + D_joint(U) ] + Σ_edges (r/p^e + min(B_σ/p^e, B_σ′)),

where D_joint(U) = max{Σ_{edges∈U} v(d_{q_edge}) : Σ_{out of σ} p^e q + Σ_{into σ} q ≤ t_σ (height-one boxes at σ)}.

*Proof.*
1. Modulo p, Γ_e(Z(s)) = Σ_b Σ_{o,q} [β_o, β′_q]_e s_{o,b}^{p^e} s_{q,b}, with the row b shared, as in the pinned `dvd_subst_coupling_directionSubst`. Every non-exempt pair outside U is ≡ 0 mod π. The (1,1) pairs on edges in U leave teeth u·s_{σ,(1,0),b}^{p^e}·s_{σ′,(1,0),b} with u integral.
2. So Ξ(Z(s)) = Ξ_U + π·(integral) + p·(integral). The p-th-power expansion (a+b)^{p^j} ≡ a^{p^j} + b^{p^j} mod p keeps this form for every Γ_e^{p^j}.
3. Hence E = exp(c_ϖ Ξ_U)·(integral): exp(c_ϖπ·X) and exp(c_ϖp·X) are integral, because v(c_ϖπ) = v(c_ϖp) = 1/(p−1) and v(n!) ≤ (n − s_p(n))/(p−1).
4. The coefficients of exp(c_ϖΞ_U) are collision sums of Π(u·l·c_ϖ)^n/n!. By superadditivity of v(d) and the height-one degree budget of the s-variables (as in Theorem B′), every term has valuation ≥ −D_joint(U). The non-Archimedean inequality covers the collisions, W and the integral factors.
5. Step 4 of the pinned chain is replaced by exact Legendre on columnDetProd (T1.14 Theorem A). The chain-rule factor Π‖det g‖ is bounded by the cost of the congruences actually imposed, which is the first two sums. Truncation at e ≤ log_p B is as in the pinned proof. ∎

Taking U = ∅ recovers the pinned deduction, so D_H ≤ D_trunc always.

[K] **Height-2 toy** (n = 2, n′ = 3, two places swapped, both carrying height-one columns, y = identity, all semistandard fillings). On every filling, S0 ≥ hybrid ≥ pinned + exact Legendre ≥ pinned final (asserted):

| diagram (place 0 \| place 1) | D_trunc | D_H | edges left to PGA | worst S0 | pinned + Thm A | hybrid |
|---|---|---|---|---|---|---|
| 3 h1 \| 1 h1 | 4/3 | 1/2 | both | −1/2 | −11/6 | −1 |
| 3 h1 \| 3 h1 | 2 | 1/2 | both | −3/4 | −11/4 | −5/4 |
| 2 h2 + 3 h1 \| 1 h1 | 2 | 3/2 | 0→1 | −1 | −3 | −5/2 |
| 2 h2 + 3 h1 \| 3 h1 | 8/3 | 13/6 | 0→1 | −5/4 | −47/12 | −41/12 |
| 1 h2 + 3 h1 \| 1 h2 + 3 h1 | 4 | 4 | none | −5/4 | −21/4 | −21/4 |
| 2 h2 + 2 h1 \| 3 h1 | 7/3 | 5/3 | 0→1 | −9/8 | −83/24 | −67/24 |
| 6 h1 \| 3 h1 | 3 | 1 | both | −9/8 | −33/8 | −17/8 |
| p=5: 5 h1 \| 1 h1 | 6/5 | 3/4 | both | −1/4 | −29/20 | −1 |

- The hybrid is strictly better on every filling in 7 of the 8 diagrams.
- **Counterexample kept:** in the symmetric (1 h2 + 3 h1 | 1 h2 + 3 h1) case there is no gain. With r′ = 1 the pinned min(t/p, r′ + t′) = 1 already equals r′, so leaving the (1,1) pairs uncovered saves nothing. The hybrid helps only when r′ < t/p^e.

## 3. The regular a-place orbit (structural) [P]+[K]

Assume a regular orbit: each a-place has one out-edge and one in-edge for every collision e ∈ {o₀, 3o₀, …}, a height-one budget a, and r′ < a/p^e on the edges left uncovered.
- The pinned charge per a-place is a·p^{o₀}/(p^{2o₀}−1).
- The joint charge puts all the resource on e = o₀: about a/(p^{o₀}+1) − O(log a).
- **The saving is → a/(p^{2o₀}−1), i.e. a fraction p^{−o₀} of the collision charge**, minus Σ r′ over the uncovered edges.

[K] Measured fractions of the charge: 0.333 (p = 3, o₀ = 1), 0.037 (p = 3, o₀ = 3), 0.200 (p = 5, o₀ = 1), 0.143 (p = 7, o₀ = 1), at a = 10⁶. Small a carries O(log a)/a corrections.

At pinned sizes, r′ = lowColumns(τ′) ≈ a/x₁ + (2j+3)r⁸ for an a-place τ′ (weight a/x₁; heights k, k + i(t+1)). The data have b > exp(W⁶) ≫ x₁ = ⌊exp W⌋ and r ≈ x⁵. So r′ < a/p^e holds whenever p^e is well below x₁, and the dropped-edge cost r′ ≈ a/x₁ is negligible against a/p^{o₀}. [P] for the inequality r′ ≪ a/p^e under these field sizes, with p^e ≤ x₁/2. The orbit regularity (edge structure of −p^e on the a-places) is assumed, not checked.

## 4. What this means for the "gear sharing" picture

- **Confirmed** [P]: the pinned deduction pays independently per (direction, e). A joint degree budget on the height-one s-variables proves a strictly smaller deduction once the low partner columns are cheap (r′ < t/p^e). The determinant rotation for all other pairs is kept.
- **Size**: a constant fraction p^{−o₀} of the collision term, which is linear in a. It is not a new positive main term.
- **Pinned budget**: collisions are already inside the allowed loss for non-exceptional p, with room of about (log b)², and are removed by marking for exceptional p. So at the level of the pinned Count organization, this ceiling is **already met**. The improvement would matter only if the marked route for exceptional primes were itself the binding cost, which is not assessed [H].
- The Θ(B) gain of T1.15 on A = pB came mostly from the reverse-direction and e ≥ 3 charges in an n = 1 family. At pinned weights those charges are exactly the collision terms analysed here.

## 5. Status

| item | status |
|---|---|
| collision ceiling | **[P]** collisionSum(∅) = #aP·a·p^{o₀}/(p^{2o₀}−1); absorbed by loss(p) (non-exceptional) or removed by marking (exceptional), per the pinned lemmas |
| hybrid deduction | **[P]** Theorem H (rotation for non-collision pairs plus the PGA joint bound on the height-one collision teeth); **[K]** 8 toy diagrams, strict in 7; counterexample kept |
| structural saving | **[P]+[K]** fraction p^{−o₀} of the collision charge on a regular orbit (assumed) |
| Count impact | **none at the current budget organization** (ceiling already met); marked-route cost not assessed **[H]** |


## 6. Review addendum (after ChatGPT's review of #73)

**(1) Is the margin uniform?** [P] Yes, as the ratio m·collisionSum(∅)/loss(p) ≤ 2/(log b)², for every non-exceptional small non-split p. The pinned proof shows this, with (log b)² ≥ 2 only used at the end:
- *p ≡ ±1 mod m.* Every collision has e ≥ 1, so collisionSum ≤ 2fa/p (`collisionSum_le` with o = 1). Here loss = m·f(log b)²·a/p.
- *Otherwise.* Collisions have e ≥ 𝔯 + 1 (p is not exceptional), so collisionSum ≤ 2fa/p^{𝔯+1} ≤ 2fa/(mp), using m ≤ p^𝔯. Here loss = f(log b)²·a/p.

The earlier phrase "margin about (log b)²" should read **(log b)²/2, relative to the bound 2fa/p^o**. The true collisionSum can be smaller still.

**(2) Regular orbit, with all low-column costs.**
- *Regularity* [P]: for an a-place τ and odd e, (−p^e)τ is an a-place iff o₀ ∣ e (`placeOfInt_mul_mem_aPlaces_iff`). Places form a group, so every a-place has exactly one out-edge and one in-edge per collision exponent. The assumption of §3 is therefore a consequence of the pinned lemma. [K] It is also checked in 40 group models in T1.17.
- *Saving per a-place with the low-column cost included* [P]:
  saving = a·p^{o₀}/(p^{2o₀}−1) − min_U [Σ_{e∉U} a/p^e + Σ_{e∈U} r′ + D_joint(U)],
  with r′ = lowColumns(partner). The low-low terms r/p^e + min(B_σ/p^e, B_σ′) are identical in both deductions and cancel.
- With U = {o₀}, the saving is ≈ a/(p^{o₀}(p^{o₀}+1)) − r′ − O(log a). For an a-place partner, the pinned `lowColumns_le` gives r′ ≲ a/x₁ + O(poly(x)). So **the saving is positive only when p^{o₀}(p^{o₀}+1) ≲ x₁**.
- **New counterexample regime:** for o₀ = 1 and p² ≳ x₁, the hybrid saves nothing. The §3 table assumed r′ negligible and is valid only for p^{2o₀} ≪ x₁.

**(3) Does Theorem H's partial CongruenceChoice fit the newDirection lemmas?** [P] (reading of the pin).
- `dvd_sum_pow_mul_newDirection_of_covers` and `norm_rpow_sum_cost_eq_prod_congruenceModulus` are stated for an **arbitrary** choice function c. Only the wrapper `exists_newDirection_dvd` fixes c := the choice from `exists_congruenceChoice_cost_eq_and_covers`.
- The partner-pairing case of `…_of_covers` requires source height h = 1, since it factors β = g τ 1 k 0 · y τ · 0. That is exactly the (1, h′ ≠ 1) use in Theorem H.
- So Theorem H needs a variant of `exists_newDirection_dvd` taking a supplied c and concluding divisibility only for pairs covered by c. The proof is the same. **This variant is not formalized.**
