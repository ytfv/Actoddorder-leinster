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
  norm_num

theorem scalar_seven_ne_one :
    (2 : ZMod 7) ≠ 1 := by
  norm_num

theorem scalar_thirteen_cube :
    (3 : ZMod 13) ^ 3 = 1 := by
  norm_num

theorem scalar_thirteen_ne_one :
    (3 : ZMod 13) ≠ 1 := by
  norm_num

theorem scalar_nineteen_cube :
    (7 : ZMod 19) ^ 3 = 1 := by
  norm_num

theorem scalar_nineteen_ne_one :
    (7 : ZMod 19) ≠ 1 := by
  norm_num

end Leinster
