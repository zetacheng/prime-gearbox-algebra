import PGA.Superposition

open PGA

example : shiftedCost [(5,0,3),(7,3,0)] = chainCost [(5,0,3),(7,3,0)] := by
  have h : CompatibleGauges 0 [(5,0,3),(7,3,0)] 0 :=
    .step 0 3 0 5 [(7,3,0)] (.step 3 0 0 7 [] (.empty 0))
  simpa using gauge_telescoping h

example : (14 + 27) % 8 = (6+3) % 8 :=
  mod_add_transport 8 14 27 6 3 (by decide) (by decide)

example : (14 * 27) % 8 = (6*3) % 8 :=
  mod_mul_transport 8 14 27 6 3 (by decide) (by decide)
