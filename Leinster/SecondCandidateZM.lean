import Mathlib
import Leinster.ZMArithmetic
import Mathlib.GroupTheory.SpecificGroups.Cyclic
import Leinster.SemidirectCenter

noncomputable section

/-!
# The concrete odd-order ZM core

We define the semidirect product ZM(87451,27,69631) using the
multiplicative wrapper on the additive cyclic group ZMod 87451.
The complement is cyclic of order 27; its generator is sent to the
order-three scalar automorphism x ↦ 69631*x.

This file begins the group-level formalisation of the 164,633,066,325-order
secondCandidate.  It does not yet classify all normal subgroups of the core.
-/

namespace Leinster

abbrev SecondCandidateV := Multiplicative (ZMod 87451)
abbrev SecondCandidateK := Multiplicative (ZMod 27)

/-- The scalar 69631 is a unit modulo 87451. -/
noncomputable def secondCandidateZMScalarUnit : (ZMod 87451)ˣ :=
  ZMod.unitOfCoprime 69631 (by norm_num [Nat.Coprime])

/-- Multiplication by 69631 is an additive automorphism of ZMod 87451. -/
noncomputable def secondCandidateZMScalarAddEquiv : ZMod 87451 ≃+ ZMod 87451 where
  toFun x := (secondCandidateZMScalarUnit : ZMod 87451) * x
  invFun x := ((secondCandidateZMScalarUnit)⁻¹ : (ZMod 87451)ˣ) * x
  left_inv x := by
    simp [mul_assoc]
  right_inv x := by
    simp [mul_assoc]
  map_add' x y := by
    simp [mul_add]

/-- The corresponding multiplicative automorphism of the cyclic group. -/
noncomputable def secondCandidateZMScalarAut : MulAut SecondCandidateV :=
  secondCandidateZMScalarAddEquiv.toMultiplicative

/-- The scalar action has order dividing three. -/
theorem secondCandidateZMScalarAut_cube :
    secondCandidateZMScalarAut ^ 3 = 1 := by
  ext x
  change (secondCandidateZMScalarUnit : ZMod 87451) *
      ((secondCandidateZMScalarUnit : ZMod 87451) *
        ((secondCandidateZMScalarUnit : ZMod 87451) * x.toAdd)) = x.toAdd
  have hscalar : (secondCandidateZMScalarUnit : ZMod 87451) ^ 3 = 1 := by
    have hunit : (secondCandidateZMScalarUnit : ZMod 87451) = 69631 := by
      simp [secondCandidateZMScalarUnit]
    rw [hunit]
    decide
  calc
    (secondCandidateZMScalarUnit : ZMod 87451) *
        ((secondCandidateZMScalarUnit : ZMod 87451) *
          ((secondCandidateZMScalarUnit : ZMod 87451) * x.toAdd)) =
        (secondCandidateZMScalarUnit : ZMod 87451) ^ 3 * x.toAdd := by ring
    _ = x.toAdd := by rw [hscalar]; simp

/-- The scalar automorphism is not the identity. -/
theorem secondCandidateZMScalarAut_ne_one :
    secondCandidateZMScalarAut ≠ 1 := by
  intro h
  have h' := congrArg
    (fun f : MulAut SecondCandidateV =>
      (f (Multiplicative.ofAdd (1 : ZMod 87451))).toAdd) h
  have hval :
      (secondCandidateZMScalarAut
        (Multiplicative.ofAdd (1 : ZMod 87451))).toAdd = 69631 := by
    simp [secondCandidateZMScalarAut, secondCandidateZMScalarAddEquiv,
      secondCandidateZMScalarUnit]
  rw [hval] at h'
  have hcast : (69631 : ZMod 87451) = 1 := by simpa using h'
  have hne : (69631 : ZMod 87451) ≠ 1 := by decide
  exact hne hcast

/-- The scalar automorphism has exact order three. -/
theorem secondCandidateZMScalarAut_order :
    orderOf secondCandidateZMScalarAut = 3 := by
  have hdvd : orderOf secondCandidateZMScalarAut ∣ 3 :=
    orderOf_dvd_of_pow_eq_one secondCandidateZMScalarAut_cube
  have hne : orderOf secondCandidateZMScalarAut ≠ 1 := by
    intro h
    exact secondCandidateZMScalarAut_ne_one (orderOf_eq_one_iff.mp h)
  rcases (Nat.dvd_prime (by norm_num : Nat.Prime 3)).1 hdvd with h | h
  · exact (hne h).elim
  · exact h

/-- A chosen generator of the cyclic complement C27. -/
noncomputable def secondCandidateKGenerator : SecondCandidateK :=
  Classical.choose (IsCyclic.exists_generator (α := SecondCandidateK))

/-- The chosen element generates the whole complement. -/
theorem secondCandidateKGenerator_generates :
    ∀ x : SecondCandidateK, x ∈ Subgroup.zpowers secondCandidateKGenerator :=
  Classical.choose_spec (IsCyclic.exists_generator (α := SecondCandidateK))

/-- The chosen complement generator has order 27. -/
theorem secondCandidateKGenerator_order :
    orderOf secondCandidateKGenerator = 27 := by
  rw [orderOf_eq_card_of_forall_mem_zpowers secondCandidateKGenerator_generates]
  norm_num [SecondCandidateK]

/-- The order of the scalar automorphism divides the order of the complement generator. -/
theorem secondCandidateZMScalarAut_order_dvd_generator :
    orderOf secondCandidateZMScalarAut ∣ orderOf secondCandidateKGenerator := by
  rw [secondCandidateKGenerator_order, secondCandidateZMScalarAut_order]
  norm_num

/-- A cyclic group of order 27 maps to the order-three scalar automorphism. -/
noncomputable def secondCandidateZMAction : SecondCandidateK →* MulAut SecondCandidateV :=
  monoidHomOfForallMemZpowers secondCandidateKGenerator_generates
    (g' := secondCandidateZMScalarAut) secondCandidateZMScalarAut_order_dvd_generator

/-- The action sends the chosen complement generator to the scalar automorphism. -/
theorem secondCandidateZMAction_apply_generator :
    secondCandidateZMAction secondCandidateKGenerator = secondCandidateZMScalarAut := by
  exact monoidHomOfForallMemZpowers_apply_gen
    secondCandidateKGenerator_generates secondCandidateZMScalarAut_order_dvd_generator

/-- The concrete semidirect-product core ZM(87451,27,69631). -/
abbrev SecondCandidateCore := SecondCandidateV ⋊[secondCandidateZMAction] SecondCandidateK

instance : Fintype SecondCandidateCore :=
  Fintype.ofEquiv (SecondCandidateV × SecondCandidateK)
    ((SemidirectProduct.equivProd :
      SecondCandidateCore ≃ SecondCandidateV × SecondCandidateK).symm)

/-- A vector fixed by the order-three scalar must be zero. -/
theorem secondCandidateZMScalar_fixed_eq_one
    (x : SecondCandidateV)
    (h : secondCandidateZMScalarAut x = x) : x = 1 := by
  have hscalar :
      (secondCandidateZMScalarUnit : ZMod 87451) * x.toAdd = x.toAdd := by
    have h' := congrArg Multiplicative.toAdd h
    simpa [secondCandidateZMScalarAut, secondCandidateZMScalarAddEquiv] using h'
  have hmul :
      ((secondCandidateZMScalarUnit : ZMod 87451) - 1) * x.toAdd = 0 := by
    calc
      ((secondCandidateZMScalarUnit : ZMod 87451) - 1) * x.toAdd =
          (secondCandidateZMScalarUnit : ZMod 87451) * x.toAdd - x.toAdd := by ring
      _ = 0 := by rw [hscalar]; ring
  have hcoef :
      (secondCandidateZMScalarUnit : ZMod 87451) - 1 = 69630 := by
    norm_num [secondCandidateZMScalarUnit]
  rw [hcoef] at hmul
  let u : (ZMod 87451)ˣ :=
    ZMod.unitOfCoprime 69630 (by norm_num [Nat.Coprime])
  have hu : (u : ZMod 87451) = 69630 := by simp [u]
  have hzero : x.toAdd = 0 := by
    calc
      x.toAdd = ((u⁻¹ : (ZMod 87451)ˣ) : ZMod 87451) *
          ((u : (ZMod 87451)ˣ) : ZMod 87451) * x.toAdd := by
            simp [mul_assoc]
      _ = ((u⁻¹ : (ZMod 87451)ˣ) : ZMod 87451) *
          ((69630 : ZMod 87451) * x.toAdd) := by rw [hu]; ring
      _ = 0 := by rw [hmul]; simp
  change Multiplicative.ofAdd x.toAdd = Multiplicative.ofAdd 0
  rw [hzero]


/-- The square of the order-three scalar also has no nontrivial fixed point. -/
theorem secondCandidateZMScalar_sq_fixed_eq_one
    (x : SecondCandidateV)
    (h : (secondCandidateZMScalarAut ^ 2) x = x) : x = 1 := by
  have h' : secondCandidateZMScalarAut x = x := by
    calc
      secondCandidateZMScalarAut x =
          secondCandidateZMScalarAut ((secondCandidateZMScalarAut ^ 2) x) := by rw [h]
      _ = (secondCandidateZMScalarAut ^ 3) x := by
        simp [pow_succ, mul_assoc]
      _ = x := by simp [secondCandidateZMScalarAut_cube]
  exact secondCandidateZMScalar_fixed_eq_one x h'

/-- The whole complement action has no nonidentity global fixed point. -/
theorem secondCandidateZMAction_global_fixed_trivial
    (x : SecondCandidateV)
    (h : ∀ k : SecondCandidateK, secondCandidateZMAction k x = x) :
    x = 1 := by
  apply secondCandidateZMScalar_fixed_eq_one
  simpa [secondCandidateZMAction_apply_generator] using h secondCandidateKGenerator

/-- The image of the complement action is the cyclic subgroup
generated by the order-three scalar automorphism. -/
theorem secondCandidateZMAction_range_eq :
    secondCandidateZMAction.range = Subgroup.zpowers secondCandidateZMScalarAut := by
  apply le_antisymm
  · intro x hx
    rcases MonoidHom.mem_range.mp hx with ⟨k, rfl⟩
    rcases Subgroup.mem_zpowers_iff.mp
      (secondCandidateKGenerator_generates k) with ⟨n, hn⟩
    rw [← hn, map_zpow, secondCandidateZMAction_apply_generator]
    exact Subgroup.mem_zpowers_iff.mpr ⟨n, rfl⟩
  · intro x hx
    rcases Subgroup.mem_zpowers_iff.mp hx with ⟨n, hn⟩
    apply MonoidHom.mem_range.mpr
    refine ⟨secondCandidateKGenerator ^ n, ?_⟩
    rw [map_zpow, secondCandidateZMAction_apply_generator]
    exact hn

/-- The action image has order exactly three. -/
theorem secondCandidateZMAction_range_card :
    Nat.card secondCandidateZMAction.range = 3 := by
  rw [secondCandidateZMAction_range_eq, Nat.card_zpowers,
    secondCandidateZMScalarAut_order]

/-- The kernel of the complement action is the subgroup of order nine. -/
theorem secondCandidateZMAction_kernel_card :
    Nat.card secondCandidateZMAction.ker = 9 := by
  have h := Subgroup.card_ker_mul_card_range secondCandidateZMAction
  rw [secondCandidateZMAction_range_card] at h
  have hK : Nat.card SecondCandidateK = 27 := by
    norm_num [SecondCandidateK]
  rw [hK] at h
  omega

/-- The center of the concrete semidirect-product core has 3-power order. -/
theorem secondCandidateCore_center_card_dvd_nine :
    Nat.card (Subgroup.center SecondCandidateCore) ∣ 9 := by
  have h := semidirect_center_card_dvd_action_kernel
    secondCandidateZMAction secondCandidateZMAction_global_fixed_trivial
  rw [secondCandidateZMAction_kernel_card] at h
  exact h

/-- The chosen scalar moves the additive generator of V. -/
theorem secondCandidateZMScalarAut_moves_one :
    secondCandidateZMScalarAut (Multiplicative.ofAdd (1 : ZMod 87451)) ≠
      Multiplicative.ofAdd (1 : ZMod 87451) := by
  intro h
  have h' := congrArg Multiplicative.toAdd h
  have hcast : (69631 : ZMod 87451) = 1 := by
    simpa [secondCandidateZMScalarAut, secondCandidateZMScalarAddEquiv,
      secondCandidateZMScalarUnit] using h'
  have hne : (69631 : ZMod 87451) ≠ 1 := by decide
  exact hne hcast

/-- The semidirect-product core is genuinely nonabelian. -/
theorem secondCandidateCore_nonabelian :
    ¬ ∀ x y : SecondCandidateCore, x * y = y * x := by
  intro hcomm
  let inlV : SecondCandidateV →* SecondCandidateCore :=
    @SemidirectProduct.inl SecondCandidateV SecondCandidateK inferInstance inferInstance
      secondCandidateZMAction
  let inrK : SecondCandidateK →* SecondCandidateCore :=
    @SemidirectProduct.inr SecondCandidateV SecondCandidateK inferInstance inferInstance
      secondCandidateZMAction
  have hconj :
      inlV (secondCandidateZMAction secondCandidateKGenerator
          (Multiplicative.ofAdd (1 : ZMod 87451))) =
        inlV (Multiplicative.ofAdd (1 : ZMod 87451)) := by
    calc
      inlV (secondCandidateZMAction secondCandidateKGenerator
          (Multiplicative.ofAdd (1 : ZMod 87451))) =
          inrK secondCandidateKGenerator *
            inlV (Multiplicative.ofAdd (1 : ZMod 87451)) *
            inrK secondCandidateKGenerator⁻¹ :=
        @SemidirectProduct.inl_aut SecondCandidateV SecondCandidateK inferInstance inferInstance
          secondCandidateZMAction secondCandidateKGenerator
          (Multiplicative.ofAdd (1 : ZMod 87451))
      _ = inlV (Multiplicative.ofAdd (1 : ZMod 87451)) := by
        calc
          _ = (inlV (Multiplicative.ofAdd (1 : ZMod 87451)) *
                inrK secondCandidateKGenerator) *
                inrK secondCandidateKGenerator⁻¹ := by
                  rw [hcomm (inrK secondCandidateKGenerator)
                    (inlV (Multiplicative.ofAdd (1 : ZMod 87451)))]
          _ = inlV (Multiplicative.ofAdd (1 : ZMod 87451)) := by simp [inlV, inrK]
  have hscalar :
      secondCandidateZMScalarAut (Multiplicative.ofAdd (1 : ZMod 87451)) =
        Multiplicative.ofAdd (1 : ZMod 87451) := by
    have hleft := congrArg (fun z : SecondCandidateCore => z.left) hconj
    simpa [inlV, secondCandidateZMAction_apply_generator] using hleft
  exact secondCandidateZMScalarAut_moves_one hscalar

/-- The order of the semidirect-product core. -/
theorem secondCandidateCore_card : Fintype.card SecondCandidateCore = 2361177 := by
  rw [Fintype.card_congr
    (SemidirectProduct.equivProd : SecondCandidateCore ≃ SecondCandidateV × SecondCandidateK)]
  simp only [Fintype.card_prod, Fintype.card_multiplicative, ZMod.card]

/-- The core has odd order. -/
theorem secondCandidateCore_odd : Odd (Fintype.card SecondCandidateCore) := by
  rw [secondCandidateCore_card]
  norm_num


/-- The cyclic correction factor C_69725. -/
abbrev SecondCandidateCorrection := Multiplicative (ZMod 69725)

/-- The proposed 164,633,066,325-order odd-order secondCandidate. -/
abbrev SecondCandidateGroup := SecondCandidateCore × SecondCandidateCorrection

/-- The full secondCandidate has the claimed order 164,633,066,325. -/
theorem secondCandidateGroup_card : Fintype.card SecondCandidateGroup = 164633066325 := by
  simp only [SecondCandidateGroup, Fintype.card_prod, secondCandidateCore_card,
    Fintype.card_multiplicative, ZMod.card]

/-- The full secondCandidate has odd order. -/
theorem secondCandidateGroup_odd : Odd (Fintype.card SecondCandidateGroup) := by
  rw [secondCandidateGroup_card]
  norm_num

end Leinster

end
