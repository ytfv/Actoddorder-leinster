import Mathlib
import Leinster.CandidateZM

/-!
# Regrouping the 38,886,939-order candidate into a coprime pair

The original candidate is CandidateCore × C_833, with 833 = 49 * 17.
Regrouping it as (CandidateCore × C_49) × C_17 isolates a cyclic
factor coprime to the nonabelian factor.  This file certifies the
group orders, oddness, nonabelianness, coprimality, and the exact
integer identity for this regrouped pair.

The normal-subgroup splitting theorem needed to identify the actual
normal-subgroup sum of CandidateCore × C_49 is a separate structural
goal; the arithmetic below does not assume that theorem.
-/

namespace Leinster

/-- The proposed nonabelian factor, with the 7-primary correction absorbed. -/
abbrev CandidateRegroupedA :=
  CandidateCore × Multiplicative (ZMod 49)

/-- The proposed coprime cyclic factor. -/
abbrev CandidateRegroupedU := Multiplicative (ZMod 17)

/-- The order of the proposed nonabelian factor. -/
theorem candidateRegroupedA_card :
    Fintype.card CandidateRegroupedA = 2287467 := by
  simp [CandidateRegroupedA, candidateCore_card, Fintype.card_prod]
  norm_num

/-- The order of the cyclic factor. -/
theorem candidateRegroupedU_card :
    Fintype.card CandidateRegroupedU = 17 := by
  norm_num [CandidateRegroupedU]

/-- Both factors have odd order. -/
theorem candidateRegrouped_orders_odd :
    Odd (Fintype.card CandidateRegroupedA) ∧
      Odd (Fintype.card CandidateRegroupedU) := by
  rw [candidateRegroupedA_card, candidateRegroupedU_card]
  norm_num

/-- The proposed factors have coprime orders. -/
theorem candidateRegrouped_orders_coprime :
    Nat.Coprime (Fintype.card CandidateRegroupedA)
      (Fintype.card CandidateRegroupedU) := by
  rw [candidateRegroupedA_card, candidateRegroupedU_card]
  norm_num [Nat.Coprime]

/-- The first factor is nonabelian because it contains the nonabelian core. -/
theorem candidateRegroupedA_nonabelian :
    ¬ ∀ x y : CandidateRegroupedA, x * y = y * x := by
  intro h
  apply candidateCore_nonabelian
  intro x y
  have hxy := h (x, 1) (y, 1)
  exact congrArg Prod.fst hxy

/-- The regrouped total order is the order of the existing candidate. -/
theorem candidateRegrouped_total_order :
    Fintype.card CandidateRegroupedA *
      Fintype.card CandidateRegroupedU = 38886939 := by
  rw [candidateRegroupedA_card, candidateRegroupedU_card]
  norm_num

/-- The exact numerical identity for the regrouped candidate pair. -/
theorem candidateRegrouped_exact_arithmetic :
    75803 * 57 * 18 =
      2 * (Fintype.card CandidateRegroupedA *
        Fintype.card CandidateRegroupedU) := by
  rw [candidateRegrouped_total_order]
  norm_num

end Leinster
