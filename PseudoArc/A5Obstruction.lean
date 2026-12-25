import Mathlib.GroupTheory.SpecificGroups.Alternating.Simple

/-!
# The final A₅ obstruction

The periodic-word argument is intended to force a cyclic subgroup of index
at most two. This file records the group-theoretic contradiction for A₅:
A₅ is simple and has order 60, so it has no cyclic subgroup of index at
most two.
-/

namespace PseudoArc

theorem a5_no_cyclic_subgroup_index_le_two
    (H : Subgroup (alternatingGroup (Fin 5)))
    (hcyclic : IsCyclic H)
    (hindex : H.index ≤ 2) : False := by
  classical
  letI : IsSimpleGroup (alternatingGroup (Fin 5)) :=
    alternatingGroup.isSimpleGroup (α := Fin 5) (by norm_num)
  have hcard : Nat.card (alternatingGroup (Fin 5)) = 60 := by
    rw [nat_card_alternatingGroup]
    norm_num
  have hindex_ne_zero : H.index ≠ 0 :=
    Subgroup.index_ne_zero_of_finite
  have hcases : H.index = 1 ∨ H.index = 2 := by omega
  rcases hcases with hone | htwo
  · have htop : H = ⊤ := Subgroup.index_eq_one.mp hone
    have hGcyclic : IsCyclic (alternatingGroup (Fin 5)) := by
      rw [← htop]
      exact hcyclic
    haveI : IsMulCommutative (alternatingGroup (Fin 5)) :=
      hGcyclic.isMulCommutative
    have hprime :
        (Nat.card (alternatingGroup (Fin 5))).Prime :=
      (Group.is_simple_iff_prime_card).mp inferInstance
    rw [hcard] at hprime
    norm_num at hprime
  · have hnormal : H.Normal := Subgroup.normal_of_index_eq_two htwo
    rcases IsSimpleGroup.eq_bot_or_eq_top_of_normal H with hbot | htop
    · rw [hbot, Subgroup.index_bot, hcard] at htwo
      norm_num at htwo
    · rw [htop, Subgroup.index_top] at htwo
      norm_num at htwo

end PseudoArc
