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
  have h' : ((2 : ZMod 7) - 1) * x = 0 := by
    calc
      ((2 : ZMod 7) - 1) * x = (2 : ZMod 7) * x - x := by ring
      _ = x - x := by rw [h]
      _ = 0 := by ring
  norm_num at h'
  exact h'

/-- The nontrivial order-three scalar on F₁₃ has no nonzero fixed point. -/
theorem scalar_thirteen_fixed_point_eq_zero (x : ZMod 13)
    (h : (3 : ZMod 13) * x = x) : x = 0 := by
  letI : Fact (Nat.Prime 13) := ⟨by norm_num⟩
  have h' : ((3 : ZMod 13) - 1) * x = 0 := by
    calc
      ((3 : ZMod 13) - 1) * x = (3 : ZMod 13) * x - x := by ring
      _ = x - x := by rw [h]
      _ = 0 := by ring
  have h' : (2 : ZMod 13) * x = 0 := by
    convert h' using 1 <;> norm_num
  have hu : IsUnit (2 : ZMod 13) := by
    rw [ZMod.isUnit_iff_coprime]
    norm_num
  rcases hu with ⟨u, rfl⟩
  have hzero := congrArg (fun z : ZMod 13 => (↑u⁻¹ : ZMod 13) * z) h'
  simpa [mul_assoc] using hzero

/-- The nontrivial order-three scalar on F₁₉ has no nonzero fixed point. -/
theorem scalar_nineteen_fixed_point_eq_zero (x : ZMod 19)
    (h : (7 : ZMod 19) * x = x) : x = 0 := by
  letI : Fact (Nat.Prime 19) := ⟨by norm_num⟩
  have h' : ((7 : ZMod 19) - 1) * x = 0 := by
    calc
      ((7 : ZMod 19) - 1) * x = (7 : ZMod 19) * x - x := by ring
      _ = x - x := by rw [h]
      _ = 0 := by ring
  have h' : (6 : ZMod 19) * x = 0 := by
    convert h' using 1 <;> norm_num
  have hu : IsUnit (6 : ZMod 19) := by
    rw [ZMod.isUnit_iff_coprime]
    norm_num
  rcases hu with ⟨u, rfl⟩
  have hzero := congrArg (fun z : ZMod 19 => (↑u⁻¹ : ZMod 19) * z) h'
  simpa [mul_assoc] using hzero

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

end Leinster
