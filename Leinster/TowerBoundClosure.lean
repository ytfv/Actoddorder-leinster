import Leinster.TowerGrowth
import Leinster.TowerSmallSearch

namespace Leinster

/-- The growth bound closes the finite scan over all positive tower levels:
    for corrections at most 1000 the only match is (3, 833). -/
theorem correctionMatches_small_complete (t n : ℕ)
    (ht : 0 < t) (hn : n ≤ 1000) (h : correctionMatches t n) :
    t = 3 ∧ n = 833 := by
  have hg : 3 ^ t < 2 * n := by
    cases t with
    | zero => omega
    | succ t => exact correctionMatches_growth t n h
  have ht' : t ≤ 6 := by
    by_contra hbad
    have hpow : 3 ^ 7 ≤ 3 ^ t :=
      Nat.pow_le_pow_right (by decide : 0 < 3) (by omega)
    norm_num at hpow
    omega
  have hm : n ∈ correctionCandidates t 1000 := by
    apply (mem_correctionCandidates t 1000 n).2
    exact ⟨h.1, hn, h⟩
  interval_cases t <;>
    simp [correctionCandidates_one, correctionCandidates_two,
      correctionCandidates_three, correctionCandidates_four,
      correctionCandidates_five, correctionCandidates_six] at hm
  exact ⟨rfl, hm⟩

end Leinster
