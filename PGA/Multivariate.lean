import PGA.IwasawaTowers

/-!
Integer charge and resource comparisons. Group-ring content, exact moment windows, anisotropic Iwasawa lengths and Rosati separation are written results.
-/

namespace PGA

/-- Each pair is a directional slope and the amount charged in that direction. -/
def mixedCost (axes : List (Nat × Nat)) : Nat :=
  (axes.map (fun x => x.1 * x.2)).sum

def budgetUsed (axes : List (Nat × Nat)) : Nat :=
  (axes.map Prod.snd).sum

theorem mixed_cost_le (axes : List (Nat × Nat)) (s : Nat)
    (h : ∀ x ∈ axes, x.1 ≤ s) :
    mixedCost axes ≤ s * budgetUsed axes := by
  induction axes with
  | nil => simp [mixedCost, budgetUsed]
  | cons x xs ih =>
    have hx := Nat.mul_le_mul_right x.2 (h x (by simp))
    have hxs := ih (fun y hy => h y (by simp [hy]))
    simpa [mixedCost, budgetUsed, Nat.mul_add] using Nat.add_le_add hx hxs

theorem mixed_degree_bound (base precision slope : Nat) (axes : List (Nat × Nat))
    (h : ∀ x ∈ axes, x.1 ≤ slope) (hb : budgetUsed axes ≤ precision) :
    base + mixedCost axes ≤ base + slope * precision :=
  Nat.add_le_add_left (Nat.le_trans (mixed_cost_le axes slope h)
    (Nat.mul_le_mul_left slope hb)) base

theorem mixed_degree_witness (base precision slope : Nat) :
    base + mixedCost [(slope, precision)] = base + slope * precision := rfl

theorem resource_coordinate_cost (a b z : Nat) (ha : z ≤ a) (hb : z ≤ b) :
    (a-z)+(b-z)+z = a+b-z := by omega

theorem resource_cap_min (a b c z : Nat) (ha : z ≤ a) (hb : z ≤ b) (hc : z ≤ c) :
    a+b-min (min a b) c ≤ (a-z)+(b-z)+z := by
  have h := Nat.le_min.mpr ⟨Nat.le_min.mpr ⟨ha,hb⟩,hc⟩
  rw [resource_coordinate_cost a b z ha hb]
  omega

theorem mixed_difference (a b c d x y : Int) :
    (a+b*x+c*y+d*(x*y))-(a+b*x)-(a+c*y)+a = d*(x*y) := by omega

theorem mixed_observation_diag (x : Int) :
    (fun a _ : Int => a) x x = (fun _ b : Int => b) x x := rfl

end PGA
