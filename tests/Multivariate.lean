import PGA.Multivariate

open PGA

example : mixedCost [(2,1),(3,2),(1,0)] = 8 := by decide

example : budgetUsed [(2,1),(3,2),(1,0)] = 3 := by decide

example : 5 + mixedCost [(2,1),(3,2),(1,0)] ≤ 5 + 3*3 := by
  apply mixed_degree_bound
  · simp
  · decide

example : 7 - min (min 4 3) 2 = (4-2)+(3-2)+2 := by decide

example : (2+3*4+5*7+8*(4*7))-(2+3*4)-(2+5*7)+2 = (224 : Int) := by
  decide
