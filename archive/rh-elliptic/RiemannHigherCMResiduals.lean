import Mathlib.Algebra.GeomSum
import Mathlib.Tactic

namespace RiemannHigherCMResiduals

/-- The coefficient recursion after factoring the unit denominator. -/
theorem residual_coefficient_equation {R : Type*} [CommRing R] (u y c a : R)
    (h : (1-u)*y = c-a) : (1-u)*(y-c) = u*c-a := by
  linear_combination h

/-- In the sparse model the scaled coefficient is the entire residual. -/
theorem sparse_residual_coefficient {R : Type*} [CommRing R] (u y c : R)
    (h : (1-u)*y = c) : y-c = u*y := by
  linear_combination h

/-- A normalized coefficient in the sparse residual carries the full
degree-dependent scalar power as an actual factor. -/
theorem sparse_residual_dvd {R : Type*} [CommRing R] (p y c : R) (n : ℕ)
    (h : (1-p^n)*y = c) : p^n ∣ y-c :=
  ⟨y, sparse_residual_coefficient _ _ _ h⟩

/-- A coordinate change starting at the second supported degree leaves the
first coefficient alone and adds the displayed correction at the second. -/
theorem second_coordinate_correction {R : Type*} [CommRing R] (p pn h b b' : R)
    (hc : b' + p*h = b + pn*h) : b' = b + (pn-p)*h := by
  linear_combination hc

/-- Divisibility of a sum by a common factor as used by the
coefficientwise residual envelope. -/
theorem residual_dvd_of_terms {R : Type*} [CommRing R] (d u y a : R)
    (hu : d ∣ u) (ha : d ∣ a) : d ∣ u*y-a :=
  dvd_sub (dvd_mul_of_dvd_left hu _) ha

#print axioms residual_coefficient_equation
#print axioms sparse_residual_coefficient
#print axioms sparse_residual_dvd
#print axioms second_coordinate_correction
#print axioms residual_dvd_of_terms

end RiemannHigherCMResiduals
