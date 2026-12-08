import PGA.Interference
import PGA.FactorialUnits

open PGA

example : minimumConfigurations id [8, 4, 8, 1] = [8, 8] := by decide

example : factN 9 = 3 ^ legendre 3 (by decide) 9 * factorialUnit 3 (by decide) 9 :=
  factorial_factor 3 (by decide) 9

example : factN 5 = 120 := by decide

example : (24 * 5) % 3 = 0 :=
  orbit_multiple_vanishes 3 24 5 (by decide)

example : 3 ^ 2 ∣ 18 ∧ ¬ 3 ^ 3 ∣ 18 :=
  modular_depth_certificate 3 2 18 (by decide) (by decide)
