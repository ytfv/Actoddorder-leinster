import Mathlib

/-!
# Order-three centralizers

The first formal layer for the finite-group condition

  m₂(C_G(x)) ≤ 2  for every x of order 3.

Rather than silently identifying a numerical 2-rank with a subgroup-existence
statement, this file starts with the exact finite-group obstruction: an
elementary abelian subgroup of order 8 in the centralizer. The standard
equivalence with the numerical 2-rank formulation is recorded as a separate
formalization target in FORMALIZATION_STATUS.md.
-/

namespace OrderThreeCentralizers

variable {G : Type*} [Group G] [Finite G]

/-- A subgroup of order eight in which every element has square one.
In a group, such a subgroup is automatically abelian, hence isomorphic
to C₂ × C₂ × C₂. -/
def IsElementaryAbelianTwoRankThree (E : Subgroup G) : Prop :=
  Nat.card E = 8 ∧ ∀ e : E, (e : G) ^ 2 = 1

/-- Every element of E commutes with x. -/
def CentralizesSubgroup (E : Subgroup G) (x : G) : Prop :=
  ∀ e : E, (e : G) * x = x * (e : G)

/-- Rank-three obstruction formulation of the order-three centralizer
condition: no element of order three centralizes an elementary abelian
subgroup of order eight. -/
def CentralizerCondition : Prop :=
  ∀ x : G, orderOf x = 3 →
    ¬ ∃ E : Subgroup G,
      IsElementaryAbelianTwoRankThree E ∧ CentralizesSubgroup E x

/-- The same condition, with the quantifiers ordered by the elementary
abelian subgroup rather than by the element of order three. -/
def SubgroupCentralizerCondition : Prop :=
  ∀ E : Subgroup G, IsElementaryAbelianTwoRankThree E →
    ∀ x : G, CentralizesSubgroup E x → orderOf x ≠ 3

/-- The two rank-three formulations are logically equivalent. -/
theorem centralizerCondition_iff_subgroupCentralizerCondition :
    CentralizerCondition (G := G) ↔
      SubgroupCentralizerCondition (G := G) := by
  constructor
  · intro h E hE x hcentral horder
    exact (h x horder) ⟨E, hE, hcentral⟩
  · intro h x horder
    rintro ⟨E, hE, hcentral⟩
    exact (h E hE x hcentral) horder

/-- A convenient local predicate: the centralizer of x contains no
elementary abelian subgroup of order eight. -/
def CentralizerHasNoRankThreeTwoSubgroup (x : G) : Prop :=
  ∀ E : Subgroup G,
    IsElementaryAbelianTwoRankThree E →
      ¬ CentralizesSubgroup E x

theorem centralizerCondition_iff_local :
    CentralizerCondition (G := G) ↔
      ∀ x : G, orderOf x = 3 →
        CentralizerHasNoRankThreeTwoSubgroup x := by
  rfl

end OrderThreeCentralizers
