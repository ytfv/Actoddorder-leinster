import Mathlib
open scoped BigOperators
open Matrix
namespace CasasAlvero.CompanionInvertibility
variable {K : Type*} [Field K]

/-- First row arbitrary; subdiagonal constant c, all other rows zero. -/
def companion (d : ℕ) (a : Fin (d+1) → K) (c : K) :
    Matrix (Fin (d+1)) (Fin (d+1)) K :=
  fun i j => Fin.cases (a j) (fun k : Fin d => if j = k.castSucc then c else 0) i

theorem companion_first {d : ℕ} (a : Fin (d+1) → K) (c : K) (v : Fin (d+1) → K) :
    (companion d a c *ᵥ v) 0 = ∑ j, a j * v j := by
  simp [companion, Matrix.mulVec, dotProduct]

theorem companion_succ {d : ℕ} (a : Fin (d+1) → K) (c : K)
    (v : Fin (d+1) → K) (i : Fin d) :
    (companion d a c *ᵥ v) i.succ = c * v i.castSucc := by
  classical
  simp [companion, Matrix.mulVec, dotProduct, apply_ite]

theorem companion_ker_zero {d : ℕ} (a : Fin (d+1) → K) (c : K)
    (ha : a (Fin.last d) ≠ 0) (hc : c ≠ 0) (v : Fin (d+1) → K)
    (h : companion d a c *ᵥ v = 0) : v = 0 := by
  have hprev : ∀ i : Fin d, v i.castSucc = 0 := by
    intro i
    have hi := congrFun h i.succ
    rw [companion_succ] at hi
    exact (mul_eq_zero.mp hi).resolve_left hc
  have ht := congrFun h (0 : Fin (d+1))
  rw [companion_first, Fin.sum_univ_castSucc] at ht
  simp [hprev] at ht
  have hl := ht.resolve_left ha
  funext i
  refine Fin.lastCases hl (fun j => hprev j) i

theorem companion_isUnit {d : ℕ} (a : Fin (d+1) → K) (c : K)
    (ha : a (Fin.last d) ≠ 0) (hc : c ≠ 0) :
    IsUnit (companion d a c) := by
  apply Matrix.mulVec_injective_iff_isUnit.mp
  intro x y h
  have hz : companion d a c *ᵥ (x-y) = 0 := by
    rw [Matrix.mulVec_sub, h, sub_self]
  exact sub_eq_zero.mp (companion_ker_zero a c ha hc (x-y) hz)

#print axioms companion_first
#print axioms companion_succ
#print axioms companion_ker_zero
#print axioms companion_isUnit
end CasasAlvero.CompanionInvertibility
