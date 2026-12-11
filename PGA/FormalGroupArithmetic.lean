import PGA.Digits
import Std.Tactic

/-!
Scalar action interface and combinatorial degree bounds. The formal group, elliptic model and geometric coefficient laws are written mathematics.
-/

namespace PGA

/-- Carry and scalar interpretation agree for any action indexed by the natural value. -/
theorem normalized_scalar_action {Point : Type} (act : Nat → Point → Point)
    (p : Nat) (hp : 1 < p) (digits : List Nat) (x : Point) :
    act (weight p (normalize p hp digits)) x = act (weight p digits) x := by
  rw [reaches_weight (reaches_normalize p hp digits)]

/-- This finite combinatorial estimate is used for one term of a composed jet:
    big slots have degree at least d and small slots degree at least one. -/
theorem jet_degree_budget (d slots small n : Nat) (hsmall : small ≤ slots)
    (hdegree : (slots - small) * d + small ≤ n) (hd : 1 ≤ d) :
    slots ≤ n := by
  have h := Nat.mul_le_mul_left (slots - small) hd
  rw [Nat.mul_one] at h
  omega

/-- A no-small-slot term at degree d*r can use at most r factors. -/
theorem jet_no_small_slots (d slots r : Nat) (hd : 0 < d)
    (hdegree : slots * d ≤ r * d) : slots ≤ r := by
  exact Nat.le_of_mul_le_mul_right hdegree hd

/-- At a breakpoint a tuple with at most one small slot and as many
    slots as the target degree cannot contribute, for d>1. -/
theorem jet_one_small_slot_strict (d n : Nat) (hd : 1 < d) (hn : 1 < n) :
    n < (n - 1) * d + 1 := by
  have h := Nat.mul_le_mul_left (n - 1) (show 2 ≤ d by omega)
  omega

/-- Two or more small slots improve the minimum term bound by one. -/
theorem jet_two_small_slots (outer floor target small : Nat)
    (hfloor : floor ≤ target) (hsmall : 2 ≤ small) :
    outer + 1 - target + 1 ≤ outer - floor + small := by
  omega

end PGA
