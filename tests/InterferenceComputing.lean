import PGA.InterferenceComputing

open PGA

example : layerSum ([34,-34] ++ [2,7]) = 9 := by decide

example : (32 : Int) ∣ 7*91*11-7*59*11 := by decide

example : (32 : Int) ∣ (2^7 : Int)*13 := by decide

example : hadamardNumerator (hadamardNumerator (1,0)) = (2,0) := by decide

example : (17 : Int) ∣ (0-17) ∧ (0 : Int) ≠ 17 := by decide

example : layerSum (([2,5] : List Int).map (· * 9)) = 63 := by decide

example : (3 : Int) ∣ 27 ∧ ¬ (81 : Int) ∣ 27 := by decide
