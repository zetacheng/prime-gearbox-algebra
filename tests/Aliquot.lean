import PGA.Aliquot

def sampleSigma (n : Nat) : Nat :=
  if n = 220 then 7*6*12 else if n = 284 then 7*72 else n

example : PGA.aliquotFrom sampleSigma 220 = 284 ∧ PGA.aliquotFrom sampleSigma 284 = 220 :=
  (PGA.amicable_sigma_iff sampleSigma 220 284 (by decide) (by decide)).2 (by decide)

example : PGA.valuationPathChange 4 [4,4,3,3,4] = 0 :=
  PGA.valuation_cycle_telescopes 4 [4,4,3,3]

example : PGA.geometricJoin (9,4) (27,13) = (243,121) := by decide

example : (2*4-7)*(6*12) = 4*(6+12) :=
  PGA.shifted_product_equation 7 4 6 12 (by decide) (by decide) (by decide)
