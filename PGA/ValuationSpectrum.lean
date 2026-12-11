import PGA.FormalGroupArithmetic
import Std.Tactic

/-!
Band arithmetic and grouped cubic identities. The spectrum and weighted formal-group composition are written results.
-/

namespace PGA

/-- First band: in degrees below 2d, a tuple with one small slot
    cannot have at least d slots when d ≥ 3. -/
theorem first_band_one_small (n slots d : Nat) (hd : 3 ≤ d) (hn : n < 2*d)
    (hslots : (slots-1)*d+1 ≤ n) : slots < d := by
  by_cases h : slots < d
  · exact h
  · exfalso
    have hs : 2 ≤ slots-1 := by omega
    have hm := Nat.mul_le_mul_right d hs
    omega

/-- Exact algebra inside the grouped cubic example. -/
theorem cubic_minimum_layer (x z : Int) :
    z*x - z*(x-x*x) = z*(x*x) := by
  rw [← Int.mul_sub]
  congr 1
  omega

theorem cubic_unit_factor (x y : Int) :
    (y-1)+(x-1)*y = x*y-1 := by
  rw [Int.sub_mul, Int.one_mul]
  omega

theorem cubic_grouped_composition (x y : Int) :
    let z := 2*y*y*(y-1)
    z*x - z*(x-x*x) + 2*x*x*y*y*((x-1)*y)
      = 2*(x*y)*(x*y)*(x*y-1) := by
  dsimp
  rw [cubic_minimum_layer]
  calc
    _ = (2*x*x*y*y)*(y-1) + (2*x*x*y*y)*((x-1)*y) := by
      congr 1 <;> ac_rfl
    _ = (2*x*x*y*y)*((y-1)+(x-1)*y) := by rw [Int.mul_add]
    _ = _ := by rw [cubic_unit_factor]; ac_rfl

/-- For a strict order-preserving change the clipping from an absolute
    precision to known normalized digits is arithmetic. -/
theorem normalized_precision_gap (v h t : Nat) (ht : v ≤ t) (hh : t < v+h) :
    t-v < h := by omega

end PGA
