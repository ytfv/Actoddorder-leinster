import Mathlib

/-!
# Elementary trace identities for the rational local-boundedness route

The anticommutator relation is the length-two trace rewriting identity.
The remaining lemmas record exact trace-two commutator scaling. None
assumes or proves the unresolved Springer quotient theorem.
-/

namespace Springer.LocalTraceIdentities
open Matrix

abbrev M := Matrix (Fin 2) (Fin 2) ℚ

/-- The two-by-two anticommutator relation, with no division by two. -/
theorem anticommutator (A B : M) :
    A * B + B * A =
      A.trace • B + B.trace • A +
        ((A * B).trace - A.trace * B.trace) • (1 : M) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- Cayley-Hamilton in size two, without determinant-one assumptions. -/
theorem cayley_hamilton (A : M) :
    A * A = A.trace • A - A.det • (1 : M) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.trace, Matrix.diag, Matrix.det_fin_two, Matrix.mul_apply,
      Fin.sum_univ_two] <;> ring

def upper (t : ℚ) : M := !![1, t; 0, 1]

def adjugate (B : M) : M :=
  !![B 1 1, -B 0 1; -B 1 0, B 0 0]

/-- Multiplying by an upper transvection changes trace linearly. -/
theorem upper_trace_delta (t : ℚ) (B : M) :
    (upper t * B).trace - B.trace = t * B 1 0 := by
  simp [upper, Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- The upper-transvection commutator trace is quadratic in its parameter. -/
theorem upper_commutator_trace (t : ℚ) (B : M) :
    (upper t * B * upper (-t) * adjugate B).trace =
      2 * B.det + t ^ 2 * (B 1 0) ^ 2 := by
  simp [upper, adjugate, Matrix.trace, Matrix.diag, Matrix.det_fin_two,
    Matrix.mul_apply, Matrix.vecMul, dotProduct, Fin.sum_univ_two] <;> ring

/-- Exact commutator scaling along a traceless matrix. -/
theorem traceless_commutator_trace (N B : M) (t : ℚ)
    (hN : N.trace = 0) :
    ((1 + t • N) * B * (1 - t • N) * adjugate B).trace =
      2 * B.det + t ^ 2 * ((N * B).trace ^ 2 + N.det * (B * B).trace) := by
  have hd : N 1 1 = -N 0 0 := by
    simp [Matrix.trace, Matrix.diag, Fin.sum_univ_two] at hN
    linarith
  simp [adjugate, Matrix.trace, Matrix.diag, Matrix.det_fin_two,
    Matrix.mul_apply, Fin.sum_univ_two, hd] <;> ring

/-- In the nilpotent determinant-one case the commutator trace gap is a square. -/
theorem nilpotent_commutator_trace (N B : M) (t : ℚ)
    (hNt : N.trace = 0) (hNd : N.det = 0) (hB : B.det = 1) :
    ((1 + t • N) * B * (1 - t • N) * adjugate B).trace =
      2 + t ^ 2 * (N * B).trace ^ 2 := by
  rw [traceless_commutator_trace N B t hNt, hNd, hB]
  ring

/-- Scaling the nilpotent part of a determinant-one trace-two matrix. -/
theorem trace_two_commutator_scaling (A B : M) (t : ℚ)
    (hAt : A.trace = 2) (hAd : A.det = 1) (hB : B.det = 1) :
    ((1 + t • (A - 1)) * B * (1 - t • (A - 1)) * adjugate B).trace =
      2 + t ^ 2 * ((A - 1) * B).trace ^ 2 := by
  apply nilpotent_commutator_trace
  · simp [Matrix.trace, Matrix.diag, Fin.sum_univ_two] at hAt ⊢
    linarith
  · simp [Matrix.det_fin_two, Matrix.trace, Matrix.diag, Fin.sum_univ_two] at hAd hAt ⊢
    linear_combination hAd - hAt
  · exact hB

#print axioms anticommutator
#print axioms cayley_hamilton
#print axioms upper_trace_delta
#print axioms upper_commutator_trace
#print axioms traceless_commutator_trace
#print axioms nilpotent_commutator_trace
#print axioms trace_two_commutator_scaling

end Springer.LocalTraceIdentities
