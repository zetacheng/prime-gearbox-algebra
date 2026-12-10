import Std.Tactic

namespace PGA

def globalPrimitiveSum (a b : Nat) : Nat := (a + b) / a.gcd b

theorem global_primitive_sum_exact (a b : Nat) :
    globalPrimitiveSum a b * a.gcd b = a + b :=
  Nat.div_mul_cancel (Nat.dvd_add (Nat.gcd_dvd_left a b) (Nat.gcd_dvd_right a b))

theorem global_primitive_sum_scale (a b s : Nat) (ha : 0 < a) (hs : 0 < s) :
    globalPrimitiveSum (s*a) (s*b) = globalPrimitiveSum a b := by
  have hg : 0 < a.gcd b := Nat.gcd_pos_of_pos_left b ha
  apply Nat.mul_right_cancel (Nat.mul_pos hs hg)
  calc
    globalPrimitiveSum (s*a) (s*b) * (s * a.gcd b) = s*a + s*b := by
      rw [← Nat.gcd_mul_left, global_primitive_sum_exact]
    _ = globalPrimitiveSum a b * (s * a.gcd b) := by
      rw [← Nat.mul_add, ← Nat.mul_left_comm, global_primitive_sum_exact]

theorem global_primitive_height_budget (a b : Nat) :
    globalPrimitiveSum a b * a.gcd b ≤ 2 * max a b := by
  rw [global_primitive_sum_exact]
  have h₁ := Nat.le_max_left a b
  have h₂ := Nat.le_max_right a b
  omega

theorem global_signed_height_budget (a b : Int) :
    (a+b).natAbs ≤ 2 * max a.natAbs b.natAbs := by
  have h₁ := Nat.le_max_left a.natAbs b.natAbs
  have h₂ := Nat.le_max_right a.natAbs b.natAbs
  have h₃ := Int.natAbs_add_le a b
  omega

theorem global_unequal_normalized_residue (p x y : Int)
    (hx : p ∣ x) (hy : ¬ p ∣ y) : ¬ p ∣ x + y := by
  intro h
  apply hy
  have r := Int.dvd_sub h hx
  have e : x + y - x = y := by omega
  rwa [e] at r

theorem global_crt_overlap (m n d x r s : Int) (hm : d ∣ m) (hn : d ∣ n)
    (hr : m ∣ x-r) (hs : n ∣ x-s) : d ∣ s-r := by
  have h := Int.dvd_sub (Int.dvd_trans hm hr) (Int.dvd_trans hn hs)
  have e : x - r - (x - s) = s - r := by omega
  rwa [e] at h

theorem global_return_cost (m n e : Nat) (he : 0 < e)
    (hm : m ∣ e) (hn : n ∣ e) : m.lcm n ≤ e :=
  Nat.le_of_dvd he (Nat.lcm_dvd hm hn)

theorem global_three_pow_even_mod_eight (n : Nat) : 3^(2*n) % 8 = 1 := by
  induction n with
  | zero => decide
  | succ n ih =>
    have h : 2*(n+1) = 2*n+2 := by omega
    rw [h, Nat.pow_add, Nat.mul_mod, ih]

theorem global_three_pow_six_mod_seven (n : Nat) : 3^(6*n) % 7 = 1 := by
  induction n with
  | zero => decide
  | succ n ih =>
    have h : 6*(n+1) = 6*n+6 := by omega
    rw [h, Nat.pow_add, Nat.mul_mod, ih]

theorem global_three_odd_of_depth_three (n : Nat) (h : (3^n + 5) % 8 = 0) :
    n % 2 = 1 := by
  have hn := Nat.mod_add_div n 2
  have hc : n % 2 = 0 ∨ n % 2 = 1 := by omega
  rcases hc with hzero | hone
  · have ee : n = 2*(n/2) := by omega
    rw [Nat.add_mod, congrArg (fun t : Nat => 3^t % 8) ee,
      global_three_pow_even_mod_eight] at h
    contradiction
  · exact hone

theorem global_three_seven_requires_two (n : Nat) (h : (3^n + 5) % 7 = 0) :
    n % 6 = 2 := by
  have e := congrArg (fun t : Nat => (3^t+5) % 7) (Nat.mod_add_div n 6)
  change (3^(n%6+6*(n/6))+5)%7 = (3^n+5)%7 at e
  rw [h, Nat.pow_add, Nat.add_mod, Nat.mul_mod, global_three_pow_six_mod_seven] at e
  have hc : n%6=0 ∨ n%6=1 ∨ n%6=2 ∨ n%6=3 ∨ n%6=4 ∨ n%6=5 := by omega
  rcases hc with d | d | d | d | d | d
  all_goals rw [d] at e
  all_goals first | exact d | contradiction

theorem global_three_joint_incompatibility (n : Nat) :
    ¬ ((3^n+5) % 8 = 0 ∧ (3^n+5) % 7 = 0) := by
  intro ⟨ha,hb⟩
  have h₁ := global_three_odd_of_depth_three n ha
  have h₂ := global_three_seven_requires_two n hb
  omega

theorem global_lcm_least_exact (m n : Nat) (hm : 0 < m) (hn : 0 < n) :
    0 < m.lcm n ∧ m ∣ m.lcm n ∧ n ∣ m.lcm n ∧
      ∀ e, 0 < e → m ∣ e → n ∣ e → m.lcm n ≤ e :=
  ⟨Nat.pos_of_ne_zero (Nat.lcm_ne_zero (Nat.ne_of_gt hm) (Nat.ne_of_gt hn)), Nat.dvd_lcm_left m n, Nat.dvd_lcm_right m n,
    fun e he he₁ he₂ => global_return_cost m n e he he₁ he₂⟩

theorem global_square_difference (x : Int) :
    (x+1)^2 - (x-1)^2 = 4*x := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_add, Int.add_mul,
    Int.mul_sub, Int.sub_mul, Int.mul_one, Int.one_mul]
  omega

end PGA
