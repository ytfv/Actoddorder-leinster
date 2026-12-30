import Mathlib

/-! A finite-support obstruction for interpolation. Actual membership
requires controlling the support of a virtual element; this file
does not assert that such sparse interpolants exist. -/
namespace Springer.SparseInterpolation

/-- A product of separating factors contradicts a matching weighted evaluation. -/
theorem no_match_of_separators {K α ι κ : Type*}
    [Field K] [Fintype ι] [Fintype κ]
    (x : α) (points : ι → α) (weights : ι → K)
    (factor : κ → α → K) (hne : ∀ j, factor j x ≠ 0)
    (hzero : ∀ i, ∃ j, factor j (points i) = 0) :
    (∑ i, weights i * ∏ j, factor j (points i)) ≠ ∏ j, factor j x := by
  classical
  have lhs : (∑ i, weights i * ∏ j, factor j (points i)) = 0 := by
    apply Finset.sum_eq_zero
    intro i _
    obtain ⟨j, hj⟩ := hzero i
    have hp : (∏ j, factor j (points i)) = 0 :=
      Finset.prod_eq_zero (Finset.mem_univ j) hj
    rw [hp, mul_zero]
  rw [lhs]
  exact Ne.symm (Finset.prod_ne_zero_iff.mpr (fun j _ => hne j))

/-- Matching every product of one coordinate-difference factor per support
point forces the target itself to be one of those points. -/
theorem support_contains {K : Type*} [Field K] {n s : ℕ}
    (x : Fin n → K) (points : Fin s → Fin n → K) (weights : Fin s → K)
    (h : ∀ coord : Fin s → Fin n,
      (∑ i, weights i * ∏ j, (points i (coord j) - points j (coord j))) =
        ∏ j, (x (coord j) - points j (coord j))) :
    ∃ i, points i = x := by
  classical
  by_contra! hn
  have diff (i : Fin s) : ∃ k, x k ≠ points i k := by
    by_contra! he
    exact hn i (funext fun k => (he k).symm)
  choose coord hcoord using diff
  exact (no_match_of_separators x points weights
    (fun j y => y (coord j) - points j (coord j))
    (fun j => sub_ne_zero.mpr (hcoord j))
    (fun i => ⟨i, sub_self _⟩)) (h coord)

/-- Two distinct points not collinear with the target admit an affine
coordinate separator vanishing on both but not on the target. -/
theorem pair_separator {n : ℕ} (p q x : Fin n → ℚ) (hpq : p ≠ q)
    (hnon : ¬ ∃ t : ℚ, ∀ i, x i = p i + t * (q i - p i)) :
    ∃ i j : Fin n,
      ((q i-p i)*(x j-p j)-(q j-p j)*(x i-p i)) ≠ 0 := by
  obtain ⟨i, hi⟩ : ∃ i, q i-p i ≠ 0 := by
    by_contra! hh
    exact hpq (funext fun i => (sub_eq_zero.mp (hh i)).symm)
  let t := (x i-p i)/(q i-p i)
  have e (j : Fin n) : (q i-p i)*(x j-p j) = (q j-p j)*(x i-p i) ↔
      x j = p j + t*(q j-p j) := by
    constructor
    · intro hh
      have hEq : x j-p j = t*(q j-p j) := by
        dsimp [t]
        apply (mul_left_cancel₀ hi)
        field_simp
        linear_combination hh
      linear_combination hEq
    · intro hh
      rw [hh]
      dsimp [t]
      field_simp
      ring
  by_contra! hz
  apply hnon
  refine ⟨t, fun j => (e j).mp ?_⟩
  exact sub_eq_zero.mp (hz i j)

#print axioms support_contains
#print axioms pair_separator
end Springer.SparseInterpolation
