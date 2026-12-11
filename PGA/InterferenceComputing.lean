import PGA.Multivariate

/-!
Finite sums, modular/context interfaces, bounded coordinate uniqueness and the unnormalized 2 by 2 integer Hadamard identity. Cyclotomic embeddings, ramification, the exact amplitude bounds and their certificates are written separately.
-/

namespace PGA

def layerSum (weights : List Int) : Int := weights.sum

theorem layer_sum_append (xs ys : List Int) :
    layerSum (xs ++ ys) = layerSum xs + layerSum ys := by
  induction xs with
  | nil => simp [layerSum]
  | cons x xs ih =>
    simp only [layerSum, List.cons_append, List.sum_cons] at ih ⊢
    omega

theorem paired_paths_cancel (pairs : List (Int × Int))
    (h : ∀ z ∈ pairs, z.1 + z.2 = 0) :
    layerSum (pairs.map fun z => z.1 + z.2) = 0 := by
  induction pairs with
  | nil => rfl
  | cons z zs ih =>
    have hz := h z (by simp)
    have hzs := ih (fun y hy => h y (by simp [hy]))
    simp [layerSum, hz] at hzs ⊢
    exact hzs

theorem modular_context_elimination (m a b l r : Int) (h : m ∣ a-b) :
    m ∣ l*a*r-l*b*r := by
  obtain ⟨q,hq⟩ := h
  refine ⟨l*q*r,?_⟩
  rw [← Int.sub_mul, ← Int.mul_sub, hq]
  ac_rfl

theorem modular_shift_precision (p k c next : Nat) (u : Int)
    (h : c ≤ next) (hk : next ≤ k) :
    (↑(p^(k-next)) : Int) ∣ ↑(p^(k-c))*u := by
  have he : k-c=k-next+(next-c) := by omega
  refine ⟨↑(p^(next-c))*u,?_⟩
  rw [he, Nat.pow_add, Int.natCast_mul, Int.mul_assoc]

theorem same_observation_after_word {X G Y : Type}
    (step : G → X → X) (obs : X → Y) (x y : X)
    (h : ∀ w : List G, obs (w.foldl (fun s g => step g s) x) =
                        obs (w.foldl (fun s g => step g s) y)) (a : G) (w : List G) :
    obs (w.foldl (fun s g => step g s) (step a x)) =
      obs (w.foldl (fun s g => step g s) (step a y)) := h (a :: w)

theorem reconstruction_coordinate_unique (x y m s : Int) (hm : 2*s < m)
    (hx₁ : -s ≤ x) (hx₂ : x ≤ s) (hy₁ : -s ≤ y) (hy₂ : y ≤ s)
    (h : m ∣ x-y) : x = y := by
  obtain ⟨z,hz⟩ := h
  have hp : 0 < m := by omega
  by_cases he : z = 0
  · simp [he] at hz
    omega
  · rcases (show z ≤ -1 ∨ 1 ≤ z from by omega) with hn | hs
    · have hb := Int.mul_le_mul_of_nonneg_left hn (Int.le_of_lt hp)
      simp at hb
      omega
    · have hb := Int.mul_le_mul_of_nonneg_left hs (Int.le_of_lt hp)
      simp at hb
      omega

theorem layer_sum_mul_right (weights : List Int) (suffix : Int) :
    layerSum (weights.map (fun x => x*suffix)) = layerSum weights * suffix := by
  induction weights with
  | nil => simp [layerSum]
  | cons x xs ih =>
    simp only [List.map_cons, layerSum, List.sum_cons] at ih ⊢
    rw [ih, Int.add_mul]

theorem ordered_context_quotient {A B : Type}
    (op : A → A → A) (opq : B → B → B) (q : A → B)
    (hm : ∀ x y, q (op x y) = opq (q x) (q y))
    (l a b r : A) (h : q (op a b) = q (op b a)) :
    q (op (op l (op a b)) r) = q (op (op l (op b a)) r) := by
  calc
    q (op (op l (op a b)) r) = opq (opq (q l) (q (op a b))) (q r) := by rw [hm, hm]
    _ = opq (opq (q l) (q (op b a))) (q r) := by rw [h]
    _ = q (op (op l (op b a)) r) := by rw [hm (op l (op b a)) r, hm l (op b a)]


def hadamardNumerator (x : Int × Int) : Int × Int :=
  (x.1+x.2,x.1-x.2)

theorem hadamard_numerator_squared (x : Int × Int) :
    hadamardNumerator (hadamardNumerator x) = (2*x.1,2*x.2) := by
  apply Prod.ext <;> simp [hadamardNumerator] <;> omega

end PGA
