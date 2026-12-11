import PGA.QuotientDynamics
import PGA.LocalGlobal

/-!
Abstract set and function interfaces plus finite numeral spot checks. No Selmer group, Cassels–Tate pairing, Reichardt–Lind curve, or Sha is defined. Difference compatibility, adjacent stability and pairing compatibility are supplied where used.
-/

namespace PGA

def jointKill {V I Y : Type} (observe : I → V → Y) (zero : Y) (x : V) : Prop :=
  ∀ i, observe i x = zero

theorem joint_kill_iff_observe {V I Y : Type} (diff : V → V → V)
    (observe : I → V → Y) (zero : Y)
    (reflDiff : ∀ i x y, observe i (diff x y) = zero ↔ observe i x = observe i y)
    (x y : V) : jointKill observe zero (diff x y) ↔
    (fun i => observe i x) = (fun i => observe i y) := by
  constructor
  · intro h
    funext i
    exact (reflDiff i x y).mp (h i)
  · intro h i
    exact (reflDiff i x y).mpr (congrFun h i)

def finiteObservationKernel {V G Y : Type} (step : G → V → V) (observe : V → Y)
    (zero : Y) : Nat → V → Prop
  | 0 => fun x => observe x = zero
  | n+1 => fun x => finiteObservationKernel step observe zero n x ∧
      ∀ g, finiteObservationKernel step observe zero n (step g x)

theorem finite_observation_kernel_monotone {V G Y : Type}
    (step : G → V → V) (observe : V → Y) (zero : Y)
    (n : Nat) (x : V) :
    finiteObservationKernel step observe zero (n+1) x →
      finiteObservationKernel step observe zero n x := fun h => h.1

theorem finite_observation_kernel_stabilizes {V G Y : Type}
    (step : G → V → V) (observe : V → Y) (zero : Y) (n : Nat)
    (h : ∀ x, finiteObservationKernel step observe zero (n+1) x ↔
      finiteObservationKernel step observe zero n x) :
    ∀ m x, finiteObservationKernel step observe zero (n+m) x ↔
      finiteObservationKernel step observe zero n x := by
  intro m
  induction m with
  | zero => intro x; rfl
  | succ m ih =>
    intro x
    change ((finiteObservationKernel step observe zero (n+m) x) ∧
      ∀ g, finiteObservationKernel step observe zero (n+m) (step g x)) ↔ _
    simpa only [ih] using h x

theorem future_identity_from_kernels {V G Y : Type} (step : G → V → V)
    (observe : V → Y) (zero : Y) (n : Nat)
    (h : ∀ x, finiteObservationKernel step observe zero (n+1) x ↔
      finiteObservationKernel step observe zero n x) (x : V)
    (hx : finiteObservationKernel step observe zero n x) :
    ∀ word, observe (runUpdates step x word) = zero := by
  have base (m : Nat) (v : V)
      (hv : finiteObservationKernel step observe zero m v) : observe v = zero := by
    induction m with
    | zero => exact hv
    | succ m ih => exact ih hv.1
  intro word
  induction word generalizing x with
  | nil => exact base n x hx
  | cons g word ih =>
    exact ih (step g x) (((h x).mpr hx).2 g)

def descendedPairing {V Y : Type} (rel : V → V → Prop) (pair : V → V → Y)
    (hleft : ∀ {x y}, rel x y → ∀ t, pair x t = pair y t)
    (hright : ∀ {x y}, rel x y → ∀ t, pair t x = pair t y) :
    Quot rel → Quot rel → Y :=
  Quot.lift (fun x => Quot.lift (pair x) (fun _ _ hy => hright hy x))
    (fun _ _ hx => funext (fun b => Quot.inductionOn b (fun z => hleft hx z)))

theorem descended_pairing_agrees {V Y : Type} (rel : V → V → Prop) (pair : V → V → Y)
    (hleft : ∀ {x y}, rel x y → ∀ t, pair x t = pair y t)
    (hright : ∀ {x y}, rel x y → ∀ t, pair t x = pair t y) (a b : V) :
    descendedPairing rel pair hleft hright (Quot.mk _ a) (Quot.mk _ b) = pair a b := rfl

theorem repeated_pairing_invisible {V Y : Type} (pair : V → V → Y) (zero : Y)
    (x : V) (h : ∀ y, pair x y = zero) (tests : List V) :
    tests.map (pair x) = tests.map (fun _ => zero) := by
  induction tests with
  | nil => rfl
  | cons y tests ih => simp [h y, ih]

def binaryPairing (left right : Bool × Bool) : Bool :=
  Bool.xor (left.1 && right.2) (left.2 && right.1)

theorem binary_pairing_nondegenerate (x : Bool × Bool)
    (h : ∀ y, binaryPairing x y = false) : x = (false,false) := by
  rcases x with ⟨a,b⟩
  have h₁ := h (true,false)
  have h₂ := h (false,true)
  cases a <;> cases b <;> simp [binaryPairing] at *

theorem reichardt_numeric_spot_check :
    (6 : Nat)^2 % 17 = 2 ∧ (6 : Nat)^8 % 17 = 16 ∧ (2 : Nat)^8 % 17 = 1 := by
  decide

theorem cassels_dyadic_numeric_spot_checks :
    (17 - 6*15 + 7 : Int) * (4 - 15) % 8 = 6 ∧
    (337 - 26*17 + 7 : Int) * (4 - 17) % 8 = 2 := by decide

-- Compatibility names for historical imports. Each refers only to the numeral check above.
abbrev reichardt_square_root_control := reichardt_numeric_spot_check
abbrev cassels_dyadic_controls := cassels_dyadic_numeric_spot_checks

end PGA
