import Mathlib

/-!
# Degree-20 p=3 two-block Hasse checks

For a two-root polynomial
\[
F(X)=X^a(X-1)^b
\]
the Hasse derivative of order a+b-k evaluates at the two roots as
(-1)^k * binom(b,k) and binom(a,k), respectively. Thus this
two-root reduction can be Hasse-Casas--Alvero only if, for every
1 <= k < a+b, at least one of these two binomial coefficients
vanishes in the residue field.

This file kernel-checks the finite characteristic-three arithmetic used
in the six-root profile sieve: the pattern (11,9) fails at k=9, while
the pattern (2,18) passes every k. It does not formalize the p-adic
specialization or the preceding residue-block classification.
-/

namespace CasasAlvero

/-- Necessary and sufficient binomial test for the two-root reduction
    X^a * (X - 1)^b to have a common root with each proper Hasse
    derivative, over characteristic three. -/
def twoBlockHasseCompatible (a b : Nat) : Prop :=
  ∀ k, 1 ≤ k → k < a + b →
    ¬ ((Nat.choose a k : ZMod 3) ≠ 0 ∧
       (Nat.choose b k : ZMod 3) ≠ 0)

/-- The two-block reduction with weights 11 and 9 fails at k = 9. -/
theorem twoBlock_11_9_not_compatible :
    ¬ twoBlockHasseCompatible 11 9 := by
  intro h
  have ha : (Nat.choose 11 9 : ZMod 3) ≠ 0 := by norm_num
  have hb : (Nat.choose 9 9 : ZMod 3) ≠ 0 := by norm_num
  exact h 9 (by norm_num) (by norm_num) ⟨ha, hb⟩

/-- The two-block reduction with weights 2 and 18 passes all proper
    Hasse-derivative binomial tests in characteristic three. -/
theorem twoBlock_2_18_compatible :
    twoBlockHasseCompatible 2 18 := by
  intro k hklo hkhi hboth
  have hkhi' : k ≤ 19 := by omega
  interval_cases k <;> norm_num [Nat.choose] at *

#print axioms twoBlock_11_9_not_compatible
#print axioms twoBlock_2_18_compatible

end CasasAlvero
