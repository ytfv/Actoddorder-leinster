import Mathlib

/-! Exact rational calculations for the singular three-torsion candidate.
Its locally isolated trace system contains a nonidentity unipotent, so is not
a counterexample. The complete rational resultant test is in the Python note. -/

namespace Springer.TorsionCoupling
open Matrix
abbrev M := Matrix (Fin 2) (Fin 2) ℚ

def A : M := !![1/2, -3/2; 1/2, 1/2]
def B : M := !![1/2, -15/2; 1/10, 1/2]
def C : M := !![2, -3; 1, -1]
def Ai : M := !![1/2, 3/2; -1/2, 1/2]
def Bi : M := !![1/2, 15/2; -1/10, 1/2]
def Ci : M := !![-1, 3; -1, 2]

theorem inverse_checks : A*Ai=1 ∧ B*Bi=1 ∧ C*Ci=1 := by
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;>
      norm_num [A,Ai,Matrix.mul_apply,Fin.sum_univ_two]
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;>
      norm_num [B,Bi,Matrix.mul_apply,Fin.sum_univ_two]
  · ext i j
    fin_cases i <;> fin_cases j <;>
      norm_num [C,Ci,Matrix.mul_apply,Fin.sum_univ_two]

def w1 : M := A*B*A*Ci*A*C
def w2 : M := A*B*Ci*Ai*B*Ci*Ai*C
def w3 : M := A*Bi*C*A*C
def wU : M := A*B*Ai*C*Ai*C*A*Bi*C

set_option maxHeartbeats 1000000 in
theorem torsion_word_traces :
    w1.trace = -1 ∧ w2.trace = -1 ∧ w3.trace = 1 := by
  norm_num [w1,w2,w3,A,B,C,Ai,Bi,Ci,Matrix.trace,Matrix.diag,
    Matrix.mul_apply,Fin.sum_univ_two]

set_option maxHeartbeats 1000000 in
theorem negative_unipotent_word :
    wU=!![(-85/4 : ℚ),81/4; -81/4,77/4] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [wU,A,B,C,Ai,Bi,Ci,Matrix.mul_apply,Fin.sum_univ_two]

theorem nonidentity_unipotent_square :
    (wU*wU).trace=2 ∧ wU*wU ≠ 1 := by
  rw [negative_unipotent_word]
  constructor
  · norm_num [Matrix.trace,Matrix.diag,Matrix.mul_apply,Fin.sum_univ_two]
  · intro h
    have e := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℚ => M 0 1) h
    norm_num [Matrix.mul_apply,Fin.sum_univ_two] at e

/-- Exact determinant of the three trace gradients recorded in the
singular character calculation. -/
theorem jacobian_determinant :
    (9/20 : ℚ)*((-1791/20)*(-171/10)-(-5283/100)*(117/10)) -
      (72/5)*((-1107/80)*(-171/10)-(-5283/100)*(9/40))
      = -1305639/500 := by norm_num

/-- The scalar consequence of the four Hadamard trace-zero constraints
contradicts the real trace ranges for the two elliptic pairs. -/
theorem hadamard_impossible (r z : ℝ)
    (hz : z < -1 ∨ 2 < z) (hr : r ≤ -1 ∨ 2 ≤ r)
    (h : r^2-r+(z+1)*(z-2)=0) : False := by
  have hp : 0 < (z+1)*(z-2) := by
    rcases hz with hz | hz
    · exact mul_pos_of_neg_of_neg (by linarith) (by linarith)
    · exact mul_pos (by linarith) (by linarith)
  have hq : 0 ≤ r^2-r := by
    rcases hr with hr | hr
    · have hn : 0 ≤ r*(r-1) := mul_nonneg_of_nonpos_of_nonpos
        (by linarith) (by linarith)
      nlinarith
    · have hn : 0 ≤ r*(r-1) := mul_nonneg (by linarith) (by linarith)
      nlinarith
  linarith

#print axioms torsion_word_traces
#print axioms nonidentity_unipotent_square
#print axioms jacobian_determinant
#print axioms hadamard_impossible
end Springer.TorsionCoupling
