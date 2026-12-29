import Mathlib
open scoped BigOperators
open Matrix
namespace CasasAlvero.ClearedMinorCertificate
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
end CasasAlvero.ClearedMinorCertificate
