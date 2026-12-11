import PGA.PrimeScore

namespace PGA

def factN : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * factN n

/-- Product of the members of [1,n] not divisible by p. -/
def restrictedFact (p : Nat) : Nat → Nat
  | 0 => 1
  | n + 1 => (if (n + 1) % p = 0 then 1 else n + 1) * restrictedFact p n

theorem factorial_split (p : Nat) (n : Nat) :
    factN n = restrictedFact p n * p ^ (n / p) * factN (n / p) := by
  induction n with
  | zero => simp [factN, restrictedFact]
  | succ n ih =>
    by_cases hn : (n + 1) % p = 0
    · have hd := Nat.succ_div_of_mod_eq_zero hn
      have he : n + 1 = p * (n / p + 1) := by
        have hm := Nat.mod_add_div (n + 1) p
        simpa [hn, hd] using hm.symm
      simp only [factN, restrictedFact, hn, if_true, Nat.one_mul, hd, Nat.pow_succ]
      calc
        (n + 1) * factN n =
            (p * (n / p + 1)) * (restrictedFact p n * p ^ (n / p) * factN (n / p)) :=
          by rw [he, ih]
        _ = _ := by ac_rfl
    · have hd := Nat.succ_div_of_mod_ne_zero hn
      simp only [factN, restrictedFact, hn, if_false, hd]
      rw [ih]
      ac_rfl

/-- Exact factorial part after removing the Legendre power. -/
def factorialUnit (p : Nat) (hp : 1 < p) (n : Nat) : Nat :=
  if _h : n = 0 then 1 else restrictedFact p n * factorialUnit p hp (n / p)
termination_by n
decreasing_by exact Nat.div_lt_self (Nat.pos_of_ne_zero _h) hp

theorem factorialUnit_eq (p : Nat) (hp : 1 < p) (n : Nat) :
    factorialUnit p hp n = restrictedFact p n * factorialUnit p hp (n / p) := by
  by_cases hn : n = 0
  · subst n
    rw (occs := .pos [1]) [factorialUnit]
    simp [restrictedFact, factorialUnit]
  · rw (occs := .pos [1]) [factorialUnit]
    simp [hn]

theorem factorial_factor (p : Nat) (hp : 1 < p) (n : Nat) :
    factN n = p ^ legendre p hp n * factorialUnit p hp n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hn : n = 0
    · subst n
      simp [factN, legendre, factorialUnit]
    · have hf := ih (n / p) (Nat.div_lt_self (Nat.pos_of_ne_zero hn) hp)
      calc
        _ = restrictedFact p n * p ^ (n / p) * factN (n / p) := factorial_split p n
        _ = p ^ legendre p hp n * factorialUnit p hp n := by
          rw [legendre_eq p hp n, factorialUnit_eq p hp n, hf, Nat.pow_add]
          ac_rfl

theorem factorialUnit_mod (p : Nat) (hp : 1 < p) (n modulus : Nat) :
    factorialUnit p hp n % modulus =
      ((restrictedFact p n % modulus) * (factorialUnit p hp (n / p) % modulus)) % modulus := by
  rw (occs := .pos [1]) [factorialUnit_eq p hp n]
  exact Nat.mul_mod _ _ _

end PGA
