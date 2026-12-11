import PGA.Teeth

open PGA

private def first : Column Bool := toothColumn 2 (!·) false
private def second : Column Bool := toothColumn 2 (!·) true
private def otherFirst : Column Bool := toothColumn 8 (!·) false
private def otherSecond : Column Bool := toothColumn 8 (!·) true

example : collision [(3, first), (3, second)] [(1, otherFirst), (1, otherSecond)] := by
  intro i
  cases i <;> decide

example : ¬ collision [(3, first)] [(1, otherFirst)] := by
  intro h
  have hf := h false
  contradiction

example (x : Bool → Nat) : iterate (twisted id (!·)) 2 x = x := by
  funext i
  cases i <;> rfl

example : evaluate (fun b : Bool => if b then 3 else 2) [false, true]
    [(1, first), (1, second)] = 216 := by decide
