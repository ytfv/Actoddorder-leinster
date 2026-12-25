import Mathlib

/-!
# Explicit order-three scalar data for the candidate action

The generator of C_27 acts on the C_7, C_13, and C_19 coordinates by
multiplication by 2, 3, and 7 respectively. These elementary certificates
check that each scalar is nontrivial and has cube one.
-/

namespace Leinster

theorem scalar_seven_cube : (2 : ZMod 7) ^ 3 = 1 := by decide
theorem scalar_seven_ne_one : (2 : ZMod 7) ≠ 1 := by decide
theorem scalar_thirteen_cube : (3 : ZMod 13) ^ 3 = 1 := by decide
theorem scalar_thirteen_ne_one : (3 : ZMod 13) ≠ 1 := by decide
theorem scalar_nineteen_cube : (7 : ZMod 19) ^ 3 = 1 := by decide
theorem scalar_nineteen_ne_one : (7 : ZMod 19) ≠ 1 := by decide

/-- The nontrivial order-three scalar on F₇ has no nonzero fixed point. -/
theorem scalar_seven_fixed_point_eq_zero (x : ZMod 7)
    (h : (2 : ZMod 7) * x = x) : x = 0 := by
  haveI : Fact (Nat.Prime 7) := ⟨by norm_num⟩
  have h' : (1 : ZMod 7) * x = 0 := by linear_combination h
  simpa using h'

/-- The nontrivial order-three scalar on F₁₃ has no nonzero fixed point. -/
theorem scalar_thirteen_fixed_point_eq_zero (x : ZMod 13)
    (h : (3 : ZMod 13) * x = x) : x = 0 := by
  haveI : Fact (Nat.Prime 13) := ⟨by norm_num⟩
  have h' : (2 : ZMod 13) * x = 0 := by linear_combination h
  let u : (ZMod 13)ˣ := ZMod.unitOfCoprime 2 (by norm_num [Nat.Coprime])
  have hu : (u : ZMod 13) = 2 := by rfl
  have hne : (2 : ZMod 13) ≠ 0 := by
    intro h
    have hm := (ZMod.natCast_eq_natCast_iff 2 0 13).mp h
    norm_num [Nat.ModEq] at hm
  calc
    x = (2 : ZMod 13)⁻¹ * ((2 : ZMod 13) * x) := by
      rw [← mul_assoc, inv_mul_cancel₀ hne, one_mul]
    _ = 0 := by rw [h', mul_zero]

/-- The nontrivial order-three scalar on F₁₉ has no nonzero fixed point. -/
theorem scalar_nineteen_fixed_point_eq_zero (x : ZMod 19)
    (h : (7 : ZMod 19) * x = x) : x = 0 := by
  haveI : Fact (Nat.Prime 19) := ⟨by norm_num⟩
  have h' : (6 : ZMod 19) * x = 0 := by linear_combination h
  let u : (ZMod 19)ˣ := ZMod.unitOfCoprime 6 (by norm_num [Nat.Coprime])
  have hu : (u : ZMod 19) = 6 := by rfl
  have hne : (6 : ZMod 19) ≠ 0 := by
    intro h
    have hm := (ZMod.natCast_eq_natCast_iff 6 0 19).mp h
    norm_num [Nat.ModEq] at hm
  calc
    x = (6 : ZMod 19)⁻¹ * ((6 : ZMod 19) * x) := by
      rw [← mul_assoc, inv_mul_cancel₀ hne, one_mul]
    _ = 0 := by rw [h', mul_zero]

/-- The simultaneous fixed points of the three coordinate scalars are trivial. -/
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
