import PGA.Resources

namespace PGA

def fiberCondition {n : Nat} (ops : List (Fin n))
    (A M : List ((Fin n → Nat) × Nat)) (q : Fin n → Nat) : Bool :=
  (A.all fun (row, rhs) => decide (total ops (fun j => row j * q j) = rhs)) &&
    (M.all fun (row, rhs) => decide (total ops (fun j => row j * q j) ≤ rhs))

def constrainedFiber {n : Nat} (bound : Nat) (ops : List (Fin n))
    (A M : List ((Fin n → Nat) × Nat)) : List (Fin n → Nat) :=
  (capacityBox bound n).filter (fiberCondition ops A M)

theorem mem_constrainedFiber {n : Nat} (bound : Nat) (ops : List (Fin n))
    (A M : List ((Fin n → Nat) × Nat)) (q : Fin n → Nat) :
    q ∈ constrainedFiber bound ops A M ↔
      (∀ j, q j ≤ bound) ∧ fiberCondition ops A M q = true := by
  rw [constrainedFiber, List.mem_filter, mem_capacityBox]

def maximumScore {Q : Type} (score : Q → Nat) (xs : List Q) : Nat :=
  match xs with
  | [] => 0
  | q :: qs => max (score q) (maximumScore score qs)

theorem score_le_maximum {Q : Type} (score : Q → Nat) (xs : List Q)
    (q : Q) (h : q ∈ xs) : score q ≤ maximumScore score xs := by
  induction xs with
  | nil => simp at h
  | cons x rest ih =>
    change score q ≤ max (score x) (maximumScore score rest)
    rcases List.mem_cons.mp h with rfl | hq
    · exact Nat.le_max_left ..
    · exact Nat.le_trans (ih hq) (Nat.le_max_right ..)

def minimumConfigurations {Q : Type} (score : Q → Nat) (xs : List Q) : List Q :=
  xs.filter (fun q => decide (score q = maximumScore score xs))

theorem mem_minimumConfigurations {Q : Type} (score : Q → Nat) (xs : List Q) (q : Q) :
    q ∈ minimumConfigurations score xs ↔ q ∈ xs ∧
      ∀ r ∈ xs, score r ≤ score q := by
  simp only [minimumConfigurations, List.mem_filter, decide_eq_true_eq]
  constructor
  · rintro ⟨hq, he⟩
    exact ⟨hq, fun r hr => he ▸ score_le_maximum score xs r hr⟩
  · rintro ⟨hq, he⟩
    refine ⟨hq, Nat.le_antisymm (score_le_maximum score xs q hq) ?_⟩
    suffices h : ∀ ys : List Q, (∀ r ∈ ys, score r ≤ score q) →
        maximumScore score ys ≤ score q from h xs he
    intro ys
    induction ys with
    | nil => intro _; exact Nat.zero_le _
    | cons y ys ih =>
      intro hy
      exact Nat.max_le.mpr ⟨hy y (by simp), ih (fun r hr => hy r (by simp [hr]))⟩

theorem prune_preserves_minimum {Q : Type} (score : Q → Nat) (xs : List Q)
    (keep : Q → Bool) (q witness : Q) (hw : witness ∈ xs)
    (h : ∀ r ∈ xs, keep r = false → score r < score witness)
    (hq : q ∈ minimumConfigurations score xs) :
    q ∈ minimumConfigurations score (xs.filter keep) := by
  obtain ⟨hmem, hbest⟩ := (mem_minimumConfigurations score xs q).mp hq
  have hk : keep q = true := by
    cases e : keep q
    · exact False.elim ((Nat.not_lt_of_ge (hbest witness hw)) (h q hmem e))
    · rfl
  apply (mem_minimumConfigurations score (xs.filter keep) q).mpr
  exact ⟨List.mem_filter.mpr ⟨hmem, hk⟩, fun r hr => hbest r (List.mem_filter.mp hr).1⟩

theorem scaled_score_difference {J : Type} (p : Nat) (hp : 1 < p)
    (ops : List J) (q r : J → Nat) :
    (total ops (fun j => primeScore p hp (r j)) : Int) -
      (total ops (fun j => primeScore p hp (q j)) : Int) =
    ((p - 1 : Nat) : Int) * ((total ops r : Int) - (total ops q : Int)) +
      ((total ops (fun j => digitSum p hp (q j)) : Int) -
        (total ops (fun j => digitSum p hp (r j)) : Int)) := by
  have hq := congrArg Int.ofNat (total_score_digit_identity p hp ops q)
  have hr := congrArg Int.ofNat (total_score_digit_identity p hp ops r)
  change ((total ops (fun j => primeScore p hp (q j)) +
    total ops (fun j => digitSum p hp (q j)) : Nat) : Int) =
      (((p - 1) * total ops q : Nat) : Int) at hq
  change ((total ops (fun j => primeScore p hp (r j)) +
    total ops (fun j => digitSum p hp (r j)) : Nat) : Int) =
      (((p - 1) * total ops r : Nat) : Int) at hr
  simp only [Int.natCast_add, Int.natCast_mul] at hq hr
  rw [Int.mul_sub]
  omega

theorem sum_mod_reduce (m : Nat) (xs : List Nat) :
    xs.sum % m = (xs.map (· % m)).sum % m := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.sum_cons, List.map_cons]
    calc
      _ = (x % m + xs.sum % m) % m := Nat.add_mod _ _ _
      _ = (x % m + (xs.map (· % m)).sum % m) % m := by rw [ih]
      _ = _ := by
        simpa only [Nat.mod_mod] using (Nat.add_mod (x % m) (xs.map (· % m)).sum m).symm

theorem orbit_multiple_vanishes (p size residue : Nat) (h : p ∣ size) :
    (size * residue) % p = 0 := by
  obtain ⟨k, hk⟩ := h
  rw [hk, Nat.mul_assoc, Nat.mul_mod_right]

theorem fixed_sum_reduction (p : Nat) (fixed orbitSums : List Nat)
    (h : ∀ x ∈ orbitSums, x % p = 0) :
    (fixed.sum + orbitSums.sum) % p = fixed.sum % p := by
  have hz : orbitSums.sum % p = 0 := by
    induction orbitSums with
    | nil => simp
    | cons x xs ih =>
      simp only [List.sum_cons]
      rw [Nat.add_mod, h x (by simp), ih (fun y hy => h y (by simp [hy]))]
      simp
  rw [Nat.add_mod, hz]
  simp

theorem modular_depth_certificate (p h normalized : Nat) (hzero : normalized % p^h = 0)
    (hnonzero : normalized % p^(h+1) ≠ 0) :
    p^h ∣ normalized ∧ ¬ p^(h+1) ∣ normalized := by
  exact ⟨Nat.dvd_iff_mod_eq_zero.mpr hzero, fun hd => hnonzero (Nat.dvd_iff_mod_eq_zero.mp hd)⟩

end PGA
