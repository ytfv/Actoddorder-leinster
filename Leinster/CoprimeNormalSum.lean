import Mathlib
import Leinster.NormalSumProduct

/-!
# Coprime direct-product multiplicativity

This is a special case of the more general Goursat-splitting theorem in
NormalSumProduct.lean.
-/

namespace Leinster

theorem normalSubgroupOrderSum_mul_of_coprime_card
    {G H : Type*} [Group G] [Group H] [Fintype G] [Fintype H]
    (hcop : Nat.Coprime (Fintype.card G) (Fintype.card H)) :
    normalSubgroupOrderSum (G × H) =
      normalSubgroupOrderSum G * normalSubgroupOrderSum H :=
  normalSubgroupOrderSum_mul_of_coprime_card hcop

end Leinster
