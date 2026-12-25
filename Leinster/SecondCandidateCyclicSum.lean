import Leinster.CyclicNormalSum
import Leinster.SecondCandidateZMStructure

namespace Leinster

/-- The cyclic index-three subgroup of the second core contributes sigma(9m). -/
theorem secondCandidateH_normalSubgroupOrderSum :
    normalSubgroupOrderSum SecondCandidateH = 1445808 := by
  letI : Fintype SecondCandidateH :=
    Fintype.ofEquiv (SecondCandidateV × SecondCandidateL)
      secondCandidateHEquivProd.symm
  rw [normalSubgroupOrderSum_cyclic, secondCandidateH_card]
  norm_num [Nat.divisors]

end Leinster
