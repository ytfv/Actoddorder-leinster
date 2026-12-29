import Mathlib

open scoped BigOperators
open Matrix
namespace CasasAlvero.ObservabilityBound.Internal.MinorCertificate
variable {K : Type*} [Field K]

/-- Independent rows admit a square nonzero minor obtained by selecting columns. -/
theorem exists_nonzero_column_minor {ι : Type*} [Fintype ι]
    (s : ℕ) (A : Matrix (Fin s) ι K) (h : LinearIndependent K A.row) :
    ∃ j : Fin s → ι, Function.Injective j ∧ (A.submatrix id j).det ≠ 0 := by
  classical
  obtain ⟨κ, a, ha, hspan, hli⟩ := exists_linearIndependent' K A.col
  letI : Finite κ := Finite.of_injective a ha
  letI : Fintype κ := Fintype.ofFinite κ
  have hcard : Fintype.card κ = s := by
    rw [← finrank_span_eq_card hli, hspan, Matrix.finrank_span_range_col, h.rank_matrix]
    simp
  let e : Fin s ≃ κ := Fintype.equivOfCardEq (by simpa using hcard.symm)
  let j := a ∘ e
  refine ⟨j, ha.comp e.injective, ?_⟩
  have hi : LinearIndependent K (A.submatrix id j).col := by
    have hh := hli.comp e e.injective
    convert hh using 1
    funext i k
    rfl
  exact Matrix.nonsingular_iff_det_ne_zero.mp (Matrix.Nonsingular.of_linearIndependent_col hi)

#print axioms exists_nonzero_column_minor
end CasasAlvero.ObservabilityBound.Internal.MinorCertificate

open scoped BigOperators
open Polynomial Matrix
namespace CasasAlvero.ObservabilityBound.Internal.SpecializationCertificate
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
end CasasAlvero.ObservabilityBound.Internal.SpecializationCertificate
open scoped BigOperators
open Matrix
namespace CasasAlvero.ObservabilityBound.Internal.ClearedMinorCertificate
variable {R K : Type*} [CommRing R] [Field K]

/-- A rational row-span identity can be cleared by a single adjugate
minor, with no extra denominator factors. -/
theorem clear_row_span {ι α : Type*} [Fintype ι] [DecidableEq ι] [Fintype α]
    (f : R →+* K) (hf : Function.Injective f)
    (A : Matrix ι α R) (B : α → R) (j : ι → α) (c : ι → K)
    (h : ∀ a, f (B a) = ∑ i, c i * f (A i a)) :
    ∃ C : ι → R, ∀ a, (A.submatrix id j).det * B a = ∑ i, C i * A i a := by
  classical
  let M := A.submatrix id j
  let N := M.map f
  let C := (fun i => B (j i)) ᵥ* M.adjugate
  refine ⟨C, ?_⟩
  have hrow : (fun i => f (B (j i))) = c ᵥ* N := by
    funext i
    exact h (j i)
  have hC : (fun i => f (C i)) = (fun i => f (B (j i))) ᵥ* N.adjugate := by
    funext i
    change f (∑ k, B (j k) * M.adjugate k i) =
      ∑ k, f (B (j k)) * N.adjugate k i
    rw [map_sum]
    apply Finset.sum_congr rfl
    intro k _
    rw [map_mul]
    have he : f (M.adjugate k i) = N.adjugate k i := by
      exact congrFun (congrFun (f.map_adjugate M) k) i
    rw [he]
  have hC' : (fun i => f (C i)) = N.det • c := by
    rw [hC, hrow, Matrix.vecMul_vecMul, Matrix.mul_adjugate, Matrix.vecMul_smul,
      Matrix.vecMul_one]
  intro a
  apply hf
  rw [map_mul, map_sum, f.map_det, h a, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [map_mul]
  have he := congrFun hC' i
  change f (C i) = N.det * c i at he
  change N.det * (c i * f (A i a)) = f (C i) * f (A i a)
  rw [he, mul_assoc]

#print axioms clear_row_span
end CasasAlvero.ObservabilityBound.Internal.ClearedMinorCertificate
namespace CasasAlvero.ObservabilityBound
open scoped BigOperators
open Polynomial Matrix
variable {K : Type*} [Field K] [CharZero K]
abbrev Frac (K : Type*) [Field K] := FractionRing K[X]

/-- Abstract observation-minor bound: if every positive index up to S has
a backward polynomial observation in the rational forward span, nonzero
on a vector killing all the forward rows, then S is bounded by the sum
of the forward row degrees. -/
theorem finite_zero_bound {α : Type*} [Fintype α] (s S : ℕ)
    (A : Matrix (Fin s) α K[X]) (d : Fin s → ℕ)
    (hdegree : ∀ i a, (A i a).natDegree ≤ d i)
    (hli : LinearIndependent (Frac K)
      (A.map (algebraMap K[X] (Frac K))).row)
    (hback : ∀ L : ℕ, 1 ≤ L → L ≤ S →
      ∃ (B : α → K[X]) (w : α → K),
        (fun a => algebraMap K[X] (Frac K) (B a)) ∈
          Submodule.span (Frac K) (Set.range (A.map (algebraMap K[X] (Frac K))).row) ∧
        (∀ i, ∑ a, (A i a).eval (L:K) * w a = 0) ∧
        (∑ a, (B a).eval (L:K) * w a) ≠ 0) :
    S ≤ ∑ i, d i := by
  classical
  let f := algebraMap K[X] (Frac K)
  obtain ⟨j, _, hj⟩ := Internal.MinorCertificate.exists_nonzero_column_minor s (A.map f) hli
  let Δ := (A.submatrix id j).det
  have hΔ : Δ ≠ 0 := by
    intro hzero
    apply hj
    have he : (A.map f).submatrix id j = (A.submatrix id j).map f := rfl
    rw [he]
    change (f.mapMatrix (A.submatrix id j)).det = 0
    rw [← f.map_det]
    change f Δ = 0
    rw [hzero, map_zero]
  have hd : Δ.natDegree ≤ ∑ i, d i :=
    Internal.SpecializationCertificate.det_natDegree_le_rows _ d (fun i k => hdegree i (j k))
  apply (Internal.SpecializationCertificate.natDegree_ge_of_integer_zeros Δ S hΔ ?_).trans hd
  intro L hL hLS
  obtain ⟨B,w,hB,hR,hNZ⟩ := hback L hL hLS
  obtain ⟨c,hc⟩ := (Submodule.mem_span_range_iff_exists_fun (Frac K)).mp hB
  have hc' : ∀ a, f (B a) = ∑ i, c i * f (A i a) := by
    intro a
    have he := congrFun hc a
    simpa [f, Matrix.row, Pi.smul_apply, smul_eq_mul] using he.symm
  obtain ⟨C,hC⟩ := Internal.ClearedMinorCertificate.clear_row_span f (IsFractionRing.injective _ _) A B j c hc'
  exact Internal.SpecializationCertificate.minor_eval_zero Δ B A C hC (L:K) w hR hNZ

#print axioms finite_zero_bound
end CasasAlvero.ObservabilityBound
