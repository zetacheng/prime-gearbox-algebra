import Std

namespace PGA

/-- The exponent column of a labelled summand in a tooth. -/
def toothColumn {T : Type} [DecidableEq T] (q : Nat) (r : T → T) (t i : T) : Nat :=
  (if t = i then q else 0) + (if r t = i then 1 else 0)

abbrev Column (T : Type) := T → Nat
abbrev Configuration (T : Type) := List (Nat × Column T)

/-- A list of labelled columns with multiplicities, evaluated in the exponent monoid. -/
def exponent {T : Type} (xs : Configuration T) (i : T) : Nat :=
  match xs with
  | [] => 0
  | (m, a) :: rest => m * a i + exponent rest i

theorem exponent_append {T : Type} (xs ys : Configuration T) (i : T) :
    exponent (xs ++ ys) i = exponent xs i + exponent ys i := by
  induction xs with
  | nil => simp [exponent]
  | cons head tail ih => simp [exponent, ih, Nat.add_assoc]

def collision {T : Type} (xs ys : Configuration T) : Prop :=
  ∀ i, exponent xs i = exponent ys i

theorem collision_iff_equal {T : Type} (xs ys : Configuration T) :
    collision xs ys ↔ exponent xs = exponent ys :=
  ⟨funext, fun h i => congrFun h i⟩

theorem collision_append {T : Type} {xs ys us vs : Configuration T}
    (hxy : collision xs ys) (huv : collision us vs) : collision (xs ++ us) (ys ++ vs) := by
  intro i
  rw [exponent_append, exponent_append, hxy i, huv i]

/-- Evaluate a monomial at natural values on the listed places. An enumeration
of a finite place set lists each place once. -/
def evalMonomial {T : Type} (point : T → Nat) (places : List T) (alpha : Column T) : Nat :=
  match places with
  | [] => 1
  | i :: is => point i ^ alpha i * evalMonomial point is alpha

theorem evalMonomial_add {T : Type} (point : T → Nat) (places : List T)
    (alpha beta : Column T) :
    evalMonomial point places (fun i => alpha i + beta i) =
      evalMonomial point places alpha * evalMonomial point places beta := by
  induction places with
  | nil => simp [evalMonomial]
  | cons i is ih =>
    simp [evalMonomial, Nat.pow_add, ih, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

def evaluate {T : Type} (point : T → Nat) (places : List T) (xs : Configuration T) : Nat :=
  evalMonomial point places (exponent xs)

theorem evaluate_append {T : Type} (point : T → Nat) (places : List T)
    (xs ys : Configuration T) :
    evaluate point places (xs ++ ys) = evaluate point places xs * evaluate point places ys := by
  have he : exponent (xs ++ ys) = fun i => exponent xs i + exponent ys i :=
    funext (exponent_append xs ys)
  unfold evaluate
  rw [he, evalMonomial_add]

theorem evaluate_of_collision {T : Type} (point : T → Nat) (places : List T)
    {xs ys : Configuration T} (h : collision xs ys) :
    evaluate point places xs = evaluate point places ys := by
  unfold evaluate
  rw [(collision_iff_equal xs ys).mp h]

/-- Pullback on exponents. Forward relabeling uses the inverse permutation here. -/
def rotate {T : Type} {A : Type} (r : T → T) (x : T → A) : T → A :=
  fun i => x (r i)

/-- Iterated p-power substitution acts on each exponent by scalar multiplication. -/
def scale {T : Type} (q : Nat) (x : Column T) : Column T := fun i => q * x i

theorem scale_rotate {T : Type} (q : Nat) (r : T → T) (x : Column T) :
    scale q (rotate r x) = rotate r (scale q x) := rfl

theorem scale_comp {T : Type} (p q : Nat) (x : Column T) :
    scale p (scale q x) = scale (p * q) x := by
  funext i
  exact (Nat.mul_assoc _ _ _).symm

def twisted {T : Type} {A : Type} (sigma : A → A) (r : T → T) (x : T → A) : T → A :=
  fun i => sigma (x (r i))

def iterate {A : Type} (f : A → A) : Nat → A → A
  | 0 => id
  | n + 1 => fun x => iterate f n (f x)

theorem twisted_iterate {T A : Type} (sigma : A → A) (r : T → T)
    (x : T → A) (n : Nat) (i : T) :
    iterate (twisted sigma r) n x i = iterate sigma n (x (iterate r n i)) := by
  induction n generalizing x i with
  | zero => rfl
  | succ n ih =>
    simp only [iterate, ih, twisted]
    have commute (j : T) : r (iterate r n j) = iterate r n (r j) := by
      clear ih i
      induction n generalizing j with
      | zero => rfl
      | succ k hk => exact hk (r j)
    rw [commute]

end PGA
