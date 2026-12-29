import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Tactic

open Polynomial
namespace CasasAlvero.NearPrimeClusterBound

variable {K : Type*} [Field K]

/-- If X^p A+B is nonproportional in characteristic p and both blocks have
small degree, every residue root has multiplicity at most that degree. -/
theorem cluster_bound (p u m : ℕ) [Fact p.Prime] [CharP K p]
    (A B : K[X]) (a : K)
    (hAu : A.natDegree ≤ u) (hBu : B.natDegree ≤ u) (hup : u < p)
    (hNon : ∀ c : K, C c * A + B ≠ 0)
    (hdiv : (X - C a)^m ∣ X^p*A+B) : m ≤ u := by
  by_contra hm
  have hmu : u+1 ≤ m := by omega
  have hpu : u+1 ≤ p := by omega
  have hpow : (X-C a)^p = X^p-C (a^p) := by
    rw [sub_pow_char, C_pow]
  have hsmall : (X-C a)^(u+1) ∣ X^p*A+B :=
    (pow_dvd_pow _ hmu).trans hdiv
  have hlarge : (X-C a)^(u+1) ∣ (X-C a)^p*A :=
    dvd_mul_of_dvd_left (pow_dvd_pow _ hpu) _
  have hdiff : (X-C a)^(u+1) ∣ C (a^p)*A+B := by
    convert dvd_sub hsmall hlarge using 1
    rw [hpow]
    ring
  have hdeg : (C (a^p)*A+B).natDegree ≤ u := by
    apply (natDegree_add_le _ _).trans
    apply max_le
    · exact (natDegree_C_mul_le _ _).trans hAu
    · exact hBu
  have hs := natDegree_le_of_dvd hdiff (hNon (a^p))
  rw [natDegree_pow, natDegree_X_sub_C] at hs
  omega

#print axioms cluster_bound
end CasasAlvero.NearPrimeClusterBound
