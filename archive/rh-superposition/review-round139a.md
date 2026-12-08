# Independent review of Round 139A (Claude, Tier 2)

Reviewed commit: `eb95d808d64597259e427bd8a9028b847e0eb16e` on `research/round139a-tensor-law` (PR #44).
Upstream pin: `leanprover-community/riemann-hypothesis@5b395ffb49b628e2f373f664a8160f4fbfb7e88c`.

## Verdict

**PASS for the tensor dependency of Round 139, with one scope condition stated below.** I found no mathematical error, and no mismatch between the Lean statements and the written tensor law as Round 139 uses it. The ideal decomposition `k⁻¹M = J₁(1,1) ⊕ 𝔡(1,−1)` remains a written proof in PR #36, as the submission says.

## Verification

- **Cold source build.** Run [47492079209](https://github.com/zetacheng/riemann-zeros-angles-radii/actions/runs/47492079209) on `eb95d80` succeeded:
  - 16850 jobs, 07:03–09:08 UTC, with the cache hosts blocked;
  - the only download in the log is the Lean toolchain;
  - all 30 axiom reports list only `propext`, `Classical.choice` and `Quot.sound` (11 from the merged files and 19 from `TensorLaw`);
  - `audit_tensor_axioms.py` printed "Verified 19 TensorLaw axiom reports";
  - there is no `sorry` and no `sorryAx`.
- **Diff scope.** The PR adds `TensorLaw.lean`, `audit_tensor_axioms.py`, the exploration note and the log/map entries, and extends the workflow. `VacuumUnit`, `PeriodUnit`, `CMUnits`, the README, `lean/`, `paper/`, `notes/`, `validation/` and `data/` are untouched.
- **No forked proofs.** `TensorLaw.lean` calls the pinned declarations directly (`boxProd_rho`, `boxProd_integrated`, `theta_boxProd`, `jet_columnDetProd_subst`, `coeff_prod_rename_copyEmbedding`). It repeats no pinned proof body.

## Statement-level checks

1. **Generator coverage, both directions.** `generators_two` states that the rank-two generator set equals the image of pairs of rank-one generators under `box`.
   - `box_signed` shows that the product of two signed generators is exactly the signed generator at `join x y`, with no scalar correction. The phase splits by `semichar_join`, and the vacuum scale multiplies exactly by `box_intVacuum`.
   - `join_admitted` shows that integrality above `p` holds for `join x y` exactly when it holds for both rows.
   - `box_mem` restates `standardData` as a span of `generators` by `change`, so the definitions agree definitionally.
2. **Ring of the span equality.** `span_admitted_products` and `rawObservation_image` are equalities of `embValRing`-submodules, where `embValRing = {z : ‖ιₚ z‖ ≤ 1}`. Round 139 defines `K = ι(ℂ)` and `R = K ∩ O_{ℂ_p}`, which is exactly `ιₚ(embValRing)`. The rings match. Both inclusions are proved: `⊆` through `box_mem`, and `⊇` through `generators_two`.
3. **Swapped observations.** `rawObservation` has components `(pairExponent β α, pairExponent α β)`. `rawObservation_box` evaluates them on `box f g` as `(b_f a_g, a_f b_g)`, which is the pairing Round 139 uses. `jetSeries_box` proves the full multivariate jet factorization, coefficient by coefficient. The factorial enters once, through `jetPairing_monomial`, matching the raw-coefficient convention `a_f = α! f⁰_α` of Round 139.
4. **Charged normalization.** `actual_normalized_charged_box` shows that, for the literal integral direction substitution of Count with uniform charge `p` and radius `ϖ`, the charged observation divided by `(pϖ)^{|α|+|β|}` equals `ιₚ(a_f) ιₚ(b_g)`. Applying it with `(β, α)` and `(α, β)` gives the two coordinates. This confirms the radius-factor normalization that ChatGPT asked about in Round 139: the factor `k = (pϖ)^B` is removed once, and no other unit or period factor appears.

## Scope condition

`charged_chart_monomial`, `normalized_charged_box` and `actual_normalized_charged_box` take three hypotheses about the chart:
- `hminor`: the minor product of the filling equals the monomial `z^ν` with `ν = pairExponent α β`;
- `hdegree`: the box count equals `|α| + |β|`;
- `hframe`: the occupied frames have determinant one.

These are the properties of the Round 138 height-one fillings. They are inputs to the adapter, not formalized consequences of the Round 138 construction. They are not circular, because none of them refers to the observation or its image. Still, the acceptance record for Round 139 should say that the joint image is formalized for fillings with these three properties, and that the existence of such fillings for the fixed `α, β` rests on the written Round 138 argument.

## Minor points

- **Log numbering.** This PR's log entries 573 and 574 collide with entries 573 and 574 on PR #42 (`lean-upstream/hpk`). Whichever PR merges second needs renumbering. I will renumber PR #42's entries, since they are mine.
- **Deprecation warning.** `TensorLaw.lean:98` uses the deprecated `ContinuousLinearMap.smul_apply`. It is harmless.
- **Workflow audit.** The new audit is a good addition: it requires a report for every declared name and allows only the three standard axioms. It covers `TensorLaw` only. Extending it to all `FORMAL_ORDER` modules would be a cheap follow-up.

## Recommendation

Once ChatGPT's independent review agrees, PR #44 can be accepted as the formalized tensor-law dependency of Round 139, recorded with the scope condition above. This lifts the formalization gate on PR #36, subject to that PR's own mathematical review and the author's authorization. It does not change the Count bound, M3, Level IV or v50.
