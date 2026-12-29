import Mathlib

open scoped BigOperators
open Polynomial Matrix
namespace CasasAlvero.SpecializationCertificate
variable {K : Type*} [Field K]

/-- A polynomial determinant has degree at most the sum of its column bounds. -/
theorem det_natDegree_le_columns {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M : Matrix ι ι K[X]) (d : ι → ℕ)
    (hM : ∀ i j, (M i j).natDegree ≤ d j) :
    M.det.natDegree ≤ ∑ i, d i := by
  rw [Matrix.det_apply]
  apply Polynomial.natDegree_sum_le_of_forall_le
  intro σ _
  calc
    (Equiv.Perm.sign σ • ∏ i, M (σ i) i).natDegree ≤
        (∏ i, M (σ i) i).natDegree := by
      rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h
      · rw [h, one_smul]
      · rw [h, Units.neg_smul, one_smul, Polynomial.natDegree_neg]
    _ ≤ ∑ i, (M (σ i) i).natDegree := Polynomial.natDegree_prod_le _ _
    _ ≤ ∑ i, d i := Finset.sum_le_sum fun i _ => hM (σ i) i

/-- Row-degree version, as needed for observation minors. -/
theorem det_natDegree_le_rows {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M : Matrix ι ι K[X]) (d : ι → ℕ)
    (hM : ∀ i j, (M i j).natDegree ≤ d i) :
    M.det.natDegree ≤ ∑ i, d i := by
  rw [← Matrix.det_transpose]
  apply det_natDegree_le_columns _ d
  intro i j
  exact hM j i

/-- A cleared polynomial row identity forces the observation minor to vanish
if the forward observations vanish but the backward observation is nonzero. -/
theorem minor_eval_zero {ι α : Type*} [Fintype ι] [Fintype α]
    (Δ : K[X]) (B : α → K[X]) (R : ι → α → K[X]) (C : ι → K[X])
    (h : ∀ a, Δ*B a = ∑ i, C i * R i a)
    (l : K) (w : α → K)
    (hR : ∀ i, ∑ a, (R i a).eval l * w a = 0)
    (hB : (∑ a, (B a).eval l * w a) ≠ 0) : Δ.eval l = 0 := by
  have hh : Δ.eval l * (∑ a, (B a).eval l * w a) = 0 := by
    calc
      _ = ∑ a, (Δ*B a).eval l * w a := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro a _
        rw [Polynomial.eval_mul, mul_assoc]
      _ = ∑ a, (∑ i, (C i).eval l * (R i a).eval l) * w a := by
        apply Finset.sum_congr rfl
        intro a _
        rw [h a]
        change (Polynomial.evalRingHom l) (∑ i, C i * R i a) * w a = _
        rw [map_sum]
        simp
      _ = ∑ i, (C i).eval l * (∑ a, (R i a).eval l * w a) := by
        simp only [Finset.sum_mul, Finset.mul_sum, mul_assoc]
        rw [Finset.sum_comm]
      _ = 0 := by simp [hR]
  exact (mul_eq_zero.mp hh).resolve_right hB

/-- A nonzero polynomial over characteristic zero has at least degree S
if it vanishes at integers 1,...,S. -/
theorem natDegree_ge_of_integer_zeros [CharZero K] (P : K[X]) (S : ℕ)
    (hP : P ≠ 0) (h : ∀ j : ℕ, 1 ≤ j → j ≤ S → P.eval (j:K)=0) :
    S ≤ P.natDegree := by
  classical
  let xs : Finset K := (Finset.Icc 1 S).image (fun j : ℕ => (j:K))
  have hcard : xs.card = S := by
    dsimp [xs]
    rw [Finset.card_image_of_injective _ Nat.cast_injective]
    simp
  have hsub : xs ⊆ P.roots.toFinset := by
    intro x hx
    obtain ⟨j,hj,rfl⟩ := Finset.mem_image.mp hx
    have hj' := Finset.mem_Icc.mp hj
    rw [Multiset.mem_toFinset, Polynomial.mem_roots hP]
    exact h j hj'.1 hj'.2
  rw [← hcard]
  exact (Finset.card_le_card hsub).trans
    ((Multiset.toFinset_card_le _).trans (Polynomial.card_roots' P))

#print axioms det_natDegree_le_columns
#print axioms det_natDegree_le_rows
#print axioms minor_eval_zero
#print axioms natDegree_ge_of_integer_zeros
end CasasAlvero.SpecializationCertificate
