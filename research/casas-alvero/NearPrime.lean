import Mathlib

namespace CasasAlvero.NearPrime

/-- The mixed normal form in the p+2 classification cannot share a
first-derivative root. The exponent need not itself be prime. -/
theorem no_mixed_root {K : Type*} [Field K] (p : ℕ) (x : K)
    (hf : x^p * (x^2 - 1) - x^2 + x = 0)
    (hd : 2 * x^p * x - 2 * x + 1 = 0) : False := by
  have hfactor : (x - 1) * (x^p * (x + 1) - x) = 0 := by
    calc
      _ = x^p * (x^2 - 1) - x^2 + x := by ring
      _ = 0 := hf
  have hx : x = 1 := by
    rcases mul_eq_zero.mp hfactor with h | h
    · exact sub_eq_zero.mp h
    · have he :
          (2 * x^p * x - 2 * x + 1) * (x + 1) = 1 - x := by
        calc
          _ = 2 * x * (x^p * (x+1) - x) + 1 - x := by ring
          _ = 1 - x := by rw [h]; ring
      rw [hd, zero_mul] at he
      exact (sub_eq_zero.mp he.symm).symm
  subst x
  norm_num at hd

#print axioms no_mixed_root
end CasasAlvero.NearPrime
