import PGA.TensorNetworks

open PGA

example : tensorSum ([0, 1, 2, 3] : List Int)
    (fun k => (if k % 2 == 0 then 1 else 0) * (k + 1)) = 4 := by decide

example : tensorSum ([1, 2, 3] : List Int) (fun x =>
    tensorSum ([0, 1] : List Int) (fun y => x * (y + 1))) = 18 := by decide

example : ¬ (3 : Int) ∣ tensorSum ([1, 3] : List Int)
    (fun x => x + 3 * (x^2 - 1)) := by
  exact tensorSum_residue_certificate _ _ (fun x => x^2 - 1) 3 (by decide)
