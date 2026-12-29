import Mathlib

/-!
A small kernel-checked arithmetic consequence of the degree-20 CA reductions.

The mathematical inputs are:
* the all-support degree-(p+1) obstruction at p = 19, which makes the
  centroid root simple;
* the December 2026 multiplicity bound, which gives multiplicity at most 6
  for every root of a hypothetical degree-20 counterexample.

This file formalizes only the final integer-arithmetic implication. It does
not formalize either analytic/algebraic input or the Casas--Alvero conjecture.
-/

namespace Leinster.CasasAlvero.Degree20RootCount

/-- Four positive root multiplicities, each at most six, cannot sum to 20
    when one of them is the simple centroid root. -/
theorem no_four_roots_of_simple_centroid
    (m₁ m₂ m₃ m₄ : ℕ)
    (h₁ : 0 < m₁) (h₂ : 0 < m₂) (h₃ : 0 < m₃) (h₄ : 0 < m₄)
    (h₁₆ : m₁ ≤ 6) (h₂₆ : m₂ ≤ 6)
    (h₃₆ : m₃ ≤ 6) (h₄₆ : m₄ ≤ 6)
    (hsimple : m₁ = 1 ∨ m₂ = 1 ∨ m₃ = 1 ∨ m₄ = 1)
    (htotal : m₁ + m₂ + m₃ + m₄ = 20) : False := by
  rcases hsimple with h | h | h | h <;> omega

end Leinster.CasasAlvero.Degree20RootCount

#print axioms Leinster.CasasAlvero.Degree20RootCount.no_four_roots_of_simple_centroid
