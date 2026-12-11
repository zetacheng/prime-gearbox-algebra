import PGA.Reconstruction

example : max ((17:Int)-4) (17+4) = 17 + max (-4) 4 :=
  PGA.midpoint_max_identity 17 4

example : (7:Int) ∣ 24-3 ↔ (7:Int) ∣ 24-10 := by
  exact PGA.observation_translate (fun x => x) (by intros; rfl) 7 3 10 24 (by decide)
