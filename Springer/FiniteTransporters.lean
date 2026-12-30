import Mathlib

/-! Kernel certificates for the auxiliary Shalom–Willis bounded-denominator
question. These are abstract finite-orbit and transporter lemmas, not a
resolution of Springer 19.79. -/

namespace Springer.FiniteTransporters

variable {G X : Type*} [Group G] [MulAction G X]

/-- One step from a finite collection of states along any of finitely
many cyclic factors still has finitely many reachable states. -/
def step (A : Finset G) (S : Set X) : Set X :=
  {y | ∃ a ∈ A, ∃ x ∈ S, ∃ n : ℤ, a ^ n • x = y}

theorem finite_step (A : Finset G) (S : Set X) (hS : S.Finite)
    (hfin : ∀ a ∈ A, ∀ x : X, (Set.range fun n : ℤ => a ^ n • x).Finite) :
    (step A S).Finite := by
  classical
  have heq : step A S =
      ⋃ a ∈ (A : Set G), ⋃ x ∈ S, Set.range (fun n : ℤ => a ^ n • x) := by
    ext y
    simp [step]
  rw [heq]
  exact A.finite_toSet.biUnion (fun a ha =>
    hS.biUnion (fun x hx => hfin a ha x))

/-- Even when ambient coset space is infinite, bounded-length paths
using finitely many locally finite cyclic actions visit finitely many states. -/
def reachable (A : Finset G) (o : X) : ℕ → Set X
  | 0 => {o}
  | k + 1 => reachable A o k ∪ step A (reachable A o k)

theorem finite_reachable (A : Finset G) (o : X)
    (hfin : ∀ a ∈ A, ∀ x : X, (Set.range fun n : ℤ => a ^ n • x).Finite)
    (k : ℕ) : (reachable A o k).Finite := by
  induction k with
  | zero => simp [reachable]
  | succ k ih =>
    exact ih.union (finite_step A _ ih hfin)

/-- A representative of a state and an individual transporter correct
the step into the stabilizer of the base point. -/
theorem corrected_step (o : X) (r : X → G)
    (hr : ∀ x, r x • o = x) {a : G} {x y : X} {n : ℤ}
    (h : a ^ n • x = y) :
    ((r y)⁻¹ * a ^ n * r x) • o = o := by
  rw [mul_smul, hr, mul_smul, h]
  calc
    (r y)⁻¹ • y = (r y)⁻¹ • (r y • o) :=
      congrArg (fun z : X => (r y)⁻¹ • z) (hr y).symm
    _ = o := inv_smul_smul _ _

/-- For a fixed transition x→y by powers of a, correction lies in
one cyclic coset: the difference with a chosen transporter is a
conjugated power fixing the basepoint. -/
theorem corrected_step_factor (o : X) (r : X → G)
    (hr : ∀ x, r x • o = x) {a : G} {x y : X} {n m : ℤ}
    (hn : a ^ n • x = y) (hm : a ^ m • x = y) :
    ((r x)⁻¹ * a ^ (n - m) * r x) • o = o ∧
      (r y)⁻¹ * a ^ n * r x =
        ((r y)⁻¹ * a ^ m * r x) * ((r x)⁻¹ * a ^ (n - m) * r x) := by
  constructor
  · have hpow : a ^ (n - m) = (a ^ m)⁻¹ * a ^ n := by
      rw [← zpow_neg, ← zpow_add]
      congr 1 <;> omega
    rw [hpow]
    simp only [mul_smul]
    rw [hr, hn]
    have hx : (a ^ m)⁻¹ • y = x := by
      calc
        _ = (a ^ m)⁻¹ • (a ^ m • x) :=
          congrArg (fun z : X => (a ^ m)⁻¹ • z) hm.symm
        _ = x := inv_smul_smul _ _
    rw [hx]
    calc
      (r x)⁻¹ • x = (r x)⁻¹ • (r x • o) :=
        congrArg (fun z : X => (r x)⁻¹ • z) (hr x).symm
      _ = o := inv_smul_smul _ _
  · have hpow : a ^ m * a ^ (n-m) = a ^ n := by
      rw [← zpow_add]
      congr 1 <;> omega
    calc
      _ = (r y)⁻¹ * (a ^ m * a ^ (n-m)) * r x := by rw [hpow]
      _ = _ := by group

/-- Telescoping for corrected steps, in the orientation of a left action. -/
theorem correction_mul (r s t a b : G) :
    (t⁻¹ * b * s) * (s⁻¹ * a * r) = t⁻¹ * (b * a) * r := by
  group

/-- Pigeonhole bound for a finite target covered by bounded products
of power factors with a common exponent bound.  This applies to
finite wreath quotients once their exponent and order are identified. -/
theorem finite_power_cover_card_le {F : Type*} [Group F] [Fintype F]
    (d e : ℕ) (f : (Fin d → Fin e) → F) (h : Function.Surjective f) :
    Fintype.card F ≤ e ^ d := by
  have hc := Fintype.card_le_of_surjective f h
  simpa using hc

/-- The elementary numerical contradiction behind the finite wreath
family of order p^(p^k+k) and exponent at most p^(k+1). -/
theorem wreath_exponent_obstruction (p k d : ℕ) (hp : 1 < p)
    (h : d * (k + 1) < p ^ k + k) :
    ¬ p ^ (p ^ k + k) ≤ (p ^ (k+1)) ^ d := by
  rw [← pow_mul]
  have he : (k+1)*d < p^k+k := by simpa [Nat.mul_comm] using h
  exact not_le_of_gt (Nat.pow_lt_pow_right hp he)

#print axioms finite_step
#print axioms finite_reachable
#print axioms corrected_step
#print axioms corrected_step_factor
#print axioms correction_mul
#print axioms finite_power_cover_card_le
#print axioms wreath_exponent_obstruction

end Springer.FiniteTransporters
