import Mathlib

namespace CasasAlvero.SelectedTensorFunctionalDigraphRank

/-- If all orientation freedom comes from even cycles of length at least four,
then the number of such cycles is at most floor(t / 4). -/
theorem even_cycle_exponent_bound
    (t v : ℕ)
    (hcycles : 4 * v ≤ t) :
    v ≤ max (t / 4) (t / 3 - 1) := by
  have hv : v ≤ t / 4 := by omega
  exact le_trans hv (le_max_left _ _)

/-- If at least one odd cycle of length at least three is present, the
same-sign orientation exponent is u + v - 1. The vertex budget
3u + 4v ≤ t bounds this by floor(t / 3) - 1. -/
theorem odd_cycle_exponent_bound
    (t u v : ℕ)
    (hcycles : 3 * u + 4 * v ≤ t)
    (hu : 0 < u) :
    u + v - 1 ≤ max (t / 4) (t / 3 - 1) := by
  have hsum : 3 * (u + v) ≤ t := by omega
  have hquot : u + v ≤ t / 3 := by omega
  have htail : u + v - 1 ≤ t / 3 - 1 := by omega
  exact le_trans htail (le_max_right _ _)

/-- The two possible cycle types are both controlled by the exponent
L_t = max(floor(t/4), floor(t/3)-1) used in the generic rank theorem. -/
theorem cycle_exponent_bound
    (t u v : ℕ)
    (hcycles : 3 * u + 4 * v ≤ t) :
    (if u = 0 then v else u + v - 1) ≤
      max (t / 4) (t / 3 - 1) := by
  by_cases hu : u = 0
  · simp [hu]
    have hv : v ≤ t / 4 := by omega
    exact le_trans hv (le_max_left _ _)
  · have hupos : 0 < u := by omega
    simpa [hu] using
      odd_cycle_exponent_bound t u v hcycles hupos

#print axioms even_cycle_exponent_bound
#print axioms odd_cycle_exponent_bound
#print axioms cycle_exponent_bound

end CasasAlvero.SelectedTensorFunctionalDigraphRank
