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

set_option maxRecDepth 1000000
set_option maxHeartbeats 2000000

noncomputable section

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

/-- The action-kernel subgroup is finite. -/
noncomputable instance : Fintype CandidateH :=
  Fintype.ofEquiv (CandidateV × CandidateL) candidateHEquivProd.toEquiv.symm

/-- The action-kernel preimage has order 15561. -/
theorem candidateH_card : Nat.card CandidateH = 15561 := by
  rw [Nat.card_congr candidateHEquivProd.toEquiv, Nat.card_prod]
  have hV : Nat.card CandidateV = 1729 := by
    norm_num [CandidateV]
  rw [hV, candidateZMAction_kernel_card]

/-- The action-kernel preimage is normal in the full core. -/
theorem candidateH_normal : CandidateH.Normal := by
  constructor
  intro x hx g
  change (g * x * g⁻¹).right ∈ candidateZMAction.ker
  change x.right ∈ candidateZMAction.ker at hx
  have hker : candidateZMAction.ker.Normal := MonoidHom.normal_ker _
  have h := hker.conj_mem x.right hx g.right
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
    rw [← zpow_mod_orderOf, candidateZMScalarAut_order]
    simp [hz]
  have hcases : n % 3 = 1 ∨ n % 3 = 2 := by omega
  have hAn : (candidateZMScalarAut ^ n) x = x := by
    simpa [← hn] using h
  rcases hcases with h1 | h2
  · have heq : candidateZMScalarAut ^ n = candidateZMScalarAut := by
      rw [← zpow_mod_orderOf, candidateZMScalarAut_order]
      norm_num [h1]
    exact candidateZMScalar_fixed_eq_one x (by simpa [heq] using hAn)
  · have heq : candidateZMScalarAut ^ n = candidateZMScalarAut ^ 2 := by
      rw [← zpow_mod_orderOf, candidateZMScalarAut_order]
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
    [Finite G] (H : Subgroup G) (hH : H.Normal) [IsCyclic H]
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
  let f : H →* H := {
    toFun z := ⟨g * z.1 * g⁻¹, hH.conj_mem z.1 z.2 g⟩
    map_one' := by
      apply Subtype.ext
      simp
    map_mul' z w := by
      apply Subtype.ext
      change g * (z.1 * w.1) * g⁻¹ =
        (g * z.1 * g⁻¹) * (g * w.1 * g⁻¹)
      group
  }
  let fInv : H →* H := {
    toFun z := ⟨g⁻¹ * z.1 * g, by simpa using hH.conj_mem z.1 z.2 g⁻¹⟩
    map_one' := by
      apply Subtype.ext
      simp
    map_mul' z w := by
      apply Subtype.ext
      change g⁻¹ * (z.1 * w.1) * g =
        (g⁻¹ * z.1 * g) * (g⁻¹ * w.1 * g)
      group
  }
  have hfy : f xH = yH := by
    apply Subtype.ext
    rfl
  have horder₁ : orderOf yH ∣ orderOf xH := by
    rw [← hfy]
    exact orderOf_map_dvd f xH
  have hInv : fInv yH = xH := by
    apply Subtype.ext
    simp [fInv, yH, xH, mul_assoc]
  have horder₂ : orderOf xH ∣ orderOf yH := by
    have h := orderOf_map_dvd fInv yH
    simpa [hInv] using h
  have horder : orderOf yH = orderOf xH :=
    Nat.dvd_antisymm horder₁ horder₂
  have hdiv : orderOf yH ∣ Nat.card N' := by
    rw [horder]
    exact Subgroup.orderOf_dvd_natCard N' hxN'
  letI : Fintype H := Fintype.ofFinite H
  letI : Fintype N' := Fintype.ofFinite N'
  letI : Fintype (Subgroup.zpowers yH) := Fintype.ofFinite _
  have hdiv' : Nat.card (Subgroup.zpowers yH) ∣ Nat.card N' := by
    rw [Nat.card_zpowers]
    simpa [horder] using hdiv
  have hle : Subgroup.zpowers yH ≤ N' := by
    exact (IsCyclic.subgroup_le_iff_card_dvd).2 hdiv'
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
    letI : Fintype CandidateL := Fintype.ofFinite _
    letI : Fintype (Subgroup.zpowers k) := Fintype.ofFinite _
    have hdiv' : Nat.card (Subgroup.zpowers k) ∣ Nat.card CandidateL := by
      rw [Nat.card_zpowers, hcardL]
      exact hdiv
    have hle : Subgroup.zpowers k ≤ CandidateL := by
      exact (IsCyclic.subgroup_le_iff_card_dvd).2 hdiv'
    exact hk (hle (Subgroup.mem_zpowers_iff.mpr ⟨1, by simp⟩))
  have hle27 : orderOf k ≤ 27 := Nat.le_of_dvd (by norm_num) hdiv27
  have horder : orderOf k = 27 := by
    by_contra hneq
    have hlt : orderOf k < 27 := by omega
    interval_cases h : orderOf k <;> norm_num [h] at *
  have hcardZ : Nat.card (Subgroup.zpowers k) = 27 := by
    rw [Nat.card_zpowers, horder]
  have hcardTop : Nat.card (⊤ : Subgroup CandidateK) = 27 := by
    simp [Nat.card_eq_fintype_card, hcardK]
  exact (IsCyclic.subgroup_eq_iff_card_eq).2 (by rw [hcardZ, hcardTop])



end

end Leinster
