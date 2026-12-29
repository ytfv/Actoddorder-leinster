import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Order.Interval.Finset.Nat

namespace CasasAlvero.PrimePowerDegreeBound

/-- Number-theoretic final step: a bound on all exact or nonexact
prime-power divisors yields the explicit least-common-multiple bound. -/
theorem dvd_lcm_of_prime_power_bound (n δ : ℕ)
    (h : ∀ p k : ℕ, p.Prime → p^k ∣ n → p^k ≤ δ) :
    n ∣ (Finset.Icc 1 δ).lcm id := by
  rw [Nat.dvd_iff_prime_pow_dvd_dvd]
  intro p k hp hd
  exact Finset.dvd_lcm (s := Finset.Icc 1 δ) (f := id)
    (Finset.mem_Icc.mpr ⟨Nat.one_le_pow k p hp.pos, h p k hp hd⟩)

#print axioms dvd_lcm_of_prime_power_bound
end CasasAlvero.PrimePowerDegreeBound
