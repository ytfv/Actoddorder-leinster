import Mathlib
import Leinster.CandidateProductSplit
import Leinster.SecondCandidateProductSplit

namespace Leinster

/-- The two independently certified concrete odd-order nonabelian
Leinster examples have different orders. -/
theorem two_distinct_odd_order_nonabelian_leinster_orders :
    ∃ n m : ℕ, n ≠ m ∧
      HasOddOrderNonabelianLeinster n ∧
      HasOddOrderNonabelianLeinster m := by
  refine ⟨38886939, 164633066325, ?_, ?_, ?_⟩
  · norm_num
  · exact candidate_has_odd_order_nonabelian_leinster
  · exact secondCandidate_has_odd_order_nonabelian_leinster

/-- A two-element index type records both certified orders without
conflating the examples into a single witness. -/
def knownOddLeinsterOrder : Fin 2 → ℕ
  | 0 => 38886939
  | 1 => 164633066325

/-- Every entry in the two-element certificate is witnessed by a
finite odd-order nonabelian Leinster group. -/
theorem knownOddLeinsterOrder_has_witness (i : Fin 2) :
    HasOddOrderNonabelianLeinster (knownOddLeinsterOrder i) := by
  fin_cases i
  · exact candidate_has_odd_order_nonabelian_leinster
  · exact secondCandidate_has_odd_order_nonabelian_leinster

/-- The two certified orders are strictly increasing in the index. -/
theorem knownOddLeinsterOrder_strictMono :
    StrictMono knownOddLeinsterOrder := by
  intro i j hij
  fin_cases i <;> fin_cases j <;> norm_num [knownOddLeinsterOrder] at *

end Leinster
