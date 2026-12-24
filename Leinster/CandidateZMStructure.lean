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


/--
The commutator map v ↦ [b,v] on the cyclic kernel is a group
endomorphism. Its kernel is the fixed-point set of the scalar action.
-/
def candidateZMScalarCommutatorHom : CandidateV →* CandidateV where
  toFun v := candidateZMScalarAut v * v⁻¹
  map_one' := by simp
  map_mul' x y := by
    simp [mul_assoc, mul_comm, mul_left_comm]

/-- The scalar commutator map is injective. -/
theorem candidateZMScalarCommutatorHom_injective :
    Function.Injective candidateZMScalarCommutatorHom := by
  intro x y hxy
  have hz : candidateZMScalarCommutatorHom (x * y⁻¹) = 1 := by
    rw [map_mul, map_inv, hxy]
    simp
  have hfix : candidateZMScalarAut (x * y⁻¹) = x * y⁻¹ := by
    have hmul :
        candidateZMScalarAut (x * y⁻¹) * (x * y⁻¹)⁻¹ = 1 := by
      simpa [candidateZMScalarCommutatorHom] using hz
    exact (mul_inv_eq_one.mp hmul)
  have h := candidateZMScalar_fixed_eq_one (x * y⁻¹) hfix
  exact (mul_inv_eq_one.mp h)

/-- The scalar commutator map is surjective because the kernel is finite. -/
theorem candidateZMScalarCommutatorHom_surjective :
    Function.Surjective candidateZMScalarCommutatorHom :=
  Finite.surjective_of_injective candidateZMScalarCommutatorHom_injective


/--
Every nontrivial value of the complement action is fixed-point-free on V.
The action image is cyclic of order three, so its nonidentity elements are
the scalar and its square.
-/
theorem candidateZMAction_fixed_eq_one_of_not_mem_ker
    (k : CandidateK) (hk : k ∉ candidateZMAction.ker)
    (x : CandidateV) (h : candidateZMAction k x = x) : x = 1 := by
  have hmem : candidateZMAction k ∈ Subgroup.zpowers candidateZMScalarAut := by
    have hmem' : candidateZMAction k ∈ candidateZMAction.range := ⟨k, rfl⟩
    rw [candidateZMAction_range_eq] at hmem'
    exact hmem'
  rcases Subgroup.mem_zpowers_iff.mp hmem with ⟨n, hn⟩
  have hnot : candidateZMScalarAut ^ n ≠ 1 := by
    intro h1
    apply hk
    change candidateZMAction k = 1
    rw [← hn]
    exact h1
  have hmod : n % 3 ≠ 0 := by
    intro hz
    apply hnot
    rw [zpow_mod_orderOf, candidateZMScalarAut_order]
    simp [hz]
  have hcases : n % 3 = 1 ∨ n % 3 = 2 := by omega
  have hAn : candidateZMScalarAut ^ n x = x := by
    simpa [← hn] using h
  rcases hcases with h1 | h2
  · have heq : candidateZMScalarAut ^ n = candidateZMScalarAut := by
      rw [zpow_mod_orderOf, candidateZMScalarAut_order]
      norm_num [h1]
    exact candidateZMScalar_fixed_eq_one x (by simpa [heq] using hAn)
  · have heq : candidateZMScalarAut ^ n = candidateZMScalarAut ^ 2 := by
      rw [zpow_mod_orderOf, candidateZMScalarAut_order]
      norm_num [h2]
    exact candidateZMScalar_sq_fixed_eq_one x (by simpa [heq] using hAn)

/-- The commutator map for any complement element outside the action kernel. -/
def candidateZMActionCommutatorHom (k : CandidateK) : CandidateV →* CandidateV where
  toFun v := candidateZMAction k v * v⁻¹
  map_one' := by simp
  map_mul' x y := by
    simp [mul_assoc, mul_comm, mul_left_comm]

/-- The commutator map is bijective whenever the complement acts nontrivially. -/
theorem candidateZMActionCommutatorHom_surjective
    (k : CandidateK) (hk : k ∉ candidateZMAction.ker) :
    Function.Surjective (candidateZMActionCommutatorHom k) := by
  apply Finite.surjective_of_injective
  intro x y hxy
  have hz : candidateZMActionCommutatorHom k (x * y⁻¹) = 1 := by
    rw [map_mul, map_inv, hxy]
    simp
  have hfix : candidateZMAction k (x * y⁻¹) = x * y⁻¹ := by
    have hmul :
        candidateZMAction k (x * y⁻¹) * (x * y⁻¹)⁻¹ = 1 := by
      simpa [candidateZMActionCommutatorHom] using hz
    exact (mul_inv_eq_one.mp hmul)
  have h := candidateZMAction_fixed_eq_one_of_not_mem_ker k hk
    (x * y⁻¹) hfix
  exact (mul_inv_eq_one.mp h)


/--
Every subgroup of a normal cyclic subgroup is normal in the ambient
group. The proof uses uniqueness of subgroups of a given order in a
cyclic group.
-/
theorem normal_of_le_normal_cyclic
    {G : Type*} [Group G]
    (H : Subgroup G) (hH : H.Normal) [IsCyclic H]
    (N : Subgroup G) (hN : N ≤ H) :
    N.Normal := by
  classical
  let N' : Subgroup H := Subgroup.comap H.subtype N
  constructor
  intro x hx g
  have hxH : x ∈ H := hN hx
  let xH : H := ⟨x, hxH⟩
  have hyH : g * x * g⁻¹ ∈ H := hH.conj_mem x hxH g
  let yH : H := ⟨g * x * g⁻¹, hyH⟩
  have hxN' : xH ∈ N' := hx
  have horder : orderOf yH = orderOf xH := by
    simp [xH, yH, orderOf_conj]
  have hdiv : orderOf yH ∣ Nat.card N' := by
    rw [horder]
    exact Subgroup.orderOf_dvd_natCard N' hxN'
  have hle : Subgroup.zpowers yH ≤ N' := by
    apply (IsCyclic.subgroup_le_iff_card_dvd).2
    simpa [Nat.card_zpowers] using hdiv
  have hyZ : yH ∈ Subgroup.zpowers yH :=
    Subgroup.mem_zpowers_iff.mpr ⟨1, by simp⟩
  have hyN' : yH ∈ N' := hle hyZ
  change (g * x * g⁻¹) ∈ N at hyN'
  exact hyN'



/--
Any element of C27 outside the order-nine action kernel is a generator.
The kernel is the unique subgroup of order nine in this cyclic 3-group.
-/
theorem candidateK_zpowers_eq_top_of_not_mem_kernel
    (k : CandidateK) (hk : k ∉ CandidateL) :
    Subgroup.zpowers k = ⊤ := by
  have hcardK : Fintype.card CandidateK = 27 := by
    norm_num [CandidateK]
  have hcardL : Nat.card CandidateL = 9 := candidateZMAction_kernel_card
  have hdiv27 : orderOf k ∣ 27 := by
    have h : orderOf k ∣ Fintype.card CandidateK := orderOf_dvd_card
    simpa [hcardK] using h
  have hnot9 : ¬ orderOf k ∣ 9 := by
    intro hdiv
    have hle : Subgroup.zpowers k ≤ CandidateL := by
      apply (IsCyclic.subgroup_le_iff_card_dvd).2
      simpa [Nat.card_zpowers, hcardL] using hdiv
    exact hk (hle (Subgroup.mem_zpowers_iff.mpr ⟨1, by simp⟩))
  have hle27 : orderOf k ≤ 27 := Nat.le_of_dvd (by norm_num) hdiv27
  have horder : orderOf k = 27 := by
    by_contra hneq
    have hlt : orderOf k < 27 := by omega
    interval_cases h : orderOf k <;> norm_num at hdiv27 hnot9 ⊢
  have hcardZ : Nat.card (Subgroup.zpowers k) = 27 := by
    simpa [Nat.card_zpowers, horder]
  have hcardTop : Nat.card (⊤ : Subgroup CandidateK) = 27 := by
    rw [Nat.card_congr Subgroup.topEquiv, hcardK]
  exact (IsCyclic.subgroup_eq_iff_card_eq).2 (by rw [hcardZ, hcardTop])


/-- Conjugating a core element by a V-element isolates the action commutator. -/
theorem candidateCore_left_commutator (x : CandidateCore) (v : CandidateV) :
    SemidirectProduct.inl v * x * SemidirectProduct.inl v⁻¹ * x⁻¹ =
      SemidirectProduct.inl
        ((candidateZMActionCommutatorHom x.right v)⁻¹) := by
  apply SemidirectProduct.ext
  · simp [candidateZMActionCommutatorHom, SemidirectProduct.mul_left,
      SemidirectProduct.mul_right, SemidirectProduct.inv_left,
      SemidirectProduct.inv_right, mul_assoc, mul_comm, mul_left_comm]
  · simp [SemidirectProduct.mul_right, SemidirectProduct.inv_right]

/--
A normal subgroup of the core which is not contained in the cyclic
action-kernel preimage is the whole core.  Its element outside that
preimage induces a surjective commutator map on V, forcing V into the
normal subgroup; that complement element then generates C27.
-/
theorem candidateCore_normal_eq_top_of_not_le_H
    (N : Subgroup CandidateCore) (hN : N.Normal)
    (hnot : ¬ N ≤ CandidateH) : N = ⊤ := by
  classical
  have hexists : ∃ x : CandidateCore, x ∈ N ∧ x ∉ CandidateH := by
    by_contra h
    apply hnot
    intro x hx
    by_contra hxH
    exact h ⟨x, hx, hxH⟩
  obtain ⟨x, hx, hxH⟩ := hexists
  have hk : x.right ∉ CandidateL := by
    change x.right ∉ CandidateL
    exact hxH
  have hV : ∀ v : CandidateV, SemidirectProduct.inl v ∈ N := by
    intro v
    obtain ⟨w, hw⟩ :=
      candidateZMActionCommutatorHom_surjective x.right hk v⁻¹
    have hconj := hN.conj_mem x hx (SemidirectProduct.inl w)
    have hmul := N.mul_mem hconj (N.inv_mem hx)
    have hcomm :
        SemidirectProduct.inl
          ((candidateZMActionCommutatorHom x.right w)⁻¹) ∈ N := by
      simpa [candidateCore_left_commutator] using hmul
    simpa [hw] using hcomm
  have hleft : SemidirectProduct.inl x.left⁻¹ ∈ N := hV _
  have hmul := N.mul_mem hleft hx
  have hright : SemidirectProduct.inr x.right ∈ N := by
    rw [SemidirectProduct.inl_left_mul_inr_right x] at hmul
    simpa using hmul
  have hgenTop := candidateK_zpowers_eq_top_of_not_mem_kernel x.right hk
  have hgenmem : candidateKGenerator ∈ Subgroup.zpowers x.right := by
    rw [hgenTop]
    exact Subgroup.mem_top _
  have hinrGen : SemidirectProduct.inr candidateKGenerator ∈ N := by
    rcases Subgroup.mem_zpowers_iff.mp hgenmem with ⟨n, hn⟩
    rw [hn]
    simpa using N.zpow_mem hright n
  have hrightAll : ∀ k : CandidateK, SemidirectProduct.inr k ∈ N := by
    intro k
    rcases Subgroup.mem_zpowers_iff.mp (candidateKGenerator_generates k)
      with ⟨n, hn⟩
    rw [hn]
    simpa using N.zpow_mem hinrGen n
  apply le_antisymm le_top
  intro z hz
  rw [SemidirectProduct.inl_left_mul_inr_right z]
  exact N.mul_mem (hV z.left) (hrightAll z.right)

end Leinster
