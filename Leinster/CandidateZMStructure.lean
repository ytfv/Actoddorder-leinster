import Mathlib
import Leinster.CandidateZM

/-!
# The cyclic action-kernel subgroup of the concrete ZM core

The kernel of the C27 action is C9. Its preimage in the semidirect
product is C1729 × C9, hence cyclic of order 15561. This is the
index-three cyclic normal subgroup used in the elementary normal
subgroup classification of the core.
-/

namespace Leinster

/-- The order-nine kernel of the action C27 → Aut(C1729). -/
abbrev CandidateL := candidateZMAction.ker

/-- The preimage of the action kernel in the semidirect product. -/
abbrev CandidateH : Subgroup CandidateCore :=
  Subgroup.comap SemidirectProduct.rightHom CandidateL

/-- On the action kernel, the semidirect product law is the direct product law. -/
noncomputable def candidateHEquivProd :
    CandidateH ≃* CandidateV × CandidateL where
  toFun x := (x.1.left, ⟨x.1.right, x.2⟩)
  invFun p := ⟨⟨p.1, p.2.1⟩, p.2.2⟩
  left_inv x := by
    apply Subtype.ext
    apply SemidirectProduct.ext <;> rfl
  right_inv p := by
    rcases p with ⟨v, l⟩
    rfl
  map_mul' x y := by
    apply Prod.ext
    · change (x.1 * y.1).left = x.1.left * y.1.left
      rw [SemidirectProduct.mul_left]
      have hx : candidateZMAction x.1.right = 1 :=
        (MonoidHom.mem_ker).1 x.2
      rw [hx]
      simp
    · rfl

/-- The action-kernel preimage has order 15561. -/
theorem candidateH_card : Nat.card CandidateH = 15561 := by
  rw [Nat.card_congr candidateHEquivProd.toEquiv, Nat.card_prod]
  have hV : Nat.card CandidateV = 1729 := by
    norm_num [CandidateV]
  rw [hV, candidateZMAction_kernel_card]
  norm_num

/-- The action-kernel preimage is normal in the full core. -/
theorem candidateH_normal : CandidateH.Normal := by
  constructor
  intro x hx g
  change (g.1 * x.1 * g.1⁻¹).right ∈ candidateZMAction.ker
  have hker : candidateZMAction.ker.Normal := MonoidHom.normal_ker _
  have h := hker.conj_mem x.1.right hx g.1.right
  simpa using h

/-- The subgroup C1729 is cyclic. -/
theorem candidateV_isCyclic : IsCyclic CandidateV := by
  infer_instance

/-- The action kernel is cyclic as a subgroup of the cyclic complement. -/
theorem candidateL_isCyclic : IsCyclic CandidateL := by
  infer_instance

/-- The index-three normal subgroup CandidateH is cyclic. -/
theorem candidateH_isCyclic : IsCyclic CandidateH := by
  rw [candidateHEquivProd.isCyclic, Group.isCyclic_prod_iff]
  refine ⟨candidateV_isCyclic, candidateL_isCyclic, ?_⟩
  rw [show Nat.card CandidateV = 1729 by norm_num [CandidateV],
    candidateZMAction_kernel_card]
  norm_num [Nat.Coprime]

end Leinster
