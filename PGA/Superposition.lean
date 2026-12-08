import PGA.RotationResources

namespace PGA

/-- Explicit multiplication laws, keeping the independent Std-only package. -/
structure SuperMonoid (A : Type) [Mul A] [OfNat A 1] where
  assoc : ∀ a b c : A, (a * b) * c = a * (b * c)
  leftId : ∀ a : A, 1 * a = a
  rightId : ∀ a : A, a * 1 = a

structure SuperEnd (A : Type) [Mul A] [OfNat A 1] where
  run : A → A
  preserves : ∀ x y, run (x * y) = run x * run y
  preservesOne : run 1 = 1

def superIdentity (A : Type) [Mul A] [OfNat A 1] : SuperEnd A :=
  ⟨id, fun _ _ => rfl, rfl⟩

def superCompose {A : Type} [Mul A] [OfNat A 1] (f g : SuperEnd A) : SuperEnd A :=
  ⟨fun x => f.run (g.run x), fun x y => by simp only [g.preserves, f.preserves],
    by simp only [g.preservesOne, f.preservesOne]⟩

def twistedAction {A : Type} [Mul A] [OfNat A 1] (q : A) (f : SuperEnd A) (x : A) : A :=
  q * f.run x

theorem twisted_compose {A : Type} [Mul A] [OfNat A 1] (m : SuperMonoid A)
    (q r x : A) (f g : SuperEnd A) :
    twistedAction q f (twistedAction r g x) =
      twistedAction (q * f.run r) (superCompose f g) x := by
  unfold twistedAction superCompose
  rw [f.preserves, m.assoc]

theorem twisted_identity {A : Type} [Mul A] [OfNat A 1] (m : SuperMonoid A) (x : A) :
    twistedAction 1 (superIdentity A) x = x :=
  m.leftId x

theorem superEnd_ext {A : Type} [Mul A] [OfNat A 1] {f g : SuperEnd A}
    (h : ∀ x, f.run x = g.run x) : f = g := by
  cases f
  cases g
  cases funext h
  rfl

theorem superCompose_assoc {A : Type} [Mul A] [OfNat A 1] (f g h : SuperEnd A) :
    superCompose (superCompose f g) h = superCompose f (superCompose g h) := by
  apply superEnd_ext
  intro x
  rfl

theorem multiplier_assoc {A : Type} [Mul A] [OfNat A 1] (m : SuperMonoid A)
    (a b c : A) (f g : SuperEnd A) :
    (a * f.run b) * (superCompose f g).run c = a * f.run (b * g.run c) := by
  rw [f.preserves, m.assoc]
  rfl

/-- Gauge shifts telescope along a specified compatible path. -/
def chainCost : List (Int × Int × Int) → Int
  | [] => 0
  | (w, _, _) :: rest => w + chainCost rest

def shiftedCost : List (Int × Int × Int) → Int
  | [] => 0
  | (w, a, b) :: rest => w + a - b + shiftedCost rest

inductive CompatibleGauges : Int → List (Int × Int × Int) → Int → Prop
  | empty (a : Int) : CompatibleGauges a [] a
  | step (a b c w : Int) (xs : List (Int × Int × Int)) :
      CompatibleGauges b xs c → CompatibleGauges a ((w,a,b)::xs) c

theorem gauge_telescoping {a b : Int} {xs : List (Int × Int × Int)}
    (h : CompatibleGauges a xs b) : shiftedCost xs = chainCost xs + a-b := by
  induction h with
  | empty => simp [shiftedCost, chainCost]
  | step a b c w xs _ ih =>
    simp [shiftedCost, chainCost, ih]
    omega

theorem sum_layer_bounds (pairs : List (Int × Int))
    (h : ∀ pair ∈ pairs, pair.2 ≤ pair.1) :
    (pairs.map Prod.snd).sum ≤ (pairs.map Prod.fst).sum := by
  induction pairs with
  | nil => simp
  | cons q rest ih =>
    have hq := h q (by simp)
    have ht := ih (fun p hp => h p (by simp [hp]))
    simp only [List.map_cons, List.sum_cons]
    omega

theorem mod_add_transport (m a b c d : Nat)
    (h₁ : a % m = c % m) (h₂ : b % m = d % m) :
    (a+b) % m = (c+d) % m := by
  rw [Nat.add_mod a b, Nat.add_mod c d, h₁, h₂]

theorem mod_mul_transport (m a b c d : Nat)
    (h₁ : a % m = c % m) (h₂ : b % m = d % m) :
    (a*b) % m = (c*d) % m := by
  rw [Nat.mul_mod a b, Nat.mul_mod c d, h₁, h₂]

/-- Extend a prefix without changing the comparison between prefix valuations. -/
theorem prefix_order (a b weight : Int) (h : a ≤ b) : a + weight ≤ b + weight := by omega

end PGA
