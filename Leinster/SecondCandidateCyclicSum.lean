import Leinster.CyclicNormalSum
import Leinster.SecondCandidateZMStructure

namespace Leinster

/-- The cyclic index-three subgroup of the second core contributes sigma(9m). -/
theorem secondCandidateH_normalSubgroupOrderSum :
    normalSubgroupOrderSum SecondCandidateH = 1445808 := by
  letI : IsCyclic SecondCandidateH := secondCandidateH_isCyclic
  rw [normalSubgroupOrderSum_cyclic, secondCandidateH_card]
  change (∑ d ∈ Nat.divisors 787059, d) = 1445808
  rw [Nat.sum_divisors (by norm_num : 787059 ≠ 0)]
  norm_num [Nat.primeFactors, Nat.factorization]

end Leinster
