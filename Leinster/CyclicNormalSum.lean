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

set_option maxRecDepth 100000
set_option maxHeartbeats 2000000

/-- Subgroups of a finite cyclic group are parametrised by divisors of its order. -/
noncomputable def cyclicSubgroupEquivDivisors
    (G : Type*) [Group G] [Fintype G] [IsCyclic G] :
    Subgroup G ≃ {d : ℕ // d ∈ Nat.divisors (Fintype.card G)} := by
  classical
  let g : G := Classical.choose (IsCyclic.exists_generator (α := G))
  have hg : ∀ x : G, x ∈ Subgroup.zpowers g :=
    Classical.choose_spec (IsCyclic.exists_generator (α := G))
  have hcardG : Nat.card G = Fintype.card G :=
    Nat.card_eq_fintype_card (α := G)
  have horder : orderOf g = Fintype.card G := by
    calc
      orderOf g = Nat.card G := orderOf_eq_card_of_forall_mem_zpowers hg
      _ = Fintype.card G := hcardG
  have hcard_pos : 0 < Fintype.card G := by
    exact Fintype.card_pos_iff.mpr ⟨1⟩
  let subgroupOfDivisor
      (d : {d : ℕ // d ∈ Nat.divisors (Fintype.card G)}) : Subgroup G :=
    Subgroup.zpowers (g ^ (orderOf g / d.1))
  have hcard (d : {d : ℕ // d ∈ Nat.divisors (Fintype.card G)}) :
      Nat.card (subgroupOfDivisor d) = d.1 := by
    dsimp [subgroupOfDivisor]
    rw [Nat.card_zpowers]
    have hdvd : d.1 ∣ orderOf g := by
      rw [horder]
      exact (Nat.mem_divisors.mp d.2).1
    have horder_ne : orderOf g ≠ 0 := by
      rw [horder]
      exact hcard_pos.ne'
    exact orderOf_pow_orderOf_div horder_ne hdvd
  refine
    { toFun := fun H =>
        ⟨Nat.card H,
          Nat.mem_divisors.mpr
            ⟨by simpa [hcardG] using H.card_subgroup_dvd_card,
              hcard_pos.ne'⟩⟩
      invFun := subgroupOfDivisor
      left_inv := ?_
      right_inv := ?_ }
  · intro H
    apply (IsCyclic.subgroup_eq_iff_card_eq).2
    exact hcard ⟨Nat.card H,
      Nat.mem_divisors.mpr
        ⟨by simpa [Nat.card_eq_fintype_card] using H.card_subgroup_dvd_card,
          hcard_pos.ne'⟩⟩
  · intro d
    apply Subtype.ext
    exact hcard d

/-- In a finite cyclic group every subgroup is normal, so the normal
subgroup sum is the sum over all subgroups. -/
theorem normalSubgroupOrderSum_eq_sum_all_subgroups_of_cyclic
    (G : Type*) [Group G] [Fintype G] [IsCyclic G] :
    normalSubgroupOrderSum G = ∑ H : Subgroup G, Nat.card H := by
  classical
  letI : Fintype (Subgroup G) := SetLike.instFintype
  have hnormal : ∀ H : Subgroup G, H.Normal := by
    letI : CommGroup G :=
      commGroupOfCyclicCenterQuotient (MonoidHom.id G) (by simp)
    intro H
    rw [← Subgroup.normalizer_eq_top_iff]
    exact CommGroup.normalizer_eq_top (H : Set G)
  let e : {H : Subgroup G // H.Normal} ≃ Subgroup G :=
    { toFun := fun H => H.1
      invFun := fun H => ⟨H, hnormal H⟩
      left_inv := by intro H; cases H; rfl
      right_inv := by intro H; rfl }
  calc
    normalSubgroupOrderSum G =
        ∑ H : {H : Subgroup G // H.Normal}, Nat.card H.1 := by
          rfl
    _ = ∑ H : Subgroup G, Nat.card H := by
      exact Fintype.sum_equiv (M := ℕ) e
        (fun H : {H : Subgroup G // H.Normal} => Nat.card H.1)
        (fun H : Subgroup G => Nat.card H)
        (by intro H; rfl)

theorem normalSubgroupOrderSum_cyclic
    (G : Type*) [Group G] [Fintype G] [IsCyclic G] :
    normalSubgroupOrderSum G = (Nat.divisors (Nat.card G)).sum id := by
  classical
  have hcard : Nat.card G = Fintype.card G := Nat.card_eq_fintype_card (α := G)
  rw [hcard]
  rw [normalSubgroupOrderSum_eq_sum_all_subgroups_of_cyclic]
  letI : Fintype (Subgroup G) := SetLike.instFintype
  letI : Fintype {d : ℕ // d ∈ Nat.divisors (Fintype.card G)} :=
    Fintype.ofFinset (Nat.divisors (Fintype.card G)) (by intro d; rfl)
  let e : Subgroup G ≃
      {d : ℕ // d ∈ Nat.divisors (Fintype.card G)} :=
    cyclicSubgroupEquivDivisors G
  have hcard' (H : Subgroup G) : Nat.card H = (e H).1 := by
    simp [e, cyclicSubgroupEquivDivisors]
  calc
    (∑ H : Subgroup G, Nat.card H) =
        ∑ H : Subgroup G, (e H).1 := by
          apply Finset.sum_congr rfl
          intro H hH
          exact hcard' H
    _ = ∑ d : {d : ℕ // d ∈ Nat.divisors (Fintype.card G)}, d.1 := by
          exact Fintype.sum_equiv (M := ℕ) e
            (fun H : Subgroup G => Nat.card H)
            (fun d : {d : ℕ // d ∈ Nat.divisors (Fintype.card G)} => d.1)
            (by intro H; exact hcard' H)
    _ = (Nat.divisors (Fintype.card G)).sum id := by
          change
            (∑ d ∈ (Nat.divisors (Fintype.card G)).attach, d.1) =
              (Nat.divisors (Fintype.card G)).sum id
          simpa using
            (Finset.sum_attach (Nat.divisors (Fintype.card G)) id)

noncomputable section

local instance : Fintype ↥CandidateH := Fintype.ofFinite _

/-- The cyclic index-three subgroup in the concrete core contributes 29,120. -/
theorem candidateH_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateH = 29120 := by
  letI : Fintype CandidateCore := Fintype.ofFinite _
  letI : Fintype CandidateH := Fintype.ofFinite _
  letI : IsCyclic CandidateH := candidateH_isCyclic
  rw [normalSubgroupOrderSum_cyclic, candidateH_card]
  have hdivisors : Nat.divisors 15561 =
      ({1, 3, 7, 9, 13, 19, 21, 39, 57, 63, 91, 117,
        133, 171, 247, 273, 399, 741, 819, 1197, 1729,
        2223, 5187, 15561} : Finset ℕ) := by
    decide
  rw [hdivisors]
  decide

end

end Leinster
