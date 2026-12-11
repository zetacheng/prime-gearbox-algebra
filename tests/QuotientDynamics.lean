import PGA.QuotientDynamics

open PGA

example : (3 : Nat)^2 * 3^2 * 3 * 3 = 729 := by decide
example : 3*(7/2 : Nat) + (7/2+2*(7%2)) = 14 := by decide
example : ¬ sameFuture (fun (g : Bool) (x : Nat) => if g then x/2 else x)
    (fun x => x%2) 0 2 := by
  intro h
  have e := h [true]
  change 0 = 1 at e
  contradiction
