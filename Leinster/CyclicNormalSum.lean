import Mathlib
import Leinster.Basic
import Leinster.CandidateZMStructure

/-!
# Normal-subgroup order sum of a finite cyclic group

In a finite cyclic group there is exactly one subgroup of each divisor
order.  This identifies its normal-subgroup order sum with the ordinary
sum of divisors.
-/

namespace Leinster

/-- Subgroups of a finite cyclic group are parametrised by divisors of its order. -/
noncomputable def cyclicSubgroupEquivDivisors
    (G : Type*) [Group G] [Fintype G] [IsCyclic G] :
    Subgroup G ≃ {d : ℕ // d ∈ Nat.divisors (Nat.card G)} := by
  classical
  let g : G := Classical.choose (IsCyclic.exists_generator (α := G))
  have hg : ∀ x : G, x ∈ Subgroup.zpowers g :=
    Classical.choose_spec (IsCyclic.exists_generator (α := G))
  have horder : orderOf g = Nat.card G :=
    orderOf_eq_card_of_forall_mem_zpowers hg
  let subgroupOfDivisor
      (d : {d : ℕ // d ∈ Nat.divisors (Nat.card G)}) : Subgroup G :=
    Subgroup.zpowers (g ^ (orderOf g / d.1))
  have hcard (d : {d : ℕ // d ∈ Nat.divisors (Nat.card G)}) :
      Nat.card (subgroupOfDivisor d) = d.1 := by
    dsimp [subgroupOfDivisor]
    rw [Nat.card_zpowers]
    have hdvd : d.1 ∣ orderOf g := by
      rw [horder]
      exact (Nat.mem_divisors.mp d.2).1
    have hpos : 0 < d.1 := (Nat.mem_divisors.mp d.2).2
    exact orderOf_pow_orderOf_div (orderOf_ne_zero g) hdvd
  refine
    { toFun := fun H =>
        ⟨Nat.card H,
          Nat.mem_divisors.mpr ⟨H.card_subgroup_dvd_card, Nat.card_pos.ne'⟩⟩
      invFun := subgroupOfDivisor
      left_inv := ?_
      right_inv := ?_ }
  · intro H
    apply (IsCyclic.subgroup_eq_iff_card_eq).2
    exact hcard ⟨Nat.card H,
      Nat.mem_divisors.mpr ⟨H.card_subgroup_dvd_card, Nat.card_pos.ne'⟩⟩
  · intro d
    apply Subtype.ext
    exact hcard d

/-- In a finite cyclic group every subgroup is normal, so the normal
subgroup sum is the sum over all subgroups. -/
theorem normalSubgroupOrderSum_eq_sum_all_subgroups_of_cyclic
    (G : Type*) [Group G] [Fintype G] [IsCyclic G] :
    normalSubgroupOrderSum G = ∑ H : Subgroup G, Nat.card H := by
  classical
  letI : CommGroup G :=
    commGroupOfCyclicCenterQuotient (MonoidHom.id G) (by simp)
  letI : Fintype {H : Subgroup G // H.Normal} := Fintype.ofFinite _
  letI : Fintype (Subgroup G) := Fintype.ofFinite _
  have hnormal : ∀ H : Subgroup G, H.Normal := by
    intro H
    rw [Subgroup.normalizer_eq_top_iff]
    exact CommGroup.normalizer_eq_top (H : Set G)
  let e : {H : Subgroup G // H.Normal} ≃ Subgroup G where
    toFun H := H.1
    invFun (H : Subgroup G) :=
      (⟨H, hnormal H⟩ : {H : Subgroup G // H.Normal})
    left_inv (H : {H : Subgroup G // H.Normal}) := by
      apply Subtype.ext
      rfl
    right_inv (H : Subgroup G) := rfl
  calc
    normalSubgroupOrderSum G =
        ∑ H : {H : Subgroup G // H.Normal}, Nat.card H.1 := rfl
    _ = ∑ H : Subgroup G, Nat.card H := by
          exact Fintype.sum_equiv e
            (fun H : {H : Subgroup G // H.Normal} => Nat.card H.1)
            (fun H : Subgroup G => Nat.card H)
            (by intro H; rfl)

theorem normalSubgroupOrderSum_cyclic
    (G : Type*) [Group G] [Fintype G] [IsCyclic G] :
    normalSubgroupOrderSum G = (Nat.divisors (Nat.card G)).sum id := by
  classical
  letI : CommGroup G :=
    commGroupOfCyclicCenterQuotient (MonoidHom.id G) (by simp)
  letI : Fintype {H : Subgroup G // H.Normal} := Fintype.ofFinite _
  letI : Fintype {d : ℕ // d ∈ Nat.divisors (Nat.card G)} :=
    Fintype.ofFinset (Nat.divisors (Nat.card G)) (by intro d; rfl)
  have hnormal : ∀ H : Subgroup G, H.Normal := by
    intro H
    rw [Subgroup.normalizer_eq_top_iff]
    exact CommGroup.normalizer_eq_top (H : Set G)
  let e : {H : Subgroup G // H.Normal} ≃
      {d : ℕ // d ∈ Nat.divisors (Nat.card G)} where
    toFun H := cyclicSubgroupEquivDivisors G H.1
    invFun (d : {d : ℕ // d ∈ Nat.divisors (Nat.card G)}) :=
      ⟨(cyclicSubgroupEquivDivisors G).symm d, hnormal _⟩
    left_inv (H : {H : Subgroup G // H.Normal}) := by
      apply Subtype.ext
      exact (cyclicSubgroupEquivDivisors G).left_inv H.1
    right_inv (d : {d : ℕ // d ∈ Nat.divisors (Nat.card G)}) :=
      (cyclicSubgroupEquivDivisors G).right_inv d
  calc
    normalSubgroupOrderSum G =
        ∑ H : {H : Subgroup G // H.Normal}, Nat.card H.1 := rfl
    _ = ∑ d : {d : ℕ // d ∈ Nat.divisors (Nat.card G)}, d.1 := by
          exact Fintype.sum_equiv e
            (fun H : {H : Subgroup G // H.Normal} => Nat.card H.1)
            (fun d : {d : ℕ // d ∈ Nat.divisors (Nat.card G)} => d.1)
            (by intro H; rfl)
    _ = (Nat.divisors (Nat.card G)).sum id := by
          conv_lhs => rw [← Finset.sum_attach, Finset.attach_eq_univ]
          rfl

/-- The cyclic index-three subgroup in the concrete core contributes 29,120. -/
theorem candidateH_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateH = 29120 := by
  rw [normalSubgroupOrderSum_cyclic, candidateH_card]
  norm_num [Nat.divisors]

end Leinster
