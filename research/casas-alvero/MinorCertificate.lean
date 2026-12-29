import Mathlib

open scoped BigOperators
open Matrix
namespace CasasAlvero.MinorCertificate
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
end CasasAlvero.MinorCertificate
