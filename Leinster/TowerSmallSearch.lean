import Leinster.FiniteCorrectionSearch

namespace Leinster

/-- Exact exhaustive correction search through 1000 at level one. -/
theorem correctionCandidates_one :
    correctionCandidates 1 1000 = ∅ := by
  native_decide

/-- Exact exhaustive correction search through 1000 at level two. -/
theorem correctionCandidates_two :
    correctionCandidates 2 1000 = ∅ := by
  native_decide

/-- Exact exhaustive correction search through 1000 at level four. -/
theorem correctionCandidates_four :
    correctionCandidates 4 1000 = ∅ := by
  native_decide

/-- Exact exhaustive correction search through 1000 at level five. -/
theorem correctionCandidates_five :
    correctionCandidates 5 1000 = ∅ := by
  native_decide

/-- Exact exhaustive correction search through 1000 at level six. -/
theorem correctionCandidates_six :
    correctionCandidates 6 1000 = ∅ := by
  native_decide

/-- Exact exhaustive correction search through 1000 at level seven. -/
theorem correctionCandidates_seven :
    correctionCandidates 7 1000 = ∅ := by
  native_decide

/-- Exact exhaustive correction search through 1000 at level eight. -/
theorem correctionCandidates_eight :
    correctionCandidates 8 1000 = ∅ := by
  native_decide

/-- Exact exhaustive correction search through 1000 at level nine. -/
theorem correctionCandidates_nine :
    correctionCandidates 9 1000 = ∅ := by
  native_decide

/-- The unique correction through 1000 across levels one through nine
is the known level-three correction 833. -/
theorem correctionCandidates_smallLevels :
    correctionCandidates 1 1000 = ∅ ∧
    correctionCandidates 2 1000 = ∅ ∧
    correctionCandidates 3 1000 = {833} ∧
    correctionCandidates 4 1000 = ∅ ∧
    correctionCandidates 5 1000 = ∅ ∧
    correctionCandidates 6 1000 = ∅ ∧
    correctionCandidates 7 1000 = ∅ ∧
    correctionCandidates 8 1000 = ∅ ∧
    correctionCandidates 9 1000 = ∅ := by
  exact ⟨correctionCandidates_one, correctionCandidates_two,
    correctionCandidates_three, correctionCandidates_four,
    correctionCandidates_five, correctionCandidates_six,
    correctionCandidates_seven, correctionCandidates_eight,
    correctionCandidates_nine⟩

end Leinster
