import Mathlib

namespace Springer.PrimitiveAffine

/-- The affine map induced by a diagonal rational torus element on a
free rational root orbit, in a chosen coordinate. -/
def affine (a b x : ℚ) : ℚ := a ^ 2 * x + b

/-- A nonidentity scaling has a rational fixed point, with no topology. -/
theorem affine_fixed (a b : ℚ) (ha : a ^ 2 ≠ 1) :
    affine a b (b / (1 - a ^ 2)) = b / (1 - a ^ 2) := by
  have hd : 1 - a ^ 2 ≠ 0 := sub_ne_zero.mpr (Ne.symm ha)
  unfold affine
  field_simp [hd] <;> ring

/-- The fixed point is unique whenever the linear part is not one. -/
theorem affine_fixed_unique (a b x y : ℚ) (ha : a ^ 2 ≠ 1)
    (hx : affine a b x = x) (hy : affine a b y = y) : x = y := by
  unfold affine at hx hy
  have hp : (a ^ 2 - 1) * (x - y) = 0 := by
    linear_combination hx - hy
  exact sub_eq_zero.mp ((mul_eq_zero.mp hp).resolve_left (sub_ne_zero.mpr ha))

/-- Every commuting family of rational affine maps with one nonidentity
scaling has a common unique rational fixed point. The arithmetic
hypotheses alone are checked here; no assertion about the existence of
a finite torus orbit in the Springer problem is made. -/
theorem common_affine_fixed_point {ι : Type*} (a b : ι → ℚ) (i0 : ι)
    (ha : a i0 ^ 2 ≠ 1)
    (hcomm : ∀ i j x, affine (a i) (b i) (affine (a j) (b j) x) =
      affine (a j) (b j) (affine (a i) (b i) x)) :
    ∃! x : ℚ, ∀ i, affine (a i) (b i) x = x := by
  let x : ℚ := b i0 / (1 - a i0 ^ 2)
  have hx : affine (a i0) (b i0) x = x := affine_fixed _ _ ha
  refine ⟨x, ?_, ?_⟩
  · intro i
    have hix : affine (a i0) (b i0) (affine (a i) (b i) x) =
        affine (a i) (b i) x := by
      rw [hcomm i0 i x, hx]
    exact affine_fixed_unique _ _ _ _ ha hix hx
  · intro y hy
    exact affine_fixed_unique _ _ _ _ ha (hy i0) hx

#print axioms affine_fixed
#print axioms affine_fixed_unique
#print axioms common_affine_fixed_point

end Springer.PrimitiveAffine
