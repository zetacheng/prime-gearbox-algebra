import PGA.Digits

open PGA

example : Reaches 2 [2, 2] [0, 1, 1] :=
  .step (.carry 0 2 []) (.step (.under 0 (.extend 1)) (.refl _))

example : Reaches 2 [2, 2] [0, 1, 1] :=
  .step (.under 2 (.extend 0)) (.step (.carry 0 0 [1]) (.refl _))

example : normalize 3 (by decide) [0, 0] = [] := by
  apply canonical_unique (by decide) (digits_spec 3 (by decide) _).1 (by simp [Canonical])
  rw [(digits_spec 3 (by decide) _).2]
  decide

example : normalize 3 (by decide) (mul [3] [3]) = [0, 0, 1] := by
  apply canonical_unique (by decide) (digits_spec 3 (by decide) _).1 (by simp [Canonical])
  rw [(digits_spec 3 (by decide) _).2]
  decide

example : weight 3 [2, 2] ≠ weight 3 [0, 1, 1] := by decide
