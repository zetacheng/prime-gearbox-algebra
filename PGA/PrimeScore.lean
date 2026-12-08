import PGA.Digits

namespace PGA

/-- The digit mass of the canonical base-p expansion. -/
def digitSum (p : Nat) (hp : 1 < p) (n : Nat) : Nat :=
  mass (digits p hp n)

/-- Legendre's finite sum of the floors n / p^j for positive j. -/
def legendre (p : Nat) (hp : 1 < p) (n : Nat) : Nat :=
  if _h : n = 0 then 0 else n / p + legendre p hp (n / p)
termination_by n
decreasing_by exact Nat.div_lt_self (Nat.pos_of_ne_zero _h) hp

theorem legendre_eq (p : Nat) (hp : 1 < p) (n : Nat) :
    legendre p hp n = n / p + legendre p hp (n / p) := by
  by_cases hn : n = 0
  · subst n
    rw (occs := .pos [1]) [legendre]
    simp [legendre]
  · rw (occs := .pos [1]) [legendre]
    simp [hn]

theorem digit_legendre (p : Nat) (hp : 1 < p) (n : Nat) :
    digitSum p hp n + (p - 1) * legendre p hp n = n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hn : n = 0
    · subst n
      simp [digitSum, digits, mass, legendre]
    · have hd := ih (n / p) (Nat.div_lt_self (Nat.pos_of_ne_zero hn) hp)
      have he := Nat.mod_add_div n p
      have hp' : p = (p - 1) + 1 := by omega
      have hm : p * (n / p) = (p - 1) * (n / p) + n / p := by
        conv => lhs; rw (occs := .pos [1]) [hp']
        simp [Nat.add_mul]
      unfold digitSum at *
      rw [digits, legendre]
      simp only [hn, dite_false, mass, Nat.mul_add]
      omega

/-- The (p-1)-scaled standard score, in its Legendre form. -/
def primeScore (p : Nat) (hp : 1 < p) (n : Nat) : Nat :=
  (p - 2) * n + (p - 1) * legendre p hp n

theorem primeScore_eq (p : Nat) (hp : 1 < p) (n : Nat) :
    primeScore p hp n + digitSum p hp n = (p - 1) * n := by
  have hn := digit_legendre p hp n
  have h : p - 1 = (p - 2) + 1 := by omega
  calc
    _ = (p - 2) * n + n := by unfold primeScore; omega
    _ = _ := by conv => rhs; rw [h]; simp [Nat.add_mul]

theorem primeScore_le (p : Nat) (hp : 1 < p) (n : Nat) :
    primeScore p hp n ≤ (p - 1) * n := by
  have := primeScore_eq p hp n
  omega

theorem legendre_mono (p : Nat) (hp : 1 < p) {a b : Nat} (hab : a ≤ b) :
    legendre p hp a ≤ legendre p hp b := by
  induction b using Nat.strongRecOn generalizing a with
  | ind b ih =>
    by_cases hb : b = 0
    · have ha : a = b := by omega
      simp [ha]
    · have hdiv : a / p ≤ b / p := (Nat.le_div_iff_mul_le (by omega : 0 < p)).mpr (Nat.le_trans (Nat.div_mul_le_self a p) hab)
      have h := ih (b / p) (Nat.div_lt_self (Nat.pos_of_ne_zero hb) hp) hdiv
      rw (occs := .pos [1]) [legendre_eq p hp a]
      rw (occs := .pos [1]) [legendre_eq p hp b]
      omega

theorem primeScore_mono (p : Nat) (hp : 1 < p) {a b : Nat} (h : a ≤ b) :
    primeScore p hp a ≤ primeScore p hp b :=
  Nat.add_le_add (Nat.mul_le_mul_left _ h) (Nat.mul_le_mul_left _ (legendre_mono p hp h))

theorem primeScore_strict_mono (p : Nat) (hp : 2 < p) {a b : Nat} (h : a < b) :
    primeScore p (by omega) a < primeScore p (by omega) b := by
  have hl := legendre_mono p (by omega) (Nat.le_of_lt h)
  have hm := Nat.mul_le_mul_left (p - 1) hl
  have hh := Nat.mul_lt_mul_of_pos_left h (by omega : 0 < p - 2)
  unfold primeScore
  omega

theorem binary_score_plateau (k : Nat) :
    primeScore 2 (by decide) (2 * k + 1) = primeScore 2 (by decide) (2 * k) := by
  unfold primeScore
  rw [legendre_eq 2 (by decide) (2 * k + 1), legendre_eq 2 (by decide) (2 * k)]
  have ha : (2 * k + 1) / 2 = k := by omega
  have hb : 2 * k / 2 = k := by omega
  rw [ha, hb]
  simp

theorem floor_add_le (p a b : Nat) (hp : 0 < p) :
    a / p + b / p ≤ (a + b) / p := by
  apply (Nat.le_div_iff_mul_le hp).mpr
  have ha := Nat.mod_add_div a p
  have hb := Nat.mod_add_div b p
  rw [Nat.add_mul, Nat.mul_comm (a / p), Nat.mul_comm (b / p)]
  omega

theorem legendre_superadd (p : Nat) (hp : 1 < p) (a b : Nat) :
    legendre p hp a + legendre p hp b ≤ legendre p hp (a + b) := by
  suffices h : ∀ n a b : Nat, a + b = n →
      legendre p hp a + legendre p hp b ≤ legendre p hp n by
    exact h _ a b rfl
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro a b he
    by_cases hn : n = 0
    · have ha : a = 0 := by omega
      have hb : b = 0 := by omega
      simp [ha, hb, hn, legendre]
    · have hdiv : a / p + b / p ≤ n / p := he ▸ floor_add_le p a b (by omega)
      have hn' : n / p < n := Nat.div_lt_self (Nat.pos_of_ne_zero hn) hp
      have hrec := ih (a / p + b / p) (Nat.lt_of_le_of_lt hdiv hn') _ _ rfl
      have hmono := legendre_mono p hp hdiv
      rw (occs := .pos [1]) [legendre_eq p hp a]
      rw (occs := .pos [1]) [legendre_eq p hp b]
      rw (occs := .pos [1]) [legendre_eq p hp n]
      omega

theorem primeScore_superadd (p : Nat) (hp : 1 < p) (a b : Nat) :
    primeScore p hp a + primeScore p hp b ≤ primeScore p hp (a + b) := by
  have h := Nat.mul_le_mul_left (p - 1) (legendre_superadd p hp a b)
  simp only [primeScore, Nat.mul_add] at *
  omega

theorem score_carry_identity (p : Nat) (hp : 1 < p) (a b : Nat) :
    primeScore p hp (a + b) + digitSum p hp (a + b) =
      primeScore p hp a + primeScore p hp b + digitSum p hp a + digitSum p hp b := by
  have ha := primeScore_eq p hp a
  have hb := primeScore_eq p hp b
  rw [primeScore_eq, Nat.mul_add]
  omega

end PGA
