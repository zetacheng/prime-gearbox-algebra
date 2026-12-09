import Std
import Std.Tactic

namespace PGA

/-- Evaluate a free word using the supplied product and unit. -/
def evalOrdered {G A : Type} (one : A) (mul : A → A → A) (letter : G → A) :
    List G → A
  | [] => one
  | x :: xs => mul (letter x) (evalOrdered one mul letter xs)

theorem eval_ordered_append {G A : Type} (one : A) (mul : A → A → A) (letter : G → A)
    (unit : ∀ x, mul one x = x) (assoc : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (xs ys : List G) :
    evalOrdered one mul letter (xs++ys) =
      mul (evalOrdered one mul letter xs) (evalOrdered one mul letter ys) := by
  induction xs with
  | nil => simp [evalOrdered, unit]
  | cons x xs ih => simp [evalOrdered, ih, assoc]

def orderedCount (g : Bool) : List Bool → Nat
  | [] => 0
  | x :: xs => (if x = g then 1 else 0) + orderedCount g xs

theorem ordered_count_append (g : Bool) (xs ys : List Bool) :
    orderedCount g (xs++ys) = orderedCount g xs + orderedCount g ys := by
  induction xs with
  | nil => simp [orderedCount]
  | cons x xs ih => simp [orderedCount, ih, Nat.add_assoc]

/-- true stands for j and false for i. -/
def wordInversions : List Bool → Nat
  | [] => 0
  | x :: xs => (if x then orderedCount false xs else 0) + wordInversions xs

theorem word_inversions_append (xs ys : List Bool) :
    wordInversions (xs++ys) = wordInversions xs + wordInversions ys +
      orderedCount true xs * orderedCount false ys := by
  induction xs with
  | nil => simp [wordInversions, orderedCount]
  | cons x xs ih =>
    cases x <;>
      simp [wordInversions, orderedCount, ordered_count_append, ih, Nat.add_mul,
        Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

/-- The proposed basis product, before a representation is selected. -/
def quaternionBasisTerm (a b : Int) (i j k l : Bool) : Int × Bool × Bool :=
  ((if j && k then -1 else 1) * (if i && k then a else 1) *
    (if j && l then b else 1), i != k, j != l)

theorem quaternion_reverse_letters (a b : Int) :
    quaternionBasisTerm a b true false false true = (1,true,true) ∧
    quaternionBasisTerm a b false true true false = (-1,true,true) := by simp [quaternionBasisTerm]

theorem rotated_word_conjugacy {A : Type} (one : A) (op : A → A → A)
    (unit : ∀ x, op one x = x) (assoc : ∀ x y z, op (op x y) z = op x (op y z))
    (first rest inv : A) (h : op inv first = one) :
    op (op inv (op first rest)) first = op rest first := by
  rw [← assoc inv first rest, h, unit]

/-- If two terms already have common additive component, the ordered
    interference is the exact difference of the changed components. -/
theorem central_term_cancels (r a b : Int) : (r+a)-(r+b) = a-b := by omega

end PGA
