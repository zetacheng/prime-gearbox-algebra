# T1.17 — Partial marking and the joint arithmetic budget (Claude, exploratory)

Builds on T1.16 (#73), not merged. Pinned upstream: 5b395ff.
Script: `scripts/claude_t1_17_partial_marking.py` (exact, deterministic). Output: `explorations/claude-t1-17-partial-marking-output.txt`.
Labels: **[P]** proved here; **[K]** checked; **[H]** hypothesis; **[S]** proved given the stated size inequalities, which follow from the admissible-data definitions but are not Lean-checked.

No Count, M3 or RH conclusion is drawn. Count, v50 and the Lean results are unchanged.

**Short answer.** For every exceptional prime, leaving a conjugate pair of a-place primes unmarked costs more than marking it, by a large factor. This holds even when the remaining collisions are charged with the hybrid deduction of T1.16 [S]. So the cheapest marked set is a full mark, and **partial marking cannot improve the pinned budget**. By the criterion set for this round, the collision direction should be closed.

## 1. One budget, not two [P] (reading of the pin)

For a marked set Λ at an exceptional p, with S = placesInducing Λ, the pinned GaugeLe exponent (`IsWeakChainDatum.gaugeLe_scaledHeckeOperator_pow`) is Σ_{j<m} (#Λ·ν_p + liftLoss Λ j), where:
- ν_p = transferExponent = 𝔯f(n_m + 𝔯);
- liftLoss Λ j = 𝔯·Σ_{σ∈S} lowColumns j σ − divisibilityBound p j S.

The marking costs (#Λ·ν_p and 𝔯·lowColumns) and the collision charge (inside divisibilityBound(S), through `le_divisibilityBound`) therefore sit in **the same exponent**. ColengthDvd is not a separate budget. It is the tool behind `exists_newDirection_dvd`'s determinant bound, i.e. the deduction inside divisibilityBound, in the same valuation units. The hecke scaling exponents p^{A_𝔩} appear with opposite signs and cancel.

So L_total(Λ) := #Λ·ν_p + 𝔯Σ_S lowColumns − DB(S) is a well-defined per-stage quantity. Here DB is any proved lower bound for the divisibility (pinned, or the T1.16 hybrid). Minimizing it over marked Λ is a legitimate question.

## 2. The marking structure [P] + [K]

From the pin:
- An infinite place induces a prime above p. Two places induce the same or conjugate primes iff they differ by a power of the place of −p (`inducedPlace_eq_or_star_iff`). Odd powers give the conjugate (`inducedPlace_neg_pow_mul_of_odd`).
- A marked set never contains both l and l̄ (`IsMarked.star_notMem`). A full mark contains one prime from each conjugate pair met by a-places (`IsFullMark`).

Consequences:
1. A collision edge (τ, (−p^e)τ) has e odd, so it **always joins a place inducing l to one inducing l̄**.
2. A full mark is therefore a vertex cover of the collision graph, and it kills every collision (`IsFullMark.collisionSum_placesInducing_eq_zero`).
3. Removing any prime from a full mark leaves a collision: the a-places of that pair have edges (o₀ ∣ e has odd solutions, e = o₀), and both endpoints become unmarked.
4. Every a-place has exactly one out-edge and one in-edge per collision exponent (`placeOfInt_mul_mem_aPlaces_iff`, group translation).

[K] Model check: 40 group models (ℤ/q₁)^× with q₀ ∈ {7, 9, 13, 19, 31}, q₁ = q₀·2^s, and primes p with ord(−p mod q₁) even and o₀ odd (o₀ ∈ {1, 3, 9, 15}). In every model, statements 1–4 hold and every proper sub-mark of a full mark leaves collisions. (The model encodes only the group structure, not inertness or exceptionality.)

So partial marking means leaving some conjugate pairs unmarked, and their collisions then remain.

## 3. Theorem PM: marking dominates [S]

Fix an exceptional p < x₁ and a conjugate pair {l, l̄} met by a-places, not met by Λ. Compare, per stage, Λ ∪ {l} with Λ.

- **Cost of marking l** (upper bound): ν_p + 𝔯·Σ_{σ inducing l} lowColumns j σ − (a/x₁)·#(aPlaces inducing l). The last term is the v(π_p)·a/x₁ compensation in `le_divisibilityBound`.
  - Places inducing a marked prime are not b-places, so their weight is a/x₁ (`IsMarked.cast_weight_eq`). The pinned `lowColumns_le` then gives lowColumns ≤ a/x₁ + P(x), with P(x) = O(halfGap + j·gap) = O(x⁴¹) a polynomial in x.
  - In a ⟨−p⟩-orbit the a-places are every o₀-th place, and half of the orbit induces l. So, per a-place of the pair, the cost is ≤ (o₀/2)·(𝔯·a/x₁ + 𝔯·P(x)) − a/(2x₁) + (ν_p share).
- **Charge removed** (lower bound, best of pinned and hybrid): every a-place of the pair carries out-edges at e = o₀, 3o₀, …. The best proved charge on them is ≥ min(pinned a·p^{o₀}/(p^{2o₀}−1), hybrid D_joint) ≥ a/(p^{o₀}+1) − c·log a per a-place. The bound on D_joint comes from evaluating it at the feasible point q = ⌊a/(p^{o₀}+1)⌋.
- **Size inequalities** (from the admissible data: m ≈ √x, r ≈ x⁵, x₁ = ⌊exp W⌋ with W = x^{ε/6}, b > exp(W⁶), a = x·b):
  - (S1) 𝔯·o₀·(p^{o₀}+1) < x₁/4 when p ≤ m. Indeed o₀ ≤ 𝔯 and p^{o₀} < p·m (since m > p^{𝔯−1}), so the left side is ≤ 𝔯²pm ≤ (log₂ m + 1)²m² ≪ exp(x^{ε/6}).
  - (S1′) When p > m: 𝔯 = o₀ = 1, every orbit place is an a-place, and the 𝔯·a/x₁ charge is cancelled exactly by the a/x₁ compensation.
  - (S2) 𝔯·P(x) + ν_p ≪ a/(p^{o₀}+1). Indeed p^{o₀}+1 ≤ pm < x₁m, so a/(p^{o₀}+1) > x·b/(x₁m) ≥ x·exp(W⁶ − W)/m, which dwarfs any polynomial in x.
- **Conclusion.** Under (S1)/(S1′) and (S2), cost(mark l) < charge removed, for every such pair and every Λ. Hence every marked set that is not full is strictly beaten by adding a missing prime. The minimum of L_total over marked Λ is attained only at full marks, and the hybrid's p^{−o₀} reduction of the collision charge does not change this. ∎

[K] Illustration at mild sizes (x₁ ≤ 10⁹, a ≤ 10²⁰; the pinned sizes are far more extreme): the ratio of marking cost to collision charge is 10⁻⁴ to 10⁻¹² in every case.

**What is not covered.** Theorem PM compares proved bounds inside the pinned budget organization. It does not exclude a different proof architecture, e.g. one that does not route exceptional primes through Hecke transfer at all. That would be a new design, not a re-weighting of this budget. [H]

## 4. Verdict on the collision direction

- **Mathematics that stands:** T1.14 Theorem A (exact Legendre; transfer conditional on a formal re-proof, T1.15 §E), T1.15 Theorem B′, T1.16 Theorem H. These are valid strengthenings of local inequalities.
- **Budget:**
  - non-exceptional p: collisions ≤ (2/(log b)²)·loss already;
  - exceptional p: full marking is strictly optimal, even against the hybrid [S].
  - **No improvement of the pinned Count budget comes from collisions or partial marking.**
- **Recommendation (as agreed):** close the collision direction and return to joint divisibility of the cross-layer kernels (T1.7–T1.11 line), where the losses are not already absorbed.

| item | status |
|---|---|
| single budget | **[P]** marking costs and collisions are in the same GaugeLe exponent; ColengthDvd is internal to divisibilityBound |
| marking structure | **[P]** collision edges join l and l̄; full mark = vertex cover, minimal; **[K]** 40 models |
| partial marking | **[S]** Theorem PM: marking a missing pair always lowers L_total, even with the hybrid charge |
| Count impact | none from this direction; a different architecture is not excluded **[H]** |
