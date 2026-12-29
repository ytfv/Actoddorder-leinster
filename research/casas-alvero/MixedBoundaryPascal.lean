import Mathlib

namespace CasasAlvero.MixedBoundaryPascal

/-- The two-root Pascal interpolation bound implies this arithmetic
upper bound on the number of derivative orders assigned to one root. -/
theorem two_root_witness_count_cap
    (n u v k : ℕ)
    (h : u + v + k ≤ n) :
    k ≤ n - u - v := by
  omega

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

/-- If there are exactly two interior labels, the individual caps
and the fact that their assignments partition all δ high orders imply
that their combined multiplicity is at most δ. -/
theorem two_interior_multiplicity_sum_le_deficiency
    (δ m₀ m₁ k₀ k₁ : ℕ)
    (hcover : k₀ + k₁ = δ)
    (h₀ : m₀ + k₀ ≤ δ)
    (h₁ : m₁ + k₁ ≤ δ) :
    m₀ + m₁ ≤ δ := by
  omega

/-- The number of top derivative orders assigned away from an interior
root is at least that root's multiplicity. -/
theorem complementary_witnesses_cover_multiplicity
    (δ m k : ℕ)
    (hcap : m + k ≤ δ) :
    m ≤ δ - k := by
  omega

#print axioms two_root_witness_count_cap
#print axioms two_interior_assignment_lower_bounds
#print axioms complementary_witnesses_cover_multiplicity
#print axioms two_interior_multiplicity_sum_le_deficiency

end CasasAlvero.MixedBoundaryPascal
