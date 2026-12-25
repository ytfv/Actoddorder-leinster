import Mathlib

/-!
# Explicit order-three scalar data for the candidate action

The generator of C_27 acts on the C_7, C_13, and C_19 coordinates by
multiplication by 2, 3, and 7 respectively.  These elementary certificates
check that each scalar is nontrivial and has cube one.
-/

namespace Leinster

theorem scalar_seven_cube :
    (2 : ZMod 7) ^ 3 = 1 := by
  decide

theorem scalar_seven_ne_one :
    (2 : ZMod 7) ≠ 1 := by
  decide

theorem scalar_thirteen_cube :
    (3 : ZMod 13) ^ 3 = 1 := by
  decide

theorem scalar_thirteen_ne_one :
    (3 : ZMod 13) ≠ 1 := by
  decide

theorem scalar_nineteen_cube :
    (7 : ZMod 19) ^ 3 = 1 := by
  decide

theorem scalar_nineteen_ne_one :
    (7 : ZMod 19) ≠ 1 := by
  decide


/--
The nontrivial order-three scalar on F₇ has no nonzero fixed point.
This is the coordinate-level fixed-point-free fact used by the
semidirect-product center argument.
-/
theorem scalar_seven_fixed_point_eq_zero (x : ZMod 7)
    (h : (2 : ZMod 7) * x = x) : x = 0 := by
  have h' : (1 : ZMod 7) * x = 0 := by
    calc
      (1 : ZMod 7) * x = (2 : ZMod 7) * x - x := by ring
      _ = 0 := sub_eq_zero.mpr h
  simpa using h'

/-- The nontrivial order-three scalar on F₁₃ has no nonzero fixed point. -/
theorem scalar_thirteen_fixed_point_eq_zero (x : ZMod 13)
    (h : (3 : ZMod 13) * x = x) : x = 0 := by
  have h' : (2 : ZMod 13) * x = 0 := by
    calc
      (2 : ZMod 13) * x = (3 : ZMod 13) * x - x := by ring
      _ = 0 := sub_eq_zero.mpr h
  letI : Fact (Nat.Prime 13) := ⟨by norm_num⟩
  rcases mul_eq_zero.mp h' with hzero | hx
  · have hval := congrArg ZMod.val hzero
    change 2 % 13 = 0 at hval
    norm_num at hval
  · exact hx

/-- The nontrivial order-three scalar on F₁₉ has no nonzero fixed point. -/
theorem scalar_nineteen_fixed_point_eq_zero (x : ZMod 19)
    (h : (7 : ZMod 19) * x = x) : x = 0 := by
  have h' : (6 : ZMod 19) * x = 0 := by
    calc
      (6 : ZMod 19) * x = (7 : ZMod 19) * x - x := by ring
      _ = 0 := sub_eq_zero.mpr h
  letI : Fact (Nat.Prime 19) := ⟨by norm_num⟩
  rcases mul_eq_zero.mp h' with hzero | hx
  · have hval := congrArg ZMod.val hzero
    change 6 % 19 = 0 at hval
    norm_num at hval
  · exact hx

/--
The simultaneous fixed points of the three coordinate scalars on
C₇ × C₁₃ × C₁₉ are trivial.
-/
theorem candidate_coordinate_action_fixed_points
    (x : ZMod 7 × ZMod 13 × ZMod 19)
    (h7 : (2 : ZMod 7) * x.1 = x.1)
    (h13 : (3 : ZMod 13) * x.2.1 = x.2.1)
    (h19 : (7 : ZMod 19) * x.2.2 = x.2.2) :
    x = (0, 0, 0) := by
  obtain ⟨x7, x13, x19⟩ := x
  simp only [Prod.mk.injEq]
  exact ⟨scalar_seven_fixed_point_eq_zero x7 h7,
    scalar_thirteen_fixed_point_eq_zero x13 h13,
    scalar_nineteen_fixed_point_eq_zero x19 h19⟩

/--
The simultaneous fixed points of the scalar action on the two-dimensional
F₇-module are trivial.  This is the repeated-coordinate case needed for
(C₇)² in the mixed elementary-module kernel.
-/
theorem candidate_C7sq_action_fixed_points
    (x : ZMod 7 × ZMod 7)
    (h₁ : (2 : ZMod 7) * x.1 = x.1)
    (h₂ : (2 : ZMod 7) * x.2 = x.2) :
    x = (0, 0) := by
  obtain ⟨x₁, x₂⟩ := x
  simp only [Prod.mk.injEq]
  exact ⟨scalar_seven_fixed_point_eq_zero x₁ h₁,
    scalar_seven_fixed_point_eq_zero x₂ h₂⟩

/--
The full mixed module has trivial fixed-point subgroup under the
coordinatewise scalar action, including both F₇ coordinates.
-/
theorem candidate_mixed_module_action_fixed_points
    (x : (ZMod 7 × ZMod 7) × ZMod 13 × ZMod 19)
    (h₇₁ : (2 : ZMod 7) * x.1.1 = x.1.1)
    (h₇₂ : (2 : ZMod 7) * x.1.2 = x.1.2)
    (h₁₃ : (3 : ZMod 13) * x.2.1 = x.2.1)
    (h₁₉ : (7 : ZMod 19) * x.2.2 = x.2.2) :
    x = ((0, 0), 0, 0) := by
  obtain ⟨⟨x₇₁, x₇₂⟩, x₁₃, x₁₉⟩ := x
  simp only [Prod.mk.injEq]
  exact ⟨⟨scalar_seven_fixed_point_eq_zero x₇₁ h₇₁,
      scalar_seven_fixed_point_eq_zero x₇₂ h₇₂⟩,
    scalar_thirteen_fixed_point_eq_zero x₁₃ h₁₃,
    scalar_nineteen_fixed_point_eq_zero x₁₉ h₁₉⟩


end Leinster
