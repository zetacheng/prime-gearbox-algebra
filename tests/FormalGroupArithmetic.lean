import PGA.FormalGroupArithmetic

example : PGA.weight 3 (PGA.normalize 3 (by decide) [6, 2, 0]) = 12 := by
  rw [← PGA.reaches_weight (PGA.reaches_normalize 3 (by decide) [6, 2, 0])]
  decide

example : 9 < (9-1) * 9 + 1 :=
  PGA.jet_one_small_slot_strict 9 9 (by decide) (by decide)

example : 9 ≤ 11 :=
  PGA.jet_degree_budget 3 9 8 11 (by decide) (by decide) (by decide)
