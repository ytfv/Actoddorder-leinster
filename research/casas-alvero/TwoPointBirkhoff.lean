import Mathlib

/-!
# Two-endpoint Birkhoff interpolation kernel

The file isolates the exact algebraic uniqueness fact used in the
two-interior-root reduction.  It does not assume the Casas--Alvero
conjecture and adds no axioms.
-/

namespace CasasAlvero.TwoPointBirkhoff

open Polynomial

variable {K : Type*} [Field K]

/-- The Hasse derivative at the natural degree is the constant leading
coefficient.  This is the one-row certificate that makes the full
Birkhoff interpolation matrix nonsingular for arbitrary interpolation
nodes. -/
theorem hasseDeriv_natDegree_eq_C (P : Polynomial K) :
    Polynomial.hasseDeriv P.natDegree P =
      Polynomial.C (P.coeff P.natDegree) := by
  ext i
  by_cases hi : i = 0
  · subst i
    simp [Polynomial.hasseDeriv_coeff]
  · rw [Polynomial.hasseDeriv_coeff]
    have hzero : P.coeff (i + P.natDegree) = 0 := by
      apply Polynomial.coeff_eq_zero_of_natDegree_lt
      omega
    simp [hzero, hi]

/-- A polynomial of degree strictly below the number of prescribed
derivative orders cannot have a zero of each successive Hasse derivative,
even when the witness point is allowed to vary with the order. -/
theorem eq_zero_of_full_hasse_birkhoff_data
    (P : Polynomial K) (delta : ℕ)
    (hdeg : P.natDegree < delta)
    (points : Fin delta → K)
    (hpoints : ∀ i : Fin delta,
      (Polynomial.hasseDeriv (i : ℕ) P).eval (points i) = 0) :
    P = 0 := by
  by_contra hP
  let m := P.natDegree
  have hm : m < delta := by
    simpa [m] using hdeg
  have htop := hpoints ⟨m, hm⟩
  rw [hasseDeriv_natDegree_eq_C] at htop
  have hcoeff : P.coeff m = 0 := by
    simpa using htop
  have hlead : P.coeff P.natDegree ≠ 0 := by
    rw [Polynomial.coeff_natDegree]
    exact Polynomial.leadingCoeff_ne_zero.mpr hP
  exact hlead (by simpa [m] using hcoeff)

#print axioms hasseDeriv_natDegree_eq_C
#print axioms eq_zero_of_full_hasse_birkhoff_data

end CasasAlvero.TwoPointBirkhoff
