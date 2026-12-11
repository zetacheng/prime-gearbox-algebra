import PGA.IwasawaTowers

open PGA

example : ¬ towerCompatible (fun (_ : Nat) (v : Nat) => v)
    (fun n => n % 2) := by
  intro h
  have bad := h 0
  change 1 = 0 at bad
  contradiction

example : (1+1 : Nat)^8-1 = 255 := by decide
example : 8 + (4-1)*4 = 20 := by decide
example : (5 : Nat)^4 - 1 = 624 := by decide
example : 9 ≤ (9 : Nat) ^ 2 := by decide
