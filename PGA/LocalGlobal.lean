import PGA.Inverse
import Std.Tactic

/-!
Functional observation and integer divisibility lemmas. In combined_observations_separate the hypothesis h supplies positivity, joint jet/torsion divisibility and the degree bound. No elliptic torsion, jet, order gluing or descent model is represented.
-/

namespace PGA

/-- Indexed observations retain exactly the data in their separate components. -/
def localObservation {X V : Type} {Y : V → Type}
    (o : (v : V) → X → Y v) (x : X) : (v : V) → Y v := fun v => o v x

theorem local_observation_fiber {X V : Type} {Y : V → Type}
    (o : (v : V) → X → Y v) (x : X) (y : (v : V) → Y v) :
    localObservation o x = y ↔ ∀ v, o v x = y v := by
  constructor
  · intro h v
    exact congrFun h v
  · exact funext

theorem bounded_rational_cross_product (a b c d A B m : Int)
    (h₁ : -A ≤ a ∧ a ≤ A ∧ -A ≤ c ∧ c ≤ A)
    (h₂ : 0 < b ∧ b ≤ B ∧ 0 < d ∧ d ≤ B)
    (hm : 2*A*B < m) (hmod : m ∣ a*d-c*b) : a*d = c*b := by
  have hd : a*d ≤ A*B := calc
    a*d ≤ A*d := Int.mul_le_mul_of_nonneg_right h₁.2.1 (by omega)
    _ ≤ A*B := Int.mul_le_mul_of_nonneg_left h₂.2.2.2 (by omega)
  have hdl : -(A*B) ≤ a*d := by
    have h := Int.mul_le_mul_of_nonneg_right h₁.1 (by omega : 0 ≤ d)
    have h' := Int.mul_le_mul_of_nonneg_left h₂.2.2.2 (by omega : 0 ≤ A)
    rw [Int.neg_mul] at h
    omega
  have hc : c*b ≤ A*B := calc
    c*b ≤ A*b := Int.mul_le_mul_of_nonneg_right h₁.2.2.2 (by omega)
    _ ≤ A*B := Int.mul_le_mul_of_nonneg_left h₂.2.1 (by omega)
  have hcl : -(A*B) ≤ c*b := by
    have h := Int.mul_le_mul_of_nonneg_right h₁.2.2.1 (by omega : 0 ≤ b)
    have h' := Int.mul_le_mul_of_nonneg_left h₂.2.1 (by omega : 0 ≤ A)
    rw [Int.neg_mul] at h
    omega
  rw [Int.mul_assoc] at hm
  have hpos : 0 < m := by
    have hh := Int.mul_nonneg (by omega : 0 ≤ A) (by omega : 0 ≤ B)
    omega
  obtain ⟨q,hq⟩ := hmod
  rcases Int.lt_trichotomy q 0 with hneg|heq|hpositive
  · have h := Int.mul_le_mul_of_nonneg_left (show q ≤ -1 by omega) (by omega : 0 ≤ m)
    rw [Int.mul_neg, Int.mul_one] at h
    omega
  · simp [heq] at hq
    omega
  · have h := Int.mul_le_mul_of_nonneg_left (show 1 ≤ q by omega) (by omega : 0 ≤ m)
    rw [Int.mul_one] at h
    omega

/-- Arithmetic implication only; geometry supplies positive degree and divisibility. -/
theorem bounded_jet_budget (degree torsion nextPower D : Nat)
    (hpos : 0 < degree) (hdiv : torsion*torsion*nextPower ∣ degree)
    (hbound : degree ≤ 4*D) : torsion*torsion*nextPower ≤ 4*D :=
  Nat.le_trans (Nat.le_of_dvd hpos hdiv) hbound

theorem combined_observations_separate {X : Type} (a b : X) (degree torsion nextPower D : Nat)
    (h : a ≠ b → 0 < degree ∧ torsion*torsion*nextPower ∣ degree ∧ degree ≤ 4*D)
    (strict : 4*D < torsion*torsion*nextPower) : a = b := by
  by_cases eq : a = b
  · exact eq
  · have conflict := bounded_jet_budget degree torsion nextPower D
      (h eq).1 (h eq).2.1 (h eq).2.2
    omega

theorem positive_height_divisor (n cost : Nat) (hn : 0 < n) (h : cost ∣ n) :
    cost ≤ n := Nat.le_of_dvd hn h

end PGA
