import PGA.Interference

namespace PGA

/-- Transport row measurements by a sum-preserving operation permutation. -/
theorem exponent_transport {I J : Type} (ops : List J) (A : I → J → Nat)
    (r : J → J) (s : I → I) (q : J → Nat)
    (hsum : ∀ f : J → Nat, total ops (fun j => f (r j)) = total ops f)
    (hA : ∀ i j, A i j = A (s i) (r j)) (i : I) :
    total ops (fun j => A i j * q (r j)) = total ops (fun j => A (s i) j * q j) := by
  rw [← hsum (fun j => A (s i) j * q j)]
  apply congrArg (total ops)
  funext j
  rw [hA i j]

theorem fixed_target_transport {I J : Type} (ops : List J) (A : I → J → Nat)
    (r : J → J) (s : I → I) (q : J → Nat) (mu : I → Nat)
    (hsum : ∀ f : J → Nat, total ops (fun j => f (r j)) = total ops f)
    (hA : ∀ i j, A i j = A (s i) (r j)) (hmu : ∀ i, mu (s i) = mu i)
    (hq : ∀ i, total ops (fun j => A i j * q j) = mu i) :
    ∀ i, total ops (fun j => A i j * q (r j)) = mu i := by
  intro i
  rw [exponent_transport ops A r s q hsum hA i, hq, hmu]

theorem nat_orbit_sum (size contribution : Nat) :
    (List.replicate size contribution).sum = size * contribution := by
  induction size with
  | zero => simp
  | succ size ih =>
    simp [List.replicate_succ, ih, Nat.add_mul, Nat.add_comm]

/-- Finite modular version of the separated-layer argument, on integral representatives. -/
theorem orbit_layer_exact (p h orbitProduct remainder : Nat)
    (hl : orbitProduct % p^h = 0) (ht : orbitProduct % p^(h+1) ≠ 0)
    (hr : remainder % p^(h+1) = 0) :
    p^h ∣ orbitProduct + remainder ∧ ¬ p^(h+1) ∣ orbitProduct + remainder := by
  have hh : p^h ∣ p^(h+1) := ⟨p, Nat.pow_succ p h⟩
  have hsmall : p^h ∣ remainder := Nat.dvd_trans hh (Nat.dvd_iff_mod_eq_zero.mpr hr)
  apply modular_depth_certificate
  · apply Nat.dvd_iff_mod_eq_zero.mp
    exact Nat.dvd_add (Nat.dvd_iff_mod_eq_zero.mpr hl) hsmall
  · rw [Nat.add_mod, hr, Nat.add_zero, Nat.mod_mod]
    exact ht

theorem no_adjacent_negative (a2 n1 n2 c1 c3 a3 : Int)
    (ha : 3 * n2 ≤ a2) (hc : n1 ≤ 3 * c1) (hc3 : 0 ≤ c3) (ha3 : 0 ≤ a3) :
    0 ≤ a2 - n1 + c3 ∨ 0 ≤ a3 - n2 + c1 := by
  omega

theorem digitSum_step (p : Nat) (hp : 1 < p) (n : Nat) :
    digitSum p hp n = n % p + digitSum p hp (n / p) := by
  by_cases h : n = 0
  · subst n
    simp [digitSum, digits, mass]
  · unfold digitSum
    rw (occs := .pos [1]) [digits]
    simp [h, mass]

theorem digit_complement (p : Nat) (hp : 1 < p) (t n : Nat) (hn : n < p^t) :
    digitSum p hp n + digitSum p hp (p^t - 1 - n) = (p - 1) * t := by
  induction t generalizing n with
  | zero =>
    have hz : n = 0 := by simpa using hn
    simp [hz, digitSum, digits, mass]
  | succ t ih =>
    have hpos : 0 < p := by omega
    have hpow : 0 < p^t := Nat.pow_pos hpos
    have hm := Nat.mod_add_div n p
    have hr := Nat.mod_lt n hpos
    have hbound : n / p < p^t := by
      apply (Nat.div_lt_iff_lt_mul hpos).mpr
      simpa [Nat.pow_succ] using hn
    have hd : p^t = (p^t - 1 - n / p) + n / p + 1 := by omega
    have hpm : p = (p - 1 - n % p) + n % p + 1 := by omega
    have hx : p^(t+1) - 1 - n =
        (p - 1 - n % p) + p * (p^t - 1 - n / p) := by
      have he : p^(t+1) = p * (p^t - 1 - n/p) + p * (n/p) + p := by
        calc
          _ = p * p^t := by rw [Nat.pow_succ, Nat.mul_comm]
          _ = _ := by
            conv => lhs; rw [hd]
            simp [Nat.mul_add, Nat.add_assoc]
      omega
    have hdigit : p - 1 - n % p < p := by omega
    have hmod : (p^ (t+1) - 1 - n) % p = p - 1 - n % p := by
      rw [hx, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hdigit]
    have hdiv : (p^ (t+1) - 1 - n) / p = p^t - 1 - n / p := by
      rw [hx, Nat.add_mul_div_left _ _ hpos, Nat.div_eq_of_lt hdigit, Nat.zero_add]
    have z := ih (n/p) hbound
    rw [digitSum_step p hp n, digitSum_step p hp (p^(t+1)-1-n), hmod, hdiv,
      Nat.mul_succ]
    omega

/-- Comparing the proved shell losses gives separation for the uniform threshold. -/
theorem ternary_loss_separation (t : Nat) (ht : 9 ≤ t) :
    4*t+14+4 ≤ 6*t ∧ 4*t+14+4 ≤ 4*t+24 := by
  omega

theorem orbit_factor_dvd (orbitSize stabilizerSize groupSize : Nat)
    (h : groupSize = orbitSize * stabilizerSize) : orbitSize ∣ groupSize :=
  ⟨stabilizerSize, h⟩

/-- Exact equality of orbit sums across two equal-cardinality presentations. -/
theorem orbit_reindex_sum (a b x : Nat) (h : a = b) :
    (List.replicate a x).sum = (List.replicate b x).sum := by
  rw [h]

end PGA
