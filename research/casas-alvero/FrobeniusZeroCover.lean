import Mathlib

namespace CasasAlvero.FrobeniusZeroCover

variable {K : Type*} [Field K]

/-- In a two-block quotient with distinct block roots, vanishing of the
product of the two first quotient coefficients forces the light coefficient
weight m-1 to vanish in the residue field. -/
theorem two_block_quotient_forces_prime_dvd
    (p m : ℕ) [Fact p.Prime] [CharP K p]
    (heavy light : K) (hne : heavy ≠ light)
    (hzero :
      (heavy - light) *
        (((m - 1 : ℕ) : K) * (light - heavy)) = 0) :
    p ∣ m - 1 := by
  have hfirst : heavy - light ≠ 0 := sub_ne_zero.mpr hne
  have hsecond :
      ((m - 1 : ℕ) : K) * (light - heavy) = 0 :=
    (mul_eq_zero.mp hzero).resolve_left hfirst
  have hcoeff : ((m - 1 : ℕ) : K) = 0 :=
    (mul_eq_zero.mp hsecond).resolve_right (sub_ne_zero.mpr hne.symm)
  exact (CharP.cast_eq_zero_iff K p (m - 1)).mp hcoeff

#print axioms two_block_quotient_forces_prime_dvd

end CasasAlvero.FrobeniusZeroCover
