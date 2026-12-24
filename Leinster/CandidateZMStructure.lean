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
group.  The proof uses uniqueness of subgroups of a given order in a
cyclic group.
-/
theorem normal_of_le_normal_cyclic
    {G : Type*} [Group G]
    (H : Subgroup G) (hH : H.Normal) [IsCyclic H]
    (N : Subgroup G) (hN : N ≤ H) :
    N.Normal := by
  classical
  let N' : Subgroup H := Subgroup.comap H.subtype N
  obtain ⟨h, hh⟩ := IsCyclic.exists_generator (α := H)
  have htop : Subgroup.zpowers h = ⊤ := by
    apply Subgroup.eq_top_iff'.2
    exact hh
  have hle : N' ≤ Subgroup.zpowers h := by
    rw [htop]
    exact le_top
  obtain ⟨d, hd⟩ := (Subgroup.le_zpowers_iff h N').1 hle
  constructor
  intro x hx g
  have hxH : x ∈ H := hN hx
  let xH : H := ⟨x, hxH⟩
  let f : H ≃* H where
    toFun z := ⟨g * z * g⁻¹, hH.conj_mem z.1 z.2 g⟩
    invFun z := ⟨g⁻¹ * z * g, hH.conj_mem z.1 z.2 g⁻¹⟩
    left_inv z := by
      apply Subtype.ext
      group
    right_inv z := by
      apply Subtype.ext
      group
    map_mul' z w := by
      apply Subtype.ext
      group
  have hfh : f h ∈ Subgroup.zpowers h := hh (f h)
  obtain ⟨k, hk⟩ := Subgroup.mem_zpowers_iff.mp hfh
  have hfhd : f (h ^ d) = (h ^ d) ^ k := by
    calc
      f (h ^ d) = (f h) ^ d := map_zpow f h d
      _ = (h ^ k) ^ d := by rw [hk]
      _ = (h ^ d) ^ k := by rw [zpow_mul, zpow_mul, mul_comm]
  have hfhd_mem : f (h ^ d) ∈ N' := by
    rw [hd, hfhd]
    exact Subgroup.mem_zpowers_iff.mpr ⟨k, rfl⟩
  have hxN' : xH ∈ N' := hx
  have hxZ : xH ∈ Subgroup.zpowers (h ^ d) := by
    simpa [hd] using hxN'
  obtain ⟨m, hm⟩ := Subgroup.mem_zpowers_iff.mp hxZ
  have hfx : f xH ∈ N' := by
    rw [← hm, map_zpow]
    exact N'.zpow_mem hfhd_mem m
  change (f xH).1 ∈ N at hfx
  simpa [f, xH] using hfx




/-- A general commutator with a kernel element records the action of the
complement coordinate of an arbitrary semidirect-product element. -/
theorem candidateCore_inl_commutator (x : CandidateCore) (v : CandidateV) :
    x * SemidirectProduct.inl v * x⁻¹ *
        (SemidirectProduct.inl v)⁻¹ =
      SemidirectProduct.inl
        (candidateZMAction x.right v * v⁻¹) := by
  apply SemidirectProduct.ext
  · simp [SemidirectProduct.mul_left, SemidirectProduct.mul_right,
      SemidirectProduct.inv_left, SemidirectProduct.inv_right,
      mul_assoc, mul_comm, mul_left_comm]
  · simp [SemidirectProduct.mul_right, SemidirectProduct.inv_right,
      mul_assoc]

/-- An element outside the order-nine action kernel generates C27. -/
theorem candidateK_outside_kernel_generates
    (k : CandidateK) (hk : k ∉ CandidateL) :
    Subgroup.zpowers k = ⊤ := by
  have hdiv : orderOf k ∣ 27 := by
    have h := orderOf_dvd_card k
    simpa [CandidateK] using h
  have horder : orderOf k = 27 := by
    by_contra hne
    have hdiv9 : orderOf k ∣ 9 := by
      have hle : orderOf k ≤ 27 := Nat.le_of_dvd (by norm_num) hdiv
      interval_cases hcase : orderOf k <;> norm_num at hdiv hne ⊢
    have hle : Subgroup.zpowers k ≤ CandidateL := by
      apply (IsCyclic.subgroup_le_iff_card_dvd).2
      rw [Nat.card_zpowers, candidateZMAction_kernel_card]
      exact hdiv9
    exact hk (hle (Subgroup.mem_zpowers_iff.mpr ⟨1, by simp⟩))
  apply (IsCyclic.subgroup_eq_iff_card_eq).2
  rw [Nat.card_zpowers, horder]
  simp [CandidateK]

/--
Every normal subgroup of the candidate core either lies in the cyclic
index-three subgroup (C_{1729}\times C_9), or is the whole core.
The key point is that an element outside the action kernel has a
surjective commutator map on the (C_{1729}) kernel.
-/
theorem candidateCore_normal_subgroup_classification
    (N : Subgroup CandidateCore) (hN : N.Normal) :
    N ≤ CandidateH ∨ N = ⊤ := by
  by_cases hsubset : N ≤ CandidateH
  · exact Or.inl hsubset
  · right
    have hexists : ∃ x : CandidateCore, x ∈ N ∧ x ∉ CandidateH := by
      by_contra h
      apply hsubset
      intro x hx
      by_contra hxH
      exact h ⟨x, hx, hxH⟩
    obtain ⟨x, hx, hxH⟩ := hexists
    have hk : x.right ∉ CandidateL := by
      intro hk
      exact hxH hk
    have hcomm :
        ∀ v : CandidateV,
          SemidirectProduct.inl
              (candidateZMAction x.right v * v⁻¹) ∈ N := by
      intro v
      have hconj :
          SemidirectProduct.inl v * x⁻¹ *
              (SemidirectProduct.inl v)⁻¹ ∈ N :=
        hN.conj_mem (inv_mem hx) (SemidirectProduct.inl v)
      have hmul := N.mul_mem hx hconj
      simpa [candidateCore_inl_commutator] using hmul
    have hV : ∀ w : CandidateV, SemidirectProduct.inl w ∈ N := by
      intro w
      obtain ⟨v, hv⟩ :=
        candidateZMActionCommutatorHom_surjective x.right hk w
      have h := hcomm v
      simpa [candidateZMActionCommutatorHom, hv] using h
    have hleft : SemidirectProduct.inl x.left ∈ N := hV x.left
    have hmul : (SemidirectProduct.inl x.left)⁻¹ * x ∈ N :=
      N.mul_mem (inv_mem hleft) hx
    have hdecomp :
        SemidirectProduct.inr x.right =
          (SemidirectProduct.inl x.left)⁻¹ * x := by
      rw [← SemidirectProduct.inl_left_mul_inr_right x]
      group
    have hright : SemidirectProduct.inr x.right ∈ N := by
      rw [hdecomp]
      exact hmul
    have hK : ∀ k : CandidateK, SemidirectProduct.inr k ∈ N := by
      intro k
      have hgen := candidateK_outside_kernel_generates x.right hk
      have hkz : k ∈ Subgroup.zpowers x.right := by
        rw [hgen]
        exact Subgroup.mem_top
      obtain ⟨n, hn⟩ := Subgroup.mem_zpowers_iff.mp hkz
      rw [← hn]
      exact N.zpow_mem hright n
    apply top_le_iff.mpr
    intro y hy
    have hyV : SemidirectProduct.inl y.left ∈ N := hV y.left
    have hyK : SemidirectProduct.inr y.right ∈ N := hK y.right
    have hprod := N.mul_mem hyV hyK
    simpa [SemidirectProduct.inl_left_mul_inr_right] using hprod


end Leinster
