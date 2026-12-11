import Std

/-!
Finite carry relation, termination, confluence, canonical representatives and normalized operations are kernel-checked. The completed p-adic model and the semiring isomorphism as a bundled object are separate written statements.
-/

namespace PGA

/-- Least significant coefficient first. -/
def weight (b : Nat) : List Nat → Nat
  | [] => 0
  | a :: as => a + b * weight b as

def mass : List Nat → Nat
  | [] => 0
  | a :: as => a + mass as

/-- Padding removal is explicit so each finite polynomial has one list representation. -/
inductive Step (b : Nat) : List Nat → List Nat → Prop
  | carry (a c : Nat) (as : List Nat) :
      Step b ((a + b) :: c :: as) (a :: (c + 1) :: as)
  | extend (a : Nat) : Step b [a + b] [a, 1]
  | trim : Step b [0] []
  | under (a : Nat) {xs ys : List Nat} : Step b xs ys → Step b (a :: xs) (a :: ys)

theorem step_weight {b : Nat} {xs ys : List Nat} (h : Step b xs ys) :
    weight b xs = weight b ys := by
  induction h <;> simp [weight, *, Nat.mul_add, Nat.add_comm, Nat.add_left_comm] <;> omega

def potential (xs : List Nat) : Nat := 2 * mass xs + xs.length

theorem step_decreases {b : Nat} (hb : 1 < b) {xs ys : List Nat} (h : Step b xs ys) :
    potential ys < potential xs := by
  induction h <;> simp [potential, mass] at * <;> omega

theorem carry_wellFounded {b : Nat} (hb : 1 < b) :
    WellFounded (fun x y => Step b y x) :=
  Subrelation.wf (fun h => step_decreases hb h) (measure potential).wf

/-- A canonical list has bounded digits and no most-significant zero. -/
def Canonical (b : Nat) : List Nat → Prop
  | [] => True
  | a :: as => a < b ∧ (as = [] → 0 < a) ∧ Canonical b as

theorem canonical_iff_irreducible {b : Nat} {xs : List Nat} :
    Canonical b xs ↔ ∀ ys, ¬ Step b xs ys := by
  induction xs with
  | nil =>
    constructor
    · intro _ _ h
      cases h
    · intro _
      trivial
  | cons a as ih =>
    constructor
    · intro hc ys h
      have ⟨ha, hz, ht⟩ := hc
      cases h with
      | carry => omega
      | extend => omega
      | trim => exact (Nat.lt_irrefl 0) (hz rfl)
      | under _ hh => exact ih.mp ht _ hh
    · intro h
      refine ⟨?_, ?_, ih.mpr (fun ys hh => h _ (.under a hh))⟩
      · apply Classical.byContradiction
        intro hb
        have ha : a - b + b = a := by omega
        cases as with
        | nil => exact h _ (ha ▸ Step.extend (b := b) (a - b))
        | cons c cs => exact h _ (ha ▸ Step.carry (b := b) (a - b) c cs)
      · intro he
        subst as
        cases a with
        | zero => exact False.elim (h [] .trim)
        | succ a => omega

theorem canonical_weight_zero {b : Nat} (hb : 0 < b) {xs : List Nat}
    (h : Canonical b xs) (hw : weight b xs = 0) : xs = [] := by
  induction xs with
  | nil => rfl
  | cons a as ih =>
    have ⟨_, hz, ht⟩ := h
    have hsum : a + b * weight b as = 0 := hw
    have ha : a = 0 := by omega
    have htail : weight b as = 0 := by
      have hm : b * weight b as = 0 := by omega
      exact (Nat.mul_eq_zero.mp hm).resolve_left (Nat.ne_of_gt hb)
    exact False.elim (by have := hz (ih ht htail); omega)

theorem cons_mod {a b : Nat} (ha : a < b) (as : List Nat) :
    weight b (a :: as) % b = a := by
  simp [weight, Nat.mod_eq_of_lt ha]

theorem cons_div {a b : Nat} (ha : a < b) (as : List Nat) :
    weight b (a :: as) / b = weight b as := by
  have hb : 0 < b := by omega
  simp [weight, Nat.add_mul_div_left _ _ hb, Nat.div_eq_of_lt ha]

theorem canonical_unique {b : Nat} (hb : 0 < b) {xs ys : List Nat}
    (hx : Canonical b xs) (hy : Canonical b ys) (heq : weight b xs = weight b ys) :
    xs = ys := by
  induction xs generalizing ys with
  | nil => exact (canonical_weight_zero hb hy heq.symm).symm
  | cons a as ih =>
    cases ys with
    | nil => exact canonical_weight_zero hb hx heq
    | cons c cs =>
      have ⟨ha, _, ht⟩ := hx
      have ⟨hc, _, hu⟩ := hy
      have hm : weight b (a :: as) % b = weight b (c :: cs) % b := congrArg (· % b) heq
      have hd : weight b (a :: as) / b = weight b (c :: cs) / b := congrArg (· / b) heq
      rw [cons_mod ha, cons_mod hc] at hm
      rw [cons_div ha, cons_div hc] at hd
      rw [hm, ih ht hu hd]

def digits (b : Nat) (hb : 1 < b) (n : Nat) : List Nat :=
  if _h : n = 0 then [] else n % b :: digits b hb (n / b)
termination_by n
decreasing_by exact Nat.div_lt_self (Nat.pos_of_ne_zero _h) hb

theorem digits_spec (b : Nat) (hb : 1 < b) (n : Nat) :
    Canonical b (digits b hb n) ∧ weight b (digits b hb n) = n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    rw [digits]
    split
    · next h => simp [Canonical, weight, h]
    · next h =>
      have ht := ih (n / b) (Nat.div_lt_self (Nat.pos_of_ne_zero h) hb)
      have hs := Nat.mod_add_div n b
      refine ⟨⟨Nat.mod_lt _ (by omega), ?_, ht.1⟩, ?_⟩
      · intro hnil
        have hd : n / b = 0 := ht.2.symm.trans (congrArg (weight b) hnil)
        simpa [hd, Nat.pos_of_ne_zero h] using (show 0 < n % b + b * (n / b) by omega)
      · simpa [weight, ht.2] using hs

def normalize (b : Nat) (hb : 1 < b) (xs : List Nat) : List Nat :=
  digits b hb (weight b xs)

inductive Reaches (b : Nat) : List Nat → List Nat → Prop
  | refl (xs : List Nat) : Reaches b xs xs
  | step {xs ys zs : List Nat} : Step b xs ys → Reaches b ys zs → Reaches b xs zs

theorem reaches_weight {b : Nat} {xs ys : List Nat} (h : Reaches b xs ys) :
    weight b xs = weight b ys := by
  induction h with
  | refl => rfl
  | step h _ ih => exact (step_weight h).trans ih

theorem reaches_normalize (b : Nat) (hb : 1 < b) (xs : List Nat) :
    Reaches b xs (normalize b hb xs) := by
  induction xs using (carry_wellFounded hb).induction with
  | h xs ih =>
    by_cases hc : Canonical b xs
    · have h := canonical_unique (by omega) hc (digits_spec b hb (weight b xs)).1
          (digits_spec b hb (weight b xs)).2.symm
      have hn : normalize b hb xs = xs := h.symm
      rw [hn]
      exact .refl xs
    · have he : ∃ ys, Step b xs ys := by
        apply Classical.byContradiction
        intro hn
        apply hc
        exact canonical_iff_irreducible.mpr (fun ys hh => hn ⟨ys, hh⟩)
      obtain ⟨ys, hs⟩ := he
      have hr := Reaches.step hs (ih ys hs)
      simpa [normalize, step_weight hs] using hr

theorem confluence {b : Nat} (hb : 1 < b) {xs ys zs : List Nat}
    (hy : Reaches b xs ys) (hz : Reaches b xs zs) :
    ∃ t, Reaches b ys t ∧ Reaches b zs t := by
  refine ⟨normalize b hb xs, ?_, ?_⟩
  · simpa [normalize, ← reaches_weight hy] using reaches_normalize b hb ys
  · simpa [normalize, ← reaches_weight hz] using reaches_normalize b hb zs

/-- Two configurations represent the same value exactly when they have a common reduct. -/
theorem common_reduct_iff {b : Nat} (hb : 1 < b) (xs ys : List Nat) :
    (∃ zs, Reaches b xs zs ∧ Reaches b ys zs) ↔ weight b xs = weight b ys := by
  constructor
  · intro ⟨_, hx, hy⟩
    exact (reaches_weight hx).trans (reaches_weight hy).symm
  · intro h
    refine ⟨normalize b hb xs, reaches_normalize b hb xs, ?_⟩
    simpa [normalize, h] using reaches_normalize b hb ys

def add : List Nat → List Nat → List Nat
  | [], ys => ys
  | xs, [] => xs
  | a :: as, c :: cs => (a + c) :: add as cs

def mul : List Nat → List Nat → List Nat
  | [], _ => []
  | a :: as, ys => add (ys.map (a * ·)) (0 :: mul as ys)

theorem weight_add (b : Nat) (xs ys : List Nat) :
    weight b (add xs ys) = weight b xs + weight b ys := by
  induction xs generalizing ys with
  | nil => simp [add, weight]
  | cons a as ih =>
    cases ys with
    | nil => simp [add, weight]
    | cons c cs => simp [add, weight, ih, Nat.mul_add]; omega

theorem weight_scale (b a : Nat) (ys : List Nat) :
    weight b (ys.map (a * ·)) = a * weight b ys := by
  induction ys with
  | nil => simp [weight]
  | cons c cs ih => simp [weight, ih, Nat.mul_add, Nat.mul_left_comm]

theorem weight_mul (b : Nat) (xs ys : List Nat) :
    weight b (mul xs ys) = weight b xs * weight b ys := by
  induction xs with
  | nil => simp [mul, weight]
  | cons a as ih =>
    simp [mul, weight_add, weight_scale, weight, ih, Nat.add_mul, Nat.mul_assoc]

theorem normalize_add (b : Nat) (hb : 1 < b) (xs ys : List Nat) :
    normalize b hb (add xs ys) =
      normalize b hb (add (normalize b hb xs) (normalize b hb ys)) := by
  simp [normalize, weight_add, (digits_spec b hb _).2]

theorem normalize_mul (b : Nat) (hb : 1 < b) (xs ys : List Nat) :
    normalize b hb (mul xs ys) =
      normalize b hb (mul (normalize b hb xs) (normalize b hb ys)) := by
  simp [normalize, weight_mul, (digits_spec b hb _).2]

end PGA
