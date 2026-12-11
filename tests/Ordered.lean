import PGA.Ordered

example : PGA.wordInversions [true,false,true,false] = 3 := by decide
example : PGA.orderedCount true [true,false,true,false] = 2 := by decide
example : PGA.quaternionBasisTerm (-1) (-7) false true true false = (-1,true,true) :=
  (PGA.quaternion_reverse_letters (-1) (-7)).2
example : PGA.quaternionBasisTerm (-1) (-7) false true false true = (-7,false,false) := by decide
