import PGA.GlobalInterference

open PGA

example : globalPrimitiveSum 21 35 = 8 := by decide
example : 3^11 + 5 = (2 : Nat)^10 * 173 := by decide
example (n : Nat) (h : (3^n+5) % 7 = 0) : (3^n+5) % 8 ≠ 0 := by
  intro h'
  exact global_three_joint_incompatibility n ⟨h', h⟩
example (n : Nat) (h : 0 < n) (ha : 16 ∣ n) (hb : 20 ∣ n) : 80 ≤ n :=
  global_return_cost 16 20 n h ha hb
