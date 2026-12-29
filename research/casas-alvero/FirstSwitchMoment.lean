import Mathlib

namespace CasasAlvero.FirstSwitchMoment

/-- If Newton's identity gives the first nonzero coefficient and the
corresponding normalized Hasse derivative has a common root, then the
witness satisfies the exact power-sum equation. -/
theorem first_switch_power_identity {K : Type*} [Field K]
    (n s : ℕ) (α p b : K)
    (hNewton : (s : K) * (Nat.choose n s : K) * b = -p)
    (hWitness : α ^ s + b = 0) :
    (s : K) * (Nat.choose n s : K) * α ^ s = p := by
  have hα : α ^ s = -b := by
    linear_combination hWitness
  calc
    (s : K) * (Nat.choose n s : K) * α ^ s =
        (s : K) * (Nat.choose n s : K) * (-b) := by
          rw [hα]
    _ = p := by
      linear_combination hNewton

#print axioms first_switch_power_identity

end CasasAlvero.FirstSwitchMoment
