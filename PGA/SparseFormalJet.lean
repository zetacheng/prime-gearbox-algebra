import PGA.Multivariate

/-!
Finite exponent-level Cartier support and Frobenius index bookkeeping.
The elliptic parametrization, residue substitution and rational-chart
theorems are proved in writing, not modeled by these declarations.
-/

namespace PGA

def selectRadixTerms {R : Type} (p digit : Nat) (terms : List (Nat × R)) :
    List (Nat × R) :=
  terms.filterMap fun (i, a) => if i % p = digit then some (i / p, a) else none

def shiftExponents {R : Type} (n : Nat) (terms : List (Nat × R)) :
    List (Nat × R) := terms.map (fun (i, a) => (i+n, a))

/-- A monomial shift by a dilated exponent passes through radix sectioning. -/
theorem select_radix_shift {R : Type} (p digit n : Nat) (hp : 0 < p)
    (terms : List (Nat × R)) :
    selectRadixTerms p digit (shiftExponents (p*n) terms) =
      shiftExponents n (selectRadixTerms p digit terms) := by
  induction terms with
  | nil => rfl
  | cons x rest ih =>
    rcases x with ⟨i,a⟩
    by_cases h : i % p = digit
    · simp [selectRadixTerms, shiftExponents, h, Nat.add_mul_mod_self_left,
        Nat.add_mul_div_left _ _ hp] at ih ⊢
      exact ih
    · simp [selectRadixTerms, shiftExponents, h, Nat.add_mul_mod_self_left] at ih ⊢
      exact ih

def repeatRadixDigit (p digit : Nat) : Nat → Nat
  | 0 => 0
  | s+1 => digit + p*repeatRadixDigit p digit s

theorem repeat_radix_odd_identity (m s : Nat) :
    2*repeatRadixDigit (2*m+1) m s + 1 = (2*m+1)^s := by
  induction s with
  | zero => simp [repeatRadixDigit]
  | succ s ih =>
    let p := 2*m+1
    let a := repeatRadixDigit p m s
    change 2*(m+p*a)+1 = p^(s+1)
    calc
      2*(m+p*a)+1 = p*(2*a+1) := by
        simp [Nat.mul_add, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm, p]
        omega
      _ = p*p^s := by rw [show 2*a+1=p^s from ih]
      _ = p^(s+1) := by rw [Nat.pow_succ, Nat.mul_comm]

theorem repeat_radix_tail (p digit s : Nat) (hp : 0 < p) (hd : digit < p) :
    repeatRadixDigit p digit (s+1) / p = repeatRadixDigit p digit s ∧
    repeatRadixDigit p digit (s+1) % p = digit := by
  simp [repeatRadixDigit, Nat.add_mul_mod_self_left, Nat.add_mul_div_left _ _ hp,
    Nat.div_eq_of_lt hd, Nat.mod_eq_of_lt hd]

theorem frobenius_exponent_index (p s k n : Nat) (hp : 1 < p) :
    p^s = p^k*n ↔ k ≤ s ∧ n = p^(s-k) := by
  constructor
  · intro h
    have hpos : 0 < p := by omega
    have hdvd : p^k ∣ p^s := ⟨n,h⟩
    have hle := Nat.le_of_dvd (Nat.pow_pos hpos) hdvd
    have hks : k ≤ s := by
      by_cases hks : k ≤ s
      · exact hks
      · have lt : s < k := by omega
        have hlt : p^s < p^k := Nat.pow_lt_pow_of_lt hp lt
        omega
    have he : p^s = p^k * p^(s-k) := by
      rw [← Nat.pow_add, Nat.add_sub_of_le hks]
    exact ⟨hks, Nat.mul_left_cancel (Nat.pow_pos hpos) (h.symm.trans he)⟩
  · rintro ⟨hle,rfl⟩
    rw [← Nat.pow_add, Nat.add_sub_of_le hle]

end PGA
