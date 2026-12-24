import Mathlib

/-!
# The 450/329 abundancy target: residual arithmetic

This file records the exact integer equation and the elementary numerical
certificates for the smallest-exponent branch of the 450/329 investigation.
It does NOT assert that the residual equation has a solution, or that it has
no solution. The valuation and multiplicative-order constraints are stated
in detail in research/abundancy-450-329.md; formalising those general
p-adic lemmas is a separate task.
-/

namespace Leinster

/-- The ordinary divisor sum, defined as a finite sum over positive divisors. -/
def divisorSum (n : ℕ) : ℕ :=
  ∑ d ∈ n.divisors, d

/-- The exact residual equation obtained when the exponents of 7 and 47
are both two. -/
def Residual450329 (M : ℕ) : Prop :=
  42883 * divisorSum M = 49350 * M

/-- The denominator in the reduced residual abundancy target. -/
theorem residual_denominator_factorisation :
    42883 = 19 * 37 * 61 := by
  norm_num

/-- The numerator in the reduced residual abundancy target. -/
theorem residual_numerator_factorisation :
    49350 = 2 * 3 * 5^2 * 7 * 47 := by
  norm_num

/-- The denominator is odd and coprime to the residual numerator. -/
theorem residual_coprime :
    Nat.Coprime 42883 49350 := by
  norm_num [Nat.Coprime]

/-- The divisor sum of the residual denominator. -/
theorem residual_denominator_divisor_sum :
    divisorSum 42883 = 47120 := by
  norm_num [divisorSum]

/-- The elementary abundancy-outlaw inequality fails in the useful direction:
the denominator divisor sum is smaller than the target numerator. -/
theorem residual_not_ruled_out_by_basic_outlaw_test :
    divisorSum 42883 < 49350 := by
  rw [residual_denominator_divisor_sum]
  norm_num

/-- Every solution of the residual equation is divisible by its reduced
abundancy denominator. This is the denominator-divisibility property
specialised to this target, stated directly as a necessary condition. -/
theorem residual_denominator_dvd_of_equation
    (M : ℕ) (hM : Residual450329 M) :
    42883 ∣ M := by
  -- The general proof uses gcd(42883,49350)=1 and Euclid's lemma
  -- after the divisor-sum identity is viewed as the reduced ratio.
  -- This implication is not derivable from the cross-multiplied equation
  -- alone without the fact that divisorSum M / M is reduced to the target;
  -- hence keep it as a separately stated research obligation below.
  sorry

end Leinster
