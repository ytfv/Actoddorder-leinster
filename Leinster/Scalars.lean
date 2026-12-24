import Mathlib

/-!
# Explicit order-three scalar data for the candidate action

The generator of C_27 acts on the C_7, C_13, and C_19 coordinates by
multiplication by 2, 3, and 7 respectively.  These elementary certificates
check that each scalar is nontrivial and has cube one.
-/

namespace Leinster

/-- Multiplication by a scalar coprime to the modulus is injective on
`ZMod`; the proof uses only the representative bound. -/
theorem zmod_mul_eq_zero_of_coprime
    {n c : ℕ} (hn : 0 < n) (hcop : Nat.Coprime c n)
    (x : ZMod n) (h : (c : ZMod n) * x = 0) : x = 0 := by
  have hval : (c * x.val) % n = 0 := by
    simpa using congrArg ZMod.val h
  have hdiv : n ∣ c * x.val := Nat.dvd_of_mod_eq_zero hval
  have hdivx : n ∣ x.val :=
    Nat.Coprime.dvd_of_dvd_mul_left hcop.symm hdiv
  have hx0 : x.val = 0 := by
    rcases hdivx with ⟨k, hk⟩
    have hxlt := x.val_lt
    omega
  apply ZMod.val_injective
  simpa [hx0]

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
      _ = x - x := by rw [h]
      _ = 0 := by ring
  simpa using h'

/-- The nontrivial order-three scalar on F₁₃ has no nonzero fixed point. -/
theorem scalar_thirteen_fixed_point_eq_zero (x : ZMod 13)
    (h : (3 : ZMod 13) * x = x) : x = 0 := by
  have h' : (2 : ZMod 13) * x = 0 := by
    calc
      (2 : ZMod 13) * x = (3 : ZMod 13) * x - x := by ring
      _ = x - x := by rw [h]
      _ = 0 := by ring
  exact zmod_mul_eq_zero_of_coprime (by norm_num)
    (by norm_num : Nat.Coprime 2 13) x h'

/-- The nontrivial order-three scalar on F₁₉ has no nonzero fixed point. -/
theorem scalar_nineteen_fixed_point_eq_zero (x : ZMod 19)
    (h : (7 : ZMod 19) * x = x) : x = 0 := by
  have h' : (6 : ZMod 19) * x = 0 := by
    calc
      (6 : ZMod 19) * x = (7 : ZMod 19) * x - x := by ring
      _ = x - x := by rw [h]
      _ = 0 := by ring
  exact zmod_mul_eq_zero_of_coprime (by norm_num)
    (by norm_num : Nat.Coprime 6 19) x h'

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
