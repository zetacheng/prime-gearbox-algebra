import PGA.PrimeScore

/-!
List-indexed resource inequalities and additive feasibility. Real relaxation, strong LP duality, the asymptotic envelope and the geometric determinant transfer are written results.
-/

namespace PGA

/-- Sum over an explicitly listed index set. -/
def total {I : Type} (indices : List I) (f : I → Nat) : Nat :=
  (indices.map f).sum

theorem total_mono {I : Type} (indices : List I) {f g : I → Nat}
    (h : ∀ i ∈ indices, f i ≤ g i) : total indices f ≤ total indices g := by
  induction indices with
  | nil => simp [total]
  | cons i is ih =>
    exact Nat.add_le_add (h i (by simp)) (ih (fun j hj => h j (by simp [hj])))

theorem term_le_total {I : Type} (indices : List I) (f : I → Nat) {i : I}
    (hi : i ∈ indices) : f i ≤ total indices f := by
  induction indices with
  | nil => simp at hi
  | cons j js ih =>
    rcases List.mem_cons.mp hi with rfl | hj
    · simp [total]
    · have := ih hj
      change f i ≤ f j + total js f
      omega

theorem total_add {I : Type} (indices : List I) (f g : I → Nat) :
    total indices (fun i => f i + g i) = total indices f + total indices g := by
  induction indices with
  | nil => rfl
  | cons i is ih =>
    change f i + g i + total is (fun j => f j + g j) =
      f i + total is f + (g i + total is g)
    rw [ih]
    omega

theorem total_factor {I : Type} (indices : List I) (k : Nat) (f : I → Nat) :
    total indices (fun i => k * f i) = k * total indices f := by
  induction indices with
  | nil => simp [total]
  | cons i is ih =>
    change k * f i + total is (fun j => k * f j) = k * (f i + total is f)
    rw [ih, Nat.mul_add]

theorem total_comm {I J : Type} (is : List I) (js : List J) (f : I → J → Nat) :
    total is (fun i => total js (f i)) =
      total js (fun j => total is (fun i => f i j)) := by
  induction is with
  | nil =>
    induction js with
    | nil => rfl
    | cons j js ih => simpa [total] using ih
  | cons i is ih =>
    change total js (f i) + total is (fun k => total js (f k)) =
      total js (fun j => f i j + total is (fun k => f k j))
    rw [total_add, ih]

/-- Feasibility for a resource matrix, with natural operation counts. -/
def feasible {I J : Type} (ops : List J) (M : I → J → Nat)
    (capacity : I → Nat) (q : J → Nat) : Prop :=
  ∀ i, total ops (fun j => M i j * q j) ≤ capacity i

theorem zero_feasible {I J : Type} (ops : List J) (M : I → J → Nat)
    (b : I → Nat) : feasible ops M b (fun _ => 0) := by
  intro i
  induction ops with
  | nil => exact Nat.zero_le _
  | cons j js ih => simpa [total] using ih

theorem feasible_coordinate_bound {I J : Type} (ops : List J) (M : I → J → Nat)
    (b : I → Nat) {q : J → Nat} (hq : feasible ops M b q) {j : J} (hj : j ∈ ops)
    {i : I} (hpos : 0 < M i j) : q j ≤ b i / M i j := by
  apply (Nat.le_div_iff_mul_le hpos).mpr
  rw [Nat.mul_comm]
  exact Nat.le_trans (term_le_total ops (fun k => M i k * q k) hj) (hq i)

theorem feasible_add {I J : Type} (ops : List J) (M : I → J → Nat)
    {b c : I → Nat} {q r : J → Nat} (hq : feasible ops M b q) (hr : feasible ops M c r) :
    feasible ops M (fun i => b i + c i) (fun j => q j + r j) := by
  intro i
  simp only [Nat.mul_add, total_add]
  exact Nat.add_le_add (hq i) (hr i)

theorem joint_score_le {J : Type} (p : Nat) (hp : 1 < p) (ops : List J)
    {q c : J → Nat} (h : ∀ j ∈ ops, q j ≤ c j) :
    total ops (fun j => primeScore p hp (q j)) ≤
      total ops (fun j => primeScore p hp (c j)) :=
  total_mono ops (fun j hj => primeScore_mono p hp (h j hj))

theorem total_eq_iff {I : Type} (indices : List I) {f g : I → Nat}
    (hle : ∀ i ∈ indices, f i ≤ g i) :
    total indices f = total indices g ↔ ∀ i ∈ indices, f i = g i := by
  induction indices with
  | nil => simp [total]
  | cons i is ih =>
    have hi := hle i (by simp)
    have ht : ∀ j ∈ is, f j ≤ g j := fun j hj => hle j (by simp [hj])
    have hsum := total_mono is ht
    change (f i + total is f = g i + total is g) ↔ _
    constructor
    · intro h j hj
      rcases List.mem_cons.mp hj with rfl | hj
      · omega
      · exact (ih ht).mp (by omega) j hj
    · intro h
      rw [h i (by simp), (ih ht).mpr (fun j hj => h j (by simp [hj]))]

theorem joint_score_eq_iff {J : Type} (p : Nat) (hp : 1 < p) (ops : List J)
    {q c : J → Nat} (h : ∀ j ∈ ops, q j ≤ c j) :
    total ops (fun j => primeScore p hp (q j)) =
      total ops (fun j => primeScore p hp (c j)) ↔
        ∀ j ∈ ops, primeScore p hp (q j) = primeScore p hp (c j) :=
  total_eq_iff ops (fun j hj => primeScore_mono p hp (h j hj))

theorem total_score_digit_identity {J : Type} (p : Nat) (hp : 1 < p) (ops : List J)
    (q : J → Nat) :
    total ops (fun j => primeScore p hp (q j)) + total ops (fun j => digitSum p hp (q j)) =
      (p - 1) * total ops q := by
  rw [← total_add, ← total_factor]
  apply congrArg (total ops)
  funext j
  exact primeScore_eq p hp (q j)

/-- Arithmetic part of a scale bound given independent rounding and digit bounds. -/
theorem score_from_rounding {J : Type} (p : Nat) (hp : 1 < p) (ops : List J)
    (q : J → Nat) (target rounding digitsBound : Nat)
    (hround : target ≤ (p - 1) * total ops q + rounding)
    (hdigit : total ops (fun j => digitSum p hp (q j)) ≤ digitsBound) :
    target ≤ total ops (fun j => primeScore p hp (q j)) + rounding + digitsBound := by
  have he := total_score_digit_identity p hp ops q
  omega

/-- Rational prices with common positive denominator d. Bounds are cross multiplied. -/
theorem price_certificate {I J : Type} (p : Nat) (hp : 1 < p)
    (rows : List I) (ops : List J) (M : I → J → Nat)
    (b : I → Nat) (q : J → Nat) (price : I → Nat) (d : Nat)
    (hq : feasible ops M b q)
    (hprice : ∀ j ∈ ops, d ≤ total rows (fun i => price i * M i j)) :
    d * total ops (fun j => primeScore p hp (q j)) ≤
      (p - 1) * total rows (fun i => price i * b i) := by
  have hcount : d * total ops q ≤ total rows (fun i => price i * b i) := by
    rw [← total_factor]
    calc
      total ops (fun j => d * q j) ≤
          total ops (fun j => total rows (fun i => price i * (M i j * q j))) := by
        apply total_mono
        intro j hj
        calc
          d * q j ≤ total rows (fun i => price i * M i j) * q j :=
            Nat.mul_le_mul_right _ (hprice j hj)
          _ = _ := by
            rw [Nat.mul_comm, ← total_factor]
            apply congrArg (total rows)
            funext i
            ac_rfl
      _ = total rows (fun i => total ops (fun j => price i * (M i j * q j))) :=
        total_comm ops rows _
      _ ≤ _ := by
        apply total_mono
        intro i _
        rw [total_factor]
        exact Nat.mul_le_mul_left _ (hq i)
  calc
    _ ≤ d * ((p - 1) * total ops q) :=
      Nat.mul_le_mul_left _ (by
        rw [← total_factor]
        exact total_mono ops (fun j _ => primeScore_le p hp (q j)))
    _ = (p - 1) * (d * total ops q) := Nat.mul_left_comm _ _ _
    _ ≤ _ := Nat.mul_le_mul_left _ hcount

/-- All natural vectors of dimension n with a uniform coordinate bound. -/
def capacityBox (bound : Nat) : (n : Nat) → List (Fin n → Nat)
  | 0 => [fun i => Fin.elim0 i]
  | n + 1 => (List.range (bound + 1)).flatMap fun a =>
      (capacityBox bound n).map fun v => Fin.cases a v

theorem mem_capacityBox (bound : Nat) (n : Nat) (q : Fin n → Nat) :
    q ∈ capacityBox bound n ↔ ∀ j, q j ≤ bound := by
  induction n with
  | zero =>
    have he : q = fun i => Fin.elim0 i := funext fun i => Fin.elim0 i
    simp [capacityBox, he, Fin.elim0]
    intro j
    exact Fin.elim0 j
  | succ n ih =>
    constructor
    · intro h j
      rw [capacityBox, List.mem_flatMap] at h
      obtain ⟨a, ha, h⟩ := h
      obtain ⟨v, hv, rfl⟩ := List.mem_map.mp h
      refine Fin.cases ?_ (fun k => ?_) j
      · simpa using Nat.le_of_lt_succ (List.mem_range.mp ha)
      · simpa using (ih v).mp hv k
    · intro h
      rw [capacityBox, List.mem_flatMap]
      refine ⟨q 0, List.mem_range.mpr (Nat.lt_succ_of_le (h 0)), List.mem_map.mpr ?_⟩
      refine ⟨fun j => q j.succ, (ih _).mpr (fun j => h j.succ), ?_⟩
      funext j
      refine Fin.cases ?_ (fun _ => ?_) j <;> simp

theorem feasible_mem_box {I : Type} {n : Nat} (ops : List (Fin n)) (M : I → Fin n → Nat)
    (b : I → Nat) (bound : Nat) (q : Fin n → Nat)
    (hops : ∀ j, j ∈ ops) (hrows : ∀ j, ∃ i, 0 < M i j ∧ b i ≤ bound)
    (hq : feasible ops M b q) : q ∈ capacityBox bound n := by
  apply (mem_capacityBox bound n q).mpr
  intro j
  obtain ⟨i, hi, hbi⟩ := hrows j
  exact Nat.le_trans (feasible_coordinate_bound ops M b hq (hops j) hi)
    (Nat.le_trans (Nat.div_le_self _ _) hbi)

/-- One-step transport. A permutation of finite listings supplies the sum hypothesis. -/
theorem transport_feasible {I J : Type} (ops : List J) (M : I → J → Nat)
    (b : I → Nat) (r : J → J) (s : I → I) (q : J → Nat)
    (hsum : ∀ f : J → Nat, total ops (fun j => f (r j)) = total ops f)
    (hM : ∀ i j, M i j = M (s i) (r j)) (hb : ∀ i, b (s i) = b i)
    (hq : feasible ops M b q) :
    feasible ops M b (fun j => q (r j)) := by
  intro i
  have he : (fun j => M i j * q (r j)) = fun j => M (s i) (r j) * q (r j) :=
    funext fun j => congrArg (· * q (r j)) (hM i j)
  rw [he, hsum (fun j => M (s i) j * q j), ← hb i]
  exact hq (s i)

theorem transport_score {J : Type} (ops : List J) (p : Nat) (hp : 1 < p)
    (r : J → J) (q : J → Nat)
    (hsum : ∀ f : J → Nat, total ops (fun j => f (r j)) = total ops f) :
    total ops (fun j => primeScore p hp (q (r j))) =
      total ops (fun j => primeScore p hp (q j)) :=
  hsum (fun j => primeScore p hp (q j))

end PGA
