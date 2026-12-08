import PGA.RotationResources

open PGA

example : digitSum 3 (by decide) 26 + digitSum 3 (by decide) 0 = 2 * 3 :=
  digit_complement 3 (by decide) 3 26 (by decide)

example : (List.replicate 9 7).sum = 63 :=
  nat_orbit_sum 9 7

example : 3 ^ 2 ∣ 18 + 27 ∧ ¬3 ^ 3 ∣ 18 + 27 :=
  orbit_layer_exact 3 2 18 27 (by decide) (by decide) (by decide)

example : 4 * 9 + 14 + 4 ≤ 6 * 9 ∧ 4 * 9 + 14 + 4 ≤ 4 * 9 + 24 :=
  ternary_loss_separation 9 (by decide)

example : 9 ∣ 27 := orbit_factor_dvd 9 3 27 (by decide)
