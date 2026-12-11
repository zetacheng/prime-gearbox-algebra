import PGA.SelmerObservations

open PGA

example : binaryPairing (true,false) (false,true) = true := by decide
example : binaryPairing (true,true) (true,true) = false := by decide
example : (48 : Int)^2 = (-2)^3 - (34 : Int)^2 * (-2) := by decide
example : (120 : Int)^2 = (-16)^3 - (34 : Int)^2 * (-16) := by decide
example : (1938 : Int)^2 = (-36)^3 - (13 : Int)^2 * (-36) * 25^2 := by decide
