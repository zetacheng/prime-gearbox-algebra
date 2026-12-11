import PGA.Digits
import Std.Tactic

namespace PGA

/-- A specified forward map, output and admissible domain. -/
def inInverseFiber {X Y : Type} (feasible : X → Prop) (observe : X → Y)
    (y : Y) (x : X) : Prop := feasible x ∧ observe x = y

theorem inverse_refinement {X Y Z : Type} (feasible : X → Prop)
    (observe : X → Y) (extra : X → Z) (x : X) (y : Y) (z : Z) :
    inInverseFiber feasible (fun q => (observe q, extra q)) (y,z) x ↔
      inInverseFiber feasible observe y x ∧ extra x = z := by
  simp [inInverseFiber, Prod.mk.injEq, and_assoc]

/-- Pair separation is exactly injection on the indicated domain. -/
theorem inverse_pair_separation {X Y : Type} (feasible : X → Prop)
    (observe : X → Y) :
    (∀ y x z, inInverseFiber feasible observe y x →
      inInverseFiber feasible observe y z → x = z) ↔
    (∀ x z, feasible x → feasible z → observe x = observe z → x = z) := by
  constructor
  · intro h x z hx hz hobs
    exact h (observe z) x z ⟨hx,hobs⟩ ⟨hz,rfl⟩
  · intro h _ x z hx hz
    exact h x z hx.1 hz.1 (hx.2.trans hz.2.symm)

/-- Mixed-radix equality for one observation, restricted to a strip. -/
theorem mixed_radix_pair_injective (a b x y base : Nat) (ha : a < base) (hx : x < base)
    (h : a + base*b = x + base*y) : a = x ∧ b = y := by
  have ha' := congrArg (fun n => n % base) h
  simp [Nat.add_mod, Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hx] at ha'
  subst x
  have hb : 0 < base := by omega
  have hprod : base * b = base * y := by omega
  exact ⟨rfl, (Nat.eq_of_mul_eq_mul_left hb hprod)⟩

theorem modular_bounded_recovery (x y m : Nat) (hx : x < m) (hy : y < m)
    (h : x % m = y % m) : x = y := by
  simpa [Nat.mod_eq_of_lt hx, Nat.mod_eq_of_lt hy] using h

theorem resource_slack_excludes (use budget price : Int) (hlt : budget < use)
    (hp : 0 < price) : price * budget < price * use :=
  Int.mul_lt_mul_of_pos_left hlt hp

/-- Telescope one digit of a signed affine row. -/
theorem affine_digit_transition (p place carry next digit target accumulated : Int)
    (h : carry + digit - target = p * next) (hp : accumulated = place * carry) :
    accumulated + place * (digit - target) = (place * p) * next := by
  rw [hp, ← Int.mul_add, ← Int.add_sub_assoc, h, Int.mul_assoc]

/-- Evaluate a supplied ordered basis, padding absent coefficients with zero.
The multiplicative law holds even when the entries are not primes. -/
def evaluatePowerBasis : List Nat → List Nat → Nat
  | [], _ => 1
  | base :: bases, xs =>
      base ^ xs.headD 0 * evaluatePowerBasis bases xs.tail

theorem evaluate_power_basis_nil (bases : List Nat) :
    evaluatePowerBasis bases [] = 1 := by
  induction bases <;> simp [evaluatePowerBasis, *]

theorem evaluate_power_basis_add (bases xs ys : List Nat) :
    evaluatePowerBasis bases (add xs ys) =
      evaluatePowerBasis bases xs * evaluatePowerBasis bases ys := by
  induction bases generalizing xs ys with
  | nil => simp [evaluatePowerBasis]
  | cons b bs ih =>
      cases xs <;> cases ys <;>
        simp [evaluatePowerBasis, evaluate_power_basis_nil, add, ih, Nat.pow_add,
          Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

theorem affine_resource_direction (q q₀ use budget : Int)
    (h : q = q₀ + use) : q ≤ budget ↔ use ≤ budget - q₀ := by omega

end PGA
