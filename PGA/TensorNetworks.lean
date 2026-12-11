import Std.Tactic

/-!
Finite sums, modular arithmetic and transfer identities. The exchangeable kernel derivation,
full cost-profile lift and external contraction complexity are separate written results.
-/

namespace PGA

def tensorSum {α : Type} (xs : List α) (f : α → Int) : Int :=
  (xs.map f).sum

def tensorProduct {α : Type} : List α → (α → Int) → Int
  | [], _ => 1
  | x :: xs, f => f x * tensorProduct xs f

theorem tensorSum_append {α : Type} (xs ys : List α) (f : α → Int) :
    tensorSum (xs ++ ys) f = tensorSum xs f + tensorSum ys f := by
  induction xs with
  | nil => simp [tensorSum]
  | cons x xs ih =>
    simp [tensorSum] at ih ⊢
    rw [ih, Int.add_assoc]

theorem tensorSum_flatMap {α β : Type} (xs : List α) (ys : α → List β) (f : β → Int) :
    tensorSum (xs.flatMap ys) f = tensorSum xs (fun x => tensorSum (ys x) f) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [List.flatMap_cons, tensorSum_append, ih]
    rfl

theorem tensorSum_scale {α : Type} (xs : List α) (f : α → Int) (c : Int) :
    tensorSum xs (fun x => c * f x) = c * tensorSum xs f := by
  induction xs with
  | nil => simp [tensorSum]
  | cons x xs ih =>
    change c * f x + tensorSum xs (fun t => c * f t) = c * (f x + tensorSum xs f)
    rw [ih, Int.mul_add]

theorem tensorSum_congr {α : Type} (xs : List α) (f g : α → Int)
    (h : ∀ x ∈ xs, f x = g x) : tensorSum xs f = tensorSum xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change f x + tensorSum xs f = g x + tensorSum xs g
    rw [h x (by simp), ih (fun y hy => h y (by simp [hy]))]

theorem tensorSum_transfer {α β : Type} (states : List α) (labels : α → List β)
    (mass : α → Int) (weight : α → β → Int) :
    tensorSum (states.flatMap fun x => (labels x).map fun y => (x, y))
        (fun z => mass z.1 * weight z.1 z.2) =
      tensorSum states (fun x => mass x * tensorSum (labels x) (weight x)) := by
  rw [tensorSum_flatMap]
  apply tensorSum_congr
  intro x _
  simp only [tensorSum, List.map_map, Function.comp_apply]
  exact tensorSum_scale (labels x) (weight x) (mass x)

theorem tensorSum_swap {α β : Type} (xs : List α) (ys : List β) (f : α → β → Int) :
    tensorSum xs (fun x => tensorSum ys (f x)) =
      tensorSum ys (fun y => tensorSum xs (fun x => f x y)) := by
  have add (ys : List β) (a b : β → Int) :
      tensorSum ys (fun y => a y + b y) = tensorSum ys a + tensorSum ys b := by
    induction ys with
    | nil => rfl
    | cons y ys ih =>
      change a y + b y + tensorSum ys (fun t => a t + b t) =
        a y + tensorSum ys a + (b y + tensorSum ys b)
      rw [ih]
      omega
  induction xs with
  | nil =>
    change 0 = tensorSum ys (fun _ => 0)
    simpa [tensorSum] using (tensorSum_scale ys (fun _ => (0 : Int)) 0).symm
  | cons x xs ih =>
    change tensorSum ys (f x) + tensorSum xs (fun t => tensorSum ys (f t)) =
      tensorSum ys (fun y => f x y + tensorSum xs (fun t => f t y))
    rw [ih, add]

theorem tensorProduct_append {α : Type} (xs ys : List α) (f : α → Int) :
    tensorProduct (xs ++ ys) f = tensorProduct xs f * tensorProduct ys f := by
  induction xs with
  | nil => simp [tensorProduct]
  | cons x xs ih =>
    change f x * tensorProduct (xs ++ ys) f =
      (f x * tensorProduct xs f) * tensorProduct ys f
    rw [ih, Int.mul_assoc]

theorem tensorSum_indicator {α : Type} (xs : List α) (ok : α → Bool) (f : α → Int) :
    tensorSum xs (fun x => (if ok x then 1 else 0) * f x) =
      tensorSum (xs.filter ok) f := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases h : ok x <;> simp [tensorSum, h] at ih ⊢ <;> exact ih

theorem tensorSum_orbit {α : Type} (xs : List α) (weight : Int) :
    tensorSum xs (fun _ => weight) = (xs.length : Int) * weight := by
  induction xs with
  | nil => simp [tensorSum]
  | cons x xs ih =>
    change weight + tensorSum xs (fun _ => weight) = ((xs.length + 1 : Nat) : Int) * weight
    rw [ih, Int.natCast_add, Int.add_mul]
    simp [Int.add_comm]

theorem tensorSum_dvd {α : Type} (xs : List α) (f : α → Int) (m : Int)
    (h : ∀ x ∈ xs, m ∣ f x) : m ∣ tensorSum xs f := by
  induction xs with
  | nil => exact Int.dvd_zero _
  | cons x xs ih =>
    change m ∣ f x + tensorSum xs f
    exact Int.dvd_add (h x (by simp)) (ih (fun y hy => h y (by simp [hy])))

theorem tensorSum_residue_certificate {α : Type} (xs : List α)
    (leading tail : α → Int) (p : Int)
    (h : ¬ p ∣ tensorSum xs leading) :
    ¬ p ∣ tensorSum xs (fun x => leading x + p * tail x) := by
  have identity (ys : List α) : tensorSum ys (fun x => leading x + p * tail x) =
      tensorSum ys leading + p * tensorSum ys tail := by
    induction ys with
    | nil => simp [tensorSum]
    | cons x xs ih =>
      change leading x + p * tail x + tensorSum xs (fun y => leading y + p * tail y) =
        leading x + tensorSum xs leading + p * (tail x + tensorSum xs tail)
      rw [ih, Int.mul_add]
      omega
  rw [identity xs]
  intro hd
  apply h
  have hh := Int.dvd_sub hd (Int.dvd_mul_right p (tensorSum xs tail))
  rwa [Int.add_sub_cancel] at hh

end PGA
