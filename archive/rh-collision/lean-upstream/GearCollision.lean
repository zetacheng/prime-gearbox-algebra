/-
Prime Gearbox: the collision gear of the original proof, formalized against the pinned upstream
leanprover-community/riemann-hypothesis@5b395ffb49b628e2f373f664a8160f4fbfb7e88c.

See explorations/prime-gearbox-collision-gear.md. Let `p` be inert in `K` (`χ_K(p) = −1`), and let
`o₀ = ord(−p mod q₀)` (`Data.o₀`). The gear `τ ↦ −p^e τ` acts on the infinite places.

* `isCollision_iff_of_inert`: `(τ, e)` is a collision outside `S` exactly when `e` is odd, `o₀ ∣ e`,
  `τ` is an a-place outside `S`, and `−p^e τ ∉ S`. The forward direction is the upstream
  `IsCollision.ne_and_odd_and_dvd`; the converse is new here.
* `exists_isCollision_empty_iff_of_inert`: with nothing removed (`S = ∅`), a collision at `p`
  exists exactly when `o₀` is odd.
* `isCollision_empty_of_inert`: with nothing removed, every odd multiple of `o₀` is a collision at
  every a-place.

No coprimality hypothesis is needed. When `p ∣ q₁`, the upstream convention makes the gear the
identity place and `o₀ = 1`.
-/
import New.UpperBound.Divisibility.JetExponent

namespace LeanUpstream.GearCollision

open New New.Data Finset

variable {P : New.Parameters} (D : Data P) {p : ℕ}

/-- **Collision gear, both directions.** For an inert prime `p`, `(τ, e)` is a collision outside
`S` exactly when `e` is an odd multiple of `o₀ = ord(−p mod q₀)`, `τ` is an a-place outside `S`,
and the gear image `−p^e τ` is not in `S`. -/
theorem isCollision_iff_of_inert (hinert : chiK P.d p = -1) (S : Finset D.Φ) (τ : D.Φ)
    (e : ℕ) :
    D.IsCollision p S τ e ↔
      Odd e ∧ D.o₀ p ∣ e ∧ τ ∈ D.aPlaces \ S ∧ D.placeOfInt (-p ^ e) * τ ∉ S := by
  have hpd : p ≠ P.d := fun h ↦ by rw [h, chiK_self] at hinert; exact absurd hinert (by decide)
  constructor
  · intro h
    obtain ⟨-, he, hdvd⟩ := h.ne_and_odd_and_dvd
    obtain ⟨-, hτ, hτ'⟩ := h
    exact ⟨he, hdvd, hτ, (mem_sdiff.1 hτ').2⟩
  · rintro ⟨he, hdvd, hτ, hτ'⟩
    refine ⟨?_, hτ, ?_⟩
    · rw [mem_positivePartnerExponents, mem_partnerExponents]
      exact ⟨he.pos, Or.inr ⟨hinert, he⟩⟩
    · exact mem_sdiff.2
        ⟨(D.placeOfInt_mul_mem_aPlaces_iff he τ (mem_sdiff.1 hτ).1).2 hdvd, hτ'⟩

/-- The identity place is an a-place. -/
lemma one_mem_aPlaces : (1 : D.Φ) ∈ D.aPlaces := by
  simp [aPlaces]

/-- With nothing removed, every odd multiple of `o₀` is a collision at every a-place. -/
theorem isCollision_empty_of_inert (hinert : chiK P.d p = -1) {τ : D.Φ} (hτ : τ ∈ D.aPlaces)
    {e : ℕ} (he : Odd e) (hdvd : D.o₀ p ∣ e) : D.IsCollision p ∅ τ e :=
  (isCollision_iff_of_inert D hinert ∅ τ e).2 ⟨he, hdvd, by simpa using hτ, by simp⟩

/-- **The gear returns home after an odd number of steps.** With nothing removed, a collision at an
inert prime `p` exists exactly when `o₀ = ord(−p mod q₀)` is odd. -/
theorem exists_isCollision_empty_iff_of_inert (hinert : chiK P.d p = -1) :
    (∃ τ e, D.IsCollision p ∅ τ e) ↔ Odd (D.o₀ p) := by
  constructor
  · rintro ⟨τ, e, h⟩
    obtain ⟨-, he, hdvd⟩ := h.ne_and_odd_and_dvd
    exact he.of_dvd_nat hdvd
  · intro ho
    exact ⟨1, D.o₀ p, isCollision_empty_of_inert D hinert (one_mem_aPlaces D) ho dvd_rfl⟩

end LeanUpstream.GearCollision

#print axioms LeanUpstream.GearCollision.isCollision_iff_of_inert
#print axioms LeanUpstream.GearCollision.isCollision_empty_of_inert
#print axioms LeanUpstream.GearCollision.exists_isCollision_empty_iff_of_inert
