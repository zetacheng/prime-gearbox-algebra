import PGA.LocalGlobal

example : (2:Nat)*2*7 ≤ 4*8 :=
  PGA.bounded_jet_budget 28 2 7 8 (by decide) (by decide) (by decide)

example : (-7:Int)*13 = (-7)*13 :=
  PGA.bounded_rational_cross_product (-7) 13 (-7) 13 8 15 3553 (by decide) (by decide) (by decide) (by decide)
example : 30 ≤ 60 := PGA.positive_height_divisor 60 30 (by decide) (by decide)
