import PGA.Resources

open PGA

private def columns : List Bool := [false, true]
private def shared : Unit → Bool → Nat := fun _ _ => 1
private def caps : Unit → Nat := fun _ => 2
private def mixed : Bool → Nat := fun j => if j then 1 else 1

example : feasible columns shared caps mixed := by
  intro i
  cases i
  decide

example : 1 * total columns (fun j => primeScore 3 (by decide) (mixed j)) ≤
    (3 - 1) * total [()] (fun i => 1 * caps i) := by
  apply price_certificate 3 (by decide) [()] columns shared caps mixed (fun _ => 1) 1
  · intro i
    cases i
    decide
  · intro j _
    cases j <;> decide

example : ¬ feasible columns shared (fun _ => 1) mixed := by
  intro h
  have hv := h ()
  contradiction

example : (fun _ : Fin 2 => 1) ∈ capacityBox 1 2 :=
  (mem_capacityBox 1 2 _).mpr (fun _ => Nat.le_refl _)

example : total columns (fun j => mixed (!j)) = total columns mixed := by decide
