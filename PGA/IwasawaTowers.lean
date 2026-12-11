import PGA.SelmerObservations

/-!
Tower bookkeeping and integer/list estimates. tower_separates_if_some_level assumes a separating level in h. Theorem III, the Iwasawa length law, and the measure window theorems are written, without formalized Iwasawa invariants, control, or Lambda modules.
-/

namespace PGA

def towerCompatible {A : Nat → Type}
    (down : (n : Nat) → A (n+1) → A n) (thread : (n : Nat) → A n) : Prop :=
  ∀ n, down n (thread (n+1)) = thread n

theorem tower_observation_compatible {A B : Nat → Type}
    (downA : (n : Nat) → A (n+1) → A n) (downB : (n : Nat) → B (n+1) → B n)
    (obs : (n : Nat) → A n → B n)
    (h : ∀ n x, obs n (downA n x) = downB n (obs (n+1) x))
    (a : (n : Nat) → A n) (ha : towerCompatible downA a) :
    towerCompatible downB (fun n => obs n (a n)) := by
  intro n
  rw [← h, ha n]

def towerObservationDown {A B : Nat → Type}
    (down : (n : Nat) → A (n+1) → A n) (obs : (n : Nat) → A n → B n)
    (n : Nat) (h : ∀ x y, obs (n+1) x = obs (n+1) y →
      obs n (down n x) = obs n (down n y)) :
    Quot (fun x y => obs (n+1) x = obs (n+1) y) →
      Quot (fun x y => obs n x = obs n y) :=
  Quot.lift (fun x => Quot.mk _ (down n x)) (fun x y eq => Quot.sound (h x y eq))

theorem tower_observation_down_agrees {A B : Nat → Type}
    (down : (n : Nat) → A (n+1) → A n) (obs : (n : Nat) → A n → B n)
    (n : Nat) (h : ∀ x y, obs (n+1) x = obs (n+1) y →
      obs n (down n x) = obs n (down n y)) (x : A (n+1)) :
    towerObservationDown down obs n h (Quot.mk _ x) = Quot.mk _ (down n x) := rfl

theorem tower_separates_if_some_level {X : Type} {Y : Nat → Type}
    (obs : (n : Nat) → X → Y n) (a b : X)
    (h : ∀ x y : X, x ≠ y → ∃ n, obs n x ≠ obs n y)
    (hs : ∀ n, obs n a = obs n b) : a = b := by
  by_cases eq : a = b
  · exact eq
  · obtain ⟨n, hn⟩ := h a b eq
    exact False.elim (hn (hs n))

theorem tower_weight_cutoff (q e k j v : Nat) (hj : j < q)
    (h : q + (k-1)*e ≤ j+v*e) (hk : 0 < k) :
    k ≤ v := by
  by_cases hkv : k ≤ v
  · exact hkv
  · have hv : v ≤ k-1 := by omega
    have hmul := Nat.mul_le_mul_right e hv
    omega

theorem tower_moment_last_weight (q e k : Nat) (hq : 0 < q) :
    q-1 + (k-1)*e + 1 = q + (k-1)*e := by omega

theorem tower_pivot_slope (a b m : Int) (hm : 0 < m)
    (h : a*m = b*m) : a=b :=
  Int.eq_of_mul_eq_mul_right (by omega : m ≠ 0) h

theorem tower_len_difference (s u v : Nat) :
    (s + (u+v)) - (s+u) = v := by omega

def torsionLength (exponents : List Nat) (level : Nat) : Nat :=
  (exponents.map (fun e => min e level)).sum

theorem torsion_length_step (exponents : List Nat) (n : Nat) :
    torsionLength exponents (n+1) =
      torsionLength exponents n + (exponents.filter (fun e => n < e)).length := by
  induction exponents with
  | nil => rfl
  | cons e es ih =>
    by_cases h : n < e
    · have h₁ : n+1 ≤ e := by omega
      have h₂ : n ≤ e := by omega
      simp [torsionLength, h, Nat.min_eq_right h₁, Nat.min_eq_right h₂] at ih ⊢
      omega
    · have h₁ : e ≤ n+1 := by omega
      have h₂ : e ≤ n := by omega
      simp [torsionLength, h, Nat.min_eq_left h₁, Nat.min_eq_left h₂] at ih ⊢
      omega

end PGA
