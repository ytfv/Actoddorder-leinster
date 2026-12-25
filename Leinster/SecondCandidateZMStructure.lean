import Mathlib
import Leinster.SecondCandidateZM

/-!
# The cyclic action-kernel subgroup of the second concrete ZM core

The kernel of the C27 action is C9. Its preimage in the semidirect
product is C87451 × C9, hence cyclic of order 787059. This is the
index-three cyclic normal subgroup used in the elementary normal
subgroup classification of the core.
-/

namespace Leinster

set_option maxRecDepth 1000000
set_option maxHeartbeats 2000000

noncomputable section

/-- The order-nine kernel of the action C27 → Aut(C87451). -/
abbrev SecondCandidateL := secondCandidateZMAction.ker

/-- The preimage of the action kernel in the semidirect product. -/
abbrev SecondCandidateH : Subgroup SecondCandidateCore :=
  Subgroup.comap SemidirectProduct.rightHom SecondCandidateL

/-- On the action kernel, the semidirect product law is the direct product law. -/
noncomputable def secondCandidateHEquivProd :
    SecondCandidateH ≃* SecondCandidateV × SecondCandidateL where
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
      have hx : secondCandidateZMAction x.1.right = 1 :=
        (MonoidHom.mem_ker).1 x.2
      rw [hx]
      simp
    · rfl

/-- The action-kernel preimage has order 787059. -/
theorem secondCandidateH_card : Nat.card SecondCandidateH = 787059 := by
  rw [Nat.card_congr secondCandidateHEquivProd.toEquiv, Nat.card_prod]
  have hV : Nat.card SecondCandidateV = 87451 := by
    norm_num [SecondCandidateV]
  rw [hV, secondCandidateZMAction_kernel_card]

/-- The action-kernel preimage is normal in the full core. -/
theorem secondCandidateH_normal : SecondCandidateH.Normal := by
  constructor
  intro x hx g
  change (g * x * g⁻¹).right ∈ secondCandidateZMAction.ker
  change x.right ∈ secondCandidateZMAction.ker at hx
  have hker : secondCandidateZMAction.ker.Normal := MonoidHom.normal_ker _
  have h := hker.conj_mem x.right hx g.right
  simpa using h

/-- The subgroup C87451 is cyclic. -/
theorem secondCandidateV_isCyclic : IsCyclic SecondCandidateV := by
  infer_instance

/-- The action kernel is cyclic as a subgroup of the cyclic complement. -/
theorem secondCandidateL_isCyclic : IsCyclic SecondCandidateL := by
  infer_instance

/-- The index-three normal subgroup SecondCandidateH is cyclic. -/
theorem secondCandidateH_isCyclic : IsCyclic SecondCandidateH := by
  rw [secondCandidateHEquivProd.isCyclic, Group.isCyclic_prod_iff]
  refine ⟨secondCandidateV_isCyclic, secondCandidateL_isCyclic, ?_⟩
  rw [show Nat.card SecondCandidateV = 87451 by norm_num [SecondCandidateV],
    secondCandidateZMAction_kernel_card]
  norm_num [Nat.Coprime]


/--
The commutator map v ↦ [b,v] on the cyclic kernel is a group
endomorphism. Its kernel is the fixed-point set of the scalar action.
-/
def secondCandidateZMScalarCommutatorHom : SecondCandidateV →* SecondCandidateV where
  toFun v := secondCandidateZMScalarAut v * v⁻¹
  map_one' := by simp
  map_mul' x y := by
    simp [mul_assoc, mul_comm, mul_left_comm]

/-- The scalar commutator map is injective. -/
theorem secondCandidateZMScalarCommutatorHom_injective :
    Function.Injective secondCandidateZMScalarCommutatorHom := by
  intro x y hxy
  have hz : secondCandidateZMScalarCommutatorHom (x * y⁻¹) = 1 := by
    rw [map_mul, map_inv, hxy]
    simp
  have hfix : secondCandidateZMScalarAut (x * y⁻¹) = x * y⁻¹ := by
    have hmul :
        secondCandidateZMScalarAut (x * y⁻¹) * (x * y⁻¹)⁻¹ = 1 := by
      simpa [secondCandidateZMScalarCommutatorHom] using hz
    exact (mul_inv_eq_one.mp hmul)
  have h := secondCandidateZMScalar_fixed_eq_one (x * y⁻¹) hfix
  exact (mul_inv_eq_one.mp h)

/-- The scalar commutator map is surjective because the kernel is finite. -/
theorem secondCandidateZMScalarCommutatorHom_surjective :
    Function.Surjective secondCandidateZMScalarCommutatorHom :=
  Finite.surjective_of_injective secondCandidateZMScalarCommutatorHom_injective


/--
Every nontrivial value of the complement action is fixed-point-free on V.
The action image is cyclic of order three, so its nonidentity elements are
the scalar and its square.
-/
theorem secondCandidateZMAction_fixed_eq_one_of_not_mem_ker
    (k : SecondCandidateK) (hk : k ∉ secondCandidateZMAction.ker)
    (x : SecondCandidateV) (h : secondCandidateZMAction k x = x) : x = 1 := by
  have hmem : secondCandidateZMAction k ∈ Subgroup.zpowers secondCandidateZMScalarAut := by
    have hmem' : secondCandidateZMAction k ∈ secondCandidateZMAction.range := ⟨k, rfl⟩
    rw [secondCandidateZMAction_range_eq] at hmem'
    exact hmem'
  rcases Subgroup.mem_zpowers_iff.mp hmem with ⟨n, hn⟩
  have hnot : secondCandidateZMScalarAut ^ n ≠ 1 := by
    intro h1
    apply hk
    change secondCandidateZMAction k = 1
    rw [← hn]
    exact h1
  have hmod : n % 3 ≠ 0 := by
    intro hz
    apply hnot
    rw [← zpow_mod_orderOf, secondCandidateZMScalarAut_order]
    simp [hz]
  have hcases : n % 3 = 1 ∨ n % 3 = 2 := by omega
  have hAn : (secondCandidateZMScalarAut ^ n) x = x := by
    simpa [← hn] using h
  rcases hcases with h1 | h2
  · have heq : secondCandidateZMScalarAut ^ n = secondCandidateZMScalarAut := by
      rw [← zpow_mod_orderOf, secondCandidateZMScalarAut_order]
      norm_num [h1]
    exact secondCandidateZMScalar_fixed_eq_one x (by simpa [heq] using hAn)
  · have heq : secondCandidateZMScalarAut ^ n = secondCandidateZMScalarAut ^ 2 := by
      rw [← zpow_mod_orderOf, secondCandidateZMScalarAut_order]
      norm_num [h2]
    exact secondCandidateZMScalar_sq_fixed_eq_one x (by simpa [heq] using hAn)

/-- The commutator map for any complement element outside the action kernel. -/
def secondCandidateZMActionCommutatorHom (k : SecondCandidateK) : SecondCandidateV →* SecondCandidateV where
  toFun v := secondCandidateZMAction k v * v⁻¹
  map_one' := by simp
  map_mul' x y := by
    simp [mul_assoc, mul_comm, mul_left_comm]

/-- The commutator map is bijective whenever the complement acts nontrivially. -/
theorem secondCandidateZMActionCommutatorHom_surjective
    (k : SecondCandidateK) (hk : k ∉ secondCandidateZMAction.ker) :
    Function.Surjective (secondCandidateZMActionCommutatorHom k) := by
  apply Finite.surjective_of_injective
  intro x y hxy
  have hz : secondCandidateZMActionCommutatorHom k (x * y⁻¹) = 1 := by
    rw [map_mul, map_inv, hxy]
    simp
  have hfix : secondCandidateZMAction k (x * y⁻¹) = x * y⁻¹ := by
    have hmul :
        secondCandidateZMAction k (x * y⁻¹) * (x * y⁻¹)⁻¹ = 1 := by
      simpa [secondCandidateZMActionCommutatorHom] using hz
    exact (mul_inv_eq_one.mp hmul)
  have h := secondCandidateZMAction_fixed_eq_one_of_not_mem_ker k hk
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
theorem secondCandidateK_zpowers_eq_top_of_not_mem_kernel
    (k : SecondCandidateK) (hk : k ∉ SecondCandidateL) :
    Subgroup.zpowers k = ⊤ := by
  have hcardK : Fintype.card SecondCandidateK = 27 := by
    norm_num [SecondCandidateK]
  have hcardL : Nat.card SecondCandidateL = 9 := secondCandidateZMAction_kernel_card
  have hdiv27 : orderOf k ∣ 27 := by
    have h : orderOf k ∣ Fintype.card SecondCandidateK := orderOf_dvd_card
    simpa [hcardK] using h
  have hnot9 : ¬ orderOf k ∣ 9 := by
    intro hdiv
    letI : Fintype SecondCandidateL := Fintype.ofFinite _
    letI : Fintype (Subgroup.zpowers k) := Fintype.ofFinite _
    have hdiv' : Nat.card (Subgroup.zpowers k) ∣ Nat.card SecondCandidateL := by
      rw [Nat.card_zpowers, hcardL]
      exact hdiv
    have hle : Subgroup.zpowers k ≤ SecondCandidateL := by
      exact (IsCyclic.subgroup_le_iff_card_dvd).2 hdiv'
    exact hk (hle (Subgroup.mem_zpowers_iff.mpr ⟨1, by simp⟩))
  have hle27 : orderOf k ≤ 27 := Nat.le_of_dvd (by norm_num) hdiv27
  have horder : orderOf k = 27 := by
    by_contra hneq
    have hlt : orderOf k < 27 := by omega
    interval_cases h : orderOf k <;> norm_num [h] at *
  have hcardZ : Nat.card (Subgroup.zpowers k) = 27 := by
    rw [Nat.card_zpowers, horder]
  have hcardTop : Nat.card (⊤ : Subgroup SecondCandidateK) = 27 := by
    simp [Nat.card_eq_fintype_card, hcardK]
  exact (IsCyclic.subgroup_eq_iff_card_eq).2 (by rw [hcardZ, hcardTop])



end

end Leinster
