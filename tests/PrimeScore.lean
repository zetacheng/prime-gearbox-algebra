import PGA.PrimeScore

open PGA

example : primeScore 2 (by decide) 3 = primeScore 2 (by decide) 2 :=
  binary_score_plateau 1

example : primeScore 3 (by decide) 4 < primeScore 3 (by decide) 5 :=
  primeScore_strict_mono 3 (by decide) (by decide)

example : primeScore 3 (by decide) 3 = 5 := by
  rw [primeScore, legendre_eq 3 (by decide) 3]
  simp [legendre]
