import PGA.Inverse

example : 4 = 4 ∧ 10 = 10 :=
  PGA.mixed_radix_pair_injective 4 10 4 10 5 (by decide) (by decide) rfl

example : (13 : Int) + 13 * (5-2) = (13*2) * 2 :=
  PGA.affine_digit_transition 2 13 1 2 5 2 13 (by decide) (by decide)

example : PGA.inInverseFiber (fun n : Nat => n < 4) (fun n => n % 3) 1 1 :=
  ⟨by decide, by decide⟩

example : PGA.evaluatePowerBasis [2, 5, 11] [2, 1, 1] = 220 := by decide
example : PGA.evaluatePowerBasis [2, 71] [2, 1] = 284 := by decide
example : PGA.evaluatePowerBasis [2, 7] (PGA.add [2, 0] [0, 1]) =
    PGA.evaluatePowerBasis [2, 7] [2, 0] * PGA.evaluatePowerBasis [2, 7] [0, 1] :=
  PGA.evaluate_power_basis_add [2, 7] [2, 0] [0, 1]
