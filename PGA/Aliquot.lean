import Std
import Std.Tactic

namespace PGA

/-- Algebraic part of the aliquot map, with σ supplied. -/
def aliquotFrom (sigma : Nat → Nat) (n : Nat) : Nat := sigma n - n

theorem amicable_sigma_iff (sigma : Nat → Nat) (a b : Nat)
    (ha : a ≤ sigma a) (hb : b ≤ sigma b) :
    (aliquotFrom sigma a = b ∧ aliquotFrom sigma b = a) ↔
    (sigma a = a+b ∧ sigma b = a+b) := by
  unfold aliquotFrom
  constructor <;> rintro ⟨h₁,h₂⟩ <;> constructor <;> omega

theorem perfect_sigma_iff (sigma : Nat → Nat) (n : Nat) (h : n ≤ sigma n) :
    aliquotFrom sigma n = n ↔ sigma n = 2*n := by
  unfold aliquotFrom
  omega

/-- A pair records power and the geometric block prefix sum. -/
def geometricJoin (x y : Nat × Nat) : Nat × Nat :=
  (x.1*y.1, x.2+x.1*y.2)

theorem geometric_join_assoc (x y z : Nat × Nat) :
    geometricJoin (geometricJoin x y) z = geometricJoin x (geometricJoin y z) := by
  simp [geometricJoin, Nat.mul_assoc, Nat.mul_add, Nat.add_assoc]

theorem geometric_join_left (x : Nat × Nat) : geometricJoin (1,0) x = x := by
  simp [geometricJoin]

theorem geometric_join_right (x : Nat × Nat) : geometricJoin x (1,0) = x := by
  simp [geometricJoin]

/-- Ordinal differences for a path starting at a given valuation. -/
def valuationPathChange (start : Int) : List Int → Int
  | [] => 0
  | next :: rest => next - start + valuationPathChange next rest

theorem valuation_path_telescopes (start finish : Int) (middle : List Int) :
    valuationPathChange start (middle ++ [finish]) = finish - start := by
  induction middle generalizing start with
  | nil => simp [valuationPathChange]
  | cons next rest ih =>
      simp only [List.cons_append, valuationPathChange, ih]
      omega

theorem valuation_cycle_telescopes (start : Int) (middle : List Int) :
    valuationPathChange start (middle ++ [start]) = 0 := by
  rw [valuation_path_telescopes]
  omega

theorem valuation_gain_loss_step (a b c : Int) (h : min a b ≤ c) :
    c - a = (c-min a b) - (a-min a b) ∧ 0 ≤ c-min a b ∧ 0 ≤ a-min a b := by
  constructor
  · omega
  · constructor
    · omega
    · have hmin := Int.min_le_left a b
      omega

/-- Reduced common-core equation, after clearing the core denominator. -/
theorem shifted_product_equation (u v a b : Nat)
    (h : u*(a*b) = v*((a-1)*(b-1)+(a*b-1)))
    (ha : 1 ≤ a) (hb : 1 ≤ b) :
    (2*v-u)*(a*b) = v*(a+b) := by
  have hsub : (a-1)*(b-1)+(a*b-1)+(a+b) = 2*(a*b) := by
    have ea : a-1+1 = a := by omega
    have eb : b-1+1 = b := by omega
    have aeq : (a-1+1)*(b-1+1) = a*b := by rw [ea,eb]
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one] at aeq
    have hpos : 1 ≤ a*b := Nat.mul_pos (by omega) (by omega)
    omega
  have hsum : v*((a-1)*(b-1)+(a*b-1)+(a+b)) = v*(2*(a*b)) := congrArg (v * ·) hsub
  rw [Nat.mul_add, ← h, ← Nat.mul_assoc v 2 (a*b), Nat.mul_comm v 2] at hsum
  rw [Nat.sub_mul]
  omega

end PGA
