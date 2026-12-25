import Mathlib

/-!
# Discrete conformal subdivision

This module formalises the local metric construction from the proposed
1-to-3 subdivision rule. It lives in its own namespace and does not import
or alter the Leinster or Ultracategories developments.

The geometric theorem still needs a separate formalisation of triangulated
complexes and discrete conformal equivalence. The results here establish
the Euclidean corner-triangle inequalities and the algebraic factorisation
under vertex scaling.
-/

namespace DiscreteConformal

/-- Side lengths of a nondegenerate Euclidean triangle.
The convention is a = |BC|, b = |CA|, c = |AB|. -/
structure TriangleMetric where
  a : ℝ
  b : ℝ
  c : ℝ
  ha : 0 < a
  hb : 0 < b
  hc : 0 < c
  hab : c < a + b
  hbc : a < b + c
  hca : b < c + a

/-- Distance from the new face vertex to the old vertex opposite side a. -/
noncomputable def spokeA (T : TriangleMetric) : ℝ :=
  2 * T.b * T.c / (T.a + T.b + T.c)

/-- Cyclic spoke opposite side b. -/
noncomputable def spokeB (T : TriangleMetric) : ℝ :=
  2 * T.c * T.a / (T.a + T.b + T.c)

/-- Cyclic spoke opposite side c. -/
noncomputable def spokeC (T : TriangleMetric) : ℝ :=
  2 * T.a * T.b / (T.a + T.b + T.c)

/-- Common numerator factor: each spoke is this factor divided by its opposite side. -/
noncomputable def scaleFactor (T : TriangleMetric) : ℝ :=
  2 * T.a * T.b * T.c / (T.a + T.b + T.c)

lemma perimeter_pos (T : TriangleMetric) : 0 < T.a + T.b + T.c := by
  positivity

lemma spokeA_pos (T : TriangleMetric) : 0 < spokeA T := by
  unfold spokeA
  positivity

lemma spokeB_pos (T : TriangleMetric) : 0 < spokeB T := by
  unfold spokeB
  positivity

lemma spokeC_pos (T : TriangleMetric) : 0 < spokeC T := by
  unfold spokeC
  positivity

lemma scaleFactor_pos (T : TriangleMetric) : 0 < scaleFactor T := by
  unfold scaleFactor
  positivity

/-- The three lengths spokeA, spokeB, and the old side c form a corner triangle. -/
theorem cornerTriangleAB (T : TriangleMetric) :
    T.c < spokeA T + spokeB T ∧
    spokeB T < spokeA T + T.c ∧
    spokeA T < spokeB T + T.c := by
  have hp := perimeter_pos T
  constructor
  · unfold spokeA spokeB
    field_simp [ne_of_gt hp]
    nlinarith [mul_pos T.hc (sub_pos.mpr T.hab)]
  constructor
  · unfold spokeA spokeB
    field_simp [ne_of_gt hp]
    nlinarith [mul_pos T.hc T.hb, mul_pos T.hc T.hbc]
  · unfold spokeA spokeB
    field_simp [ne_of_gt hp]
    nlinarith [mul_pos T.hc T.ha, mul_pos T.hc T.hca]

/-- The other two corner triangles follow by cyclic relabelling. -/
theorem cornerTriangleBC (T : TriangleMetric) :
    T.a < spokeB T + spokeC T ∧
    spokeC T < spokeB T + T.a ∧
    spokeB T < spokeC T + T.a := by
  have h := cornerTriangleAB
    ⟨T.b, T.c, T.a, T.hb, T.hc, T.ha, T.hbc, T.hca, T.hab⟩
  simpa [spokeA, spokeB, spokeC, add_comm, add_left_comm, add_assoc] using h

/-- The remaining corner triangle follows by cyclic relabelling. -/
theorem cornerTriangleCA (T : TriangleMetric) :
    T.b < spokeC T + spokeA T ∧
    spokeA T < spokeC T + T.b ∧
    spokeC T < spokeA T + T.b := by
  have h := cornerTriangleAB
    ⟨T.c, T.a, T.b, T.hc, T.ha, T.hb, T.hca, T.hab, T.hbc⟩
  simpa [spokeA, spokeB, spokeC, add_comm, add_left_comm, add_assoc] using h

/-- The face spokes have the common-factor representation t/a, t/b, t/c. -/
theorem spokeA_eq_factor_div (T : TriangleMetric) :
    spokeA T = scaleFactor T / T.a := by
  unfold spokeA scaleFactor
  have ha : T.a ≠ 0 := ne_of_gt T.ha
  have hp : T.a + T.b + T.c ≠ 0 := ne_of_gt (perimeter_pos T)
  field_simp
  <;> ring

theorem spokeB_eq_factor_div (T : TriangleMetric) :
    spokeB T = scaleFactor T / T.b := by
  unfold spokeB scaleFactor
  have hb : T.b ≠ 0 := ne_of_gt T.hb
  have hp : T.a + T.b + T.c ≠ 0 := ne_of_gt (perimeter_pos T)
  field_simp
  <;> ring

theorem spokeC_eq_factor_div (T : TriangleMetric) :
    spokeC T = scaleFactor T / T.c := by
  unfold spokeC scaleFactor
  have hc : T.c ≠ 0 := ne_of_gt T.hc
  have hp : T.a + T.b + T.c ≠ 0 := ne_of_gt (perimeter_pos T)
  field_simp
  <;> ring

/--
If old sides change by vertex scaling a ↦ yz·a, b ↦ zx·b, c ↦ xy·c,
then the new spoke opposite a scales by t'/t/(yz).
-/
theorem spokeA_vertexScaling
    (T U : TriangleMetric) (x y z : ℝ)
    (hx : 0 < x) (hy : 0 < y) (hz : 0 < z)
    (ha : U.a = y * z * T.a)
    (hb : U.b = z * x * T.b)
    (hc : U.c = x * y * T.c) :
    spokeA U =
      (scaleFactor U / scaleFactor T / (x * y * z)) *
        x * spokeA T := by
  rw [spokeA_eq_factor_div U, spokeA_eq_factor_div T, ha]
  have hT : scaleFactor T ≠ 0 := ne_of_gt (scaleFactor_pos T)
  have hA : T.a ≠ 0 := ne_of_gt T.ha
  have hX : x ≠ 0 := ne_of_gt hx
  have hY : y ≠ 0 := ne_of_gt hy
  have hZ : z ≠ 0 := ne_of_gt hz
  field_simp
  <;> ring

/-- Cyclic vertex-scaling identity for the spoke opposite b. -/
theorem spokeB_vertexScaling
    (T U : TriangleMetric) (x y z : ℝ)
    (hx : 0 < x) (hy : 0 < y) (hz : 0 < z)
    (ha : U.a = y * z * T.a)
    (hb : U.b = z * x * T.b)
    (hc : U.c = x * y * T.c) :
    spokeB U =
      (scaleFactor U / scaleFactor T / (x * y * z)) *
        y * spokeB T := by
  rw [spokeB_eq_factor_div U, spokeB_eq_factor_div T, hb]
  have hT : scaleFactor T ≠ 0 := ne_of_gt (scaleFactor_pos T)
  have hB : T.b ≠ 0 := ne_of_gt T.hb
  have hX : x ≠ 0 := ne_of_gt hx
  have hY : y ≠ 0 := ne_of_gt hy
  have hZ : z ≠ 0 := ne_of_gt hz
  field_simp
  <;> ring

/-- Cyclic vertex-scaling identity for the spoke opposite c. -/
theorem spokeC_vertexScaling
    (T U : TriangleMetric) (x y z : ℝ)
    (hx : 0 < x) (hy : 0 < y) (hz : 0 < z)
    (ha : U.a = y * z * T.a)
    (hb : U.b = z * x * T.b)
    (hc : U.c = x * y * T.c) :
    spokeC U =
      (scaleFactor U / scaleFactor T / (x * y * z)) *
        z * spokeC T := by
  rw [spokeC_eq_factor_div U, spokeC_eq_factor_div T, hc]
  have hT : scaleFactor T ≠ 0 := ne_of_gt (scaleFactor_pos T)
  have hC : T.c ≠ 0 := ne_of_gt T.hc
  have hX : x ≠ 0 := ne_of_gt hx
  have hY : y ≠ 0 := ne_of_gt hy
  have hZ : z ≠ 0 := ne_of_gt hz
  field_simp
  <;> ring

end DiscreteConformal
