import Mathlib

namespace CasasAlvero.MixedBoundaryPascal

/-- If the top derivative orders split between two interior labels and
each label satisfies the mixed Pascal cap, then each label must receive
at least the other label's root multiplicity. The Pascal cap itself is
proved in the companion mathematical note. -/
theorem two_interior_assignment_lower_bounds
    (δ m₀ m₁ k₀ k₁ : ℕ)
    (hcover : k₀ + k₁ = δ)
    (h₀ : m₀ + k₀ ≤ δ)
    (h₁ : m₁ + k₁ ≤ δ) :
    m₀ ≤ k₁ ∧ m₁ ≤ k₀ := by
  constructor <;> omega

/-- The number of top derivative orders assigned away from an interior
root is at least that root's multiplicity. -/
theorem complementary_witnesses_cover_multiplicity
    (δ m k : ℕ)
    (hcap : m + k ≤ δ) :
    m ≤ δ - k := by
  omega

#print axioms two_interior_assignment_lower_bounds
#print axioms complementary_witnesses_cover_multiplicity

end CasasAlvero.MixedBoundaryPascal
