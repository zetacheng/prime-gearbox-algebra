import PGA.Ordered

/-!
The behavioral set quotient is proved in the stated set model. Quaternion ring structure, arithmetic quotient sizes and classification of admissible symmetries are written; the arithmetic observation premises remain supplied to the interface.
-/

namespace PGA

def runUpdates {X G : Type} (step : G → X → X) (x : X) (word : List G) : X :=
  word.foldl (fun a g => step g a) x

def sameFuture {X G Y : Type} (step : G → X → X) (observe : X → Y) (x y : X) : Prop :=
  ∀ word, observe (runUpdates step x word) = observe (runUpdates step y word)

theorem same_future_equivalence {X G Y : Type} (step : G → X → X) (observe : X → Y) :
    Equivalence (sameFuture step observe) where
  refl _ _ := rfl
  symm h word := (h word).symm
  trans h₁ h₂ word := (h₁ word).trans (h₂ word)

theorem same_future_stable {X G Y : Type} {step : G → X → X} {observe : X → Y}
    {x y : X} (h : sameFuture step observe x y) (g : G) :
    sameFuture step observe (step g x) (step g y) := by
  intro word
  exact h (g :: word)

theorem same_future_observe {X G Y : Type} {step : G → X → X} {observe : X → Y}
    {x y : X} (h : sameFuture step observe x y) : observe x = observe y :=
  h []

theorem same_future_coarsest {X G Y : Type} (step : G → X → X) (observe : X → Y)
    (rel : X → X → Prop) (obs : ∀ {x y}, rel x y → observe x = observe y)
    (stable : ∀ {x y}, rel x y → ∀ g, rel (step g x) (step g y))
    {x y : X} (h : rel x y) : sameFuture step observe x y := by
  intro word
  induction word generalizing x y with
  | nil => exact obs h
  | cons g word ih => exact ih (stable h g)

def futureStep {X G Y : Type} (step : G → X → X) (observe : X → Y) (g : G) :
    Quot (sameFuture step observe) → Quot (sameFuture step observe) :=
  Quot.lift (fun x => Quot.mk _ (step g x)) (fun _ _ h => Quot.sound (same_future_stable h g))

def futureObservation {X G Y : Type} (step : G → X → X) (observe : X → Y) :
    Quot (sameFuture step observe) → Y :=
  Quot.lift observe (fun _ _ h => same_future_observe h)

theorem future_step_agrees {X G Y : Type} (step : G → X → X) (observe : X → Y)
    (g : G) (x : X) :
    futureStep step observe g (Quot.mk _ x) = Quot.mk _ (step g x) := rfl

theorem future_observation_agrees {X G Y : Type} (step : G → X → X) (observe : X → Y)
    (x : X) : futureObservation step observe (Quot.mk _ x) = observe x := rfl

theorem two_observation_separation {X G Y Z : Type}
    (step : G → X → X) (observe : X → Y) (key : X → Z) (probe : G)
    (stable : ∀ {x y}, key x = key y → ∀ g, key (step g x) = key (step g y))
    (factors : ∀ {x y}, key x = key y → observe x = observe y)
    (recover : ∀ {x y}, observe x = observe y →
      observe (step probe x) = observe (step probe y) → key x = key y)
    (x y : X) : sameFuture step observe x y ↔ key x = key y := by
  constructor
  · intro h
    exact recover (h []) (h [probe])
  · intro h
    exact same_future_coarsest step observe (fun a b => key a = key b) factors stable h

theorem quaternion_coordinate_count (p r : Nat) :
    p^((r+1)/2) * p^((r+1)/2) * p^(r/2) * p^(r/2) = p^(2*r) := by
  repeat rw [← Nat.pow_add]
  congr 1
  omega

theorem quaternion_center_exponent (r : Nat) : 3*(r/2) + (r/2 + 2*(r%2)) = 2*r := by
  have h := Nat.mod_add_div r 2
  omega

theorem precision_swap_context (op : Int → Int → Int)
    (rel : Int → Int → Prop)
    (left : ∀ x {a b}, rel a b → rel (op x a) (op x b))
    (right : ∀ x {a b}, rel a b → rel (op a x) (op b x))
    (a b x y : Int) (h : rel (op a b) (op b a)) :
    rel (op (op x (op a b)) y) (op (op x (op b a)) y) :=
  right y (left x h)

end PGA
