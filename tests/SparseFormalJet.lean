import PGA.SparseFormalJet

open PGA

example : selectRadixTerms 5 2 ([(2,8),(3,9),(7,10)] : List (Nat × Nat)) =
    [(0,8),(1,10)] := by decide

example : repeatRadixDigit 7 3 4 = 1200 := by decide

example : 311 ^ 5 ≠ (311 ^ 6 : Nat) * 311 := by decide

example : 3^9 = 3^6 * 27 := by decide
