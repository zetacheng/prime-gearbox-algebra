import PGA.LocalGlobal
import Std.Tactic

/-!
Interface lemmas for integer fibers and comparison. In minimum_norm_separation the hypothesis model supplies the metric inequality. In verified_feasible_unique the hypothesis sep supplies uniqueness. The arithmetic geometry and the reconstruction algorithm are written results.
-/

namespace PGA

/-- A nonempty affine modular fiber equals its translate by the homogeneous fiber. -/
theorem observation_translate (A : Int → Int) (linear : ∀ x y, A (x-y) = A x-A y)
    (m target base x : Int) (hbase : m ∣ A base-target) :
    m ∣ A x-target ↔ m ∣ A (x-base) := by
  rw [linear]
  constructor
  · rintro ⟨u,hu⟩
    obtain ⟨v,hv⟩ := hbase
    refine ⟨u-v,?_⟩
    rw [Int.mul_sub]
    omega
  · rintro ⟨u,hu⟩
    obtain ⟨v,hv⟩ := hbase
    refine ⟨u+v,?_⟩
    rw [Int.mul_add]
    omega

/-- Affine separation, with the metric inequality supplied by the model. -/
theorem minimum_norm_separation {X : Type} (a b : X) (A B least D : Nat)
    (ha : A≤D) (hb : B≤D) (strict : 4*D<least)
    (model : a≠b → least≤2*(A+B)) : a=b := by
  by_cases eq : a=b
  · exact eq
  · have conflict:= model eq
    omega

theorem midpoint_max_identity (s h : Int) :
    max (s-h) (s+h) = s + max (-h) h := by
  by_cases hz : h≤0
  · rw [Int.max_eq_left (by omega : s+h≤s-h), Int.max_eq_left (by omega : h≤-h)]
    omega
  · rw [Int.max_eq_right (by omega : s-h≤s+h), Int.max_eq_right (by omega : -h≤h)]

theorem verified_feasible_unique {X : Type} (wellObserved : X → Prop)
    (Q : X → Nat) (D : Nat) (x y : X)
    (sep : ∀ a b, wellObserved a → wellObserved b → Q a≤D → Q b≤D → a=b)
    (hx : wellObserved x ∧ Q x ≤ D) (hy : wellObserved y ∧ Q y ≤ D) :
    x=y := sep x y hx.1 hy.1 hx.2 hy.2

end PGA
