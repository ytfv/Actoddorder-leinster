import Mathlib
import Leinster.Basic

/-!
# The infinitude target

We encode a finite group of order n on the canonical carrier Fin n.
Transport along an equivalence shows that this loses no finite groups.
This file states the conjecture as a proposition; it deliberately does not
introduce an axiom or use sorry to pretend the conjecture is proved.
-/

namespace Leinster

/-- There is a nonabelian odd-order Leinster group of order n. -/
def HasOddOrderNonabelianLeinster (n : ℕ) : Prop :=
  ∃ inst : Group (Fin n),
    letI : Group (Fin n) := inst
    IsOddOrderLeinster (Fin n) ∧
      ∃ x y : Fin n, x * y ≠ y * x

/-- Any finite odd-order nonabelian Leinster group yields a witness for its
canonical order predicate on Fin n. -/
theorem hasOddOrderNonabelianLeinster_of_group
    (G : Type*) [Group G] [Fintype G]
    (h : IsOddOrderLeinster G)
    (hnonabelian : ∃ x y : G, x * y ≠ y * x) :
    HasOddOrderNonabelianLeinster (Fintype.card G) := by
  classical
  let n := Fintype.card G
  let e₀ : G ≃ Fin n := Fintype.equivFinOfCardEq (by rfl)
  letI : Group (Fin n) := e₀.symm.group
  let e : G ≃* Fin n :=
    { toEquiv := e₀
      map_mul' := by intro x y; rfl }
  refine ⟨inferInstance, ?_, ?_⟩
  · constructor
    · change normalSubgroupOrderSum (Fin n) = 2 * Fintype.card (Fin n)
      rw [← normalSubgroupOrderSum_congr e]
      simpa [n] using h.1
    · simpa [n] using h.2
  · rcases hnonabelian with ⟨x, y, hxy⟩
    refine ⟨e x, e y, ?_⟩
    intro hcomm
    apply hxy
    apply e.injective
    simpa using hcomm

/-- The desired infinitude statement: infinitely many distinct orders occur. -/
def InfinitelyManyOddOrderNonabelianLeinsterGroups : Prop :=
  Set.Infinite { n : ℕ | HasOddOrderNonabelianLeinster n }

/-- A useful unpacking lemma for the target predicate. -/
theorem has_odd_order_nonabelian_leinster_iff (n : ℕ) :
    HasOddOrderNonabelianLeinster n ↔
      ∃ inst : Group (Fin n),
        letI : Group (Fin n) := inst
        @IsOddOrderLeinster (Fin n) inst inferInstance ∧
          ∃ x y : Fin n, x * y ≠ y * x := by
  rfl

/--
A strictly increasing family of odd-order nonabelian Leinster groups
immediately proves the infinitude target.  This isolates the final
packaging step: the remaining mathematical work is to construct such a
family and prove each member has the required normal-subgroup sum.
-/
theorem infinitelyMany_of_strictMono_family
    (f : ℕ → ℕ) (hf : StrictMono f)
    (hfamily : ∀ k, HasOddOrderNonabelianLeinster (f k)) :
    InfinitelyManyOddOrderNonabelianLeinsterGroups := by
  change Set.Infinite { n : ℕ | HasOddOrderNonabelianLeinster n }
  have hsub : Set.range f ⊆ { n : ℕ | HasOddOrderNonabelianLeinster n } := by
    intro n hn
    rcases Set.mem_range.mp hn with ⟨k, hk⟩
    subst n
    exact hfamily k
  have hrange : (Set.range f).Infinite :=
    Set.infinite_range_of_injective hf.injective
  exact Set.Infinite.mono hsub hrange




/--
An infinite set of natural-number orders is unbounded.  This turns the
set-theoretic infinitude target into the explicit "larger than any bound"
form requested in the research problem.
-/
theorem exists_order_above_of_infinite
    (h : InfinitelyManyOddOrderNonabelianLeinsterGroups) (M : ℕ) :
    ∃ n, M < n ∧ HasOddOrderNonabelianLeinster n := by
  change Set.Infinite {n : ℕ | HasOddOrderNonabelianLeinster n} at h
  by_contra hnot
  have hbound : ∀ n, HasOddOrderNonabelianLeinster n → n ≤ M := by
    intro n hn
    by_contra hgt
    exact hnot ⟨n, Nat.lt_of_not_ge hgt, hn⟩
  have hsub :
      {n : ℕ | HasOddOrderNonabelianLeinster n} ⊆ Set.Iic M := by
    intro n hn
    exact hbound n hn
  have hfinite : ({n : ℕ | HasOddOrderNonabelianLeinster n} : Set ℕ).Finite :=
    (Set.finite_Iic M).subset hsub
  exact h hfinite

/--
A strictly increasing family gives a qualifying odd-order nonabelian
Leinster group above every prescribed order bound.
-/
theorem exists_order_above_of_strictMono_family
    (f : ℕ → ℕ) (hf : StrictMono f)
    (hfamily : ∀ k, HasOddOrderNonabelianLeinster (f k)) (M : ℕ) :
    ∃ n, M < n ∧ HasOddOrderNonabelianLeinster n := by
  exact exists_order_above_of_infinite
    (infinitelyMany_of_strictMono_family f hf hfamily) M


/--
A family of finite groups with strictly increasing orders proves the
infinitude target once each member is odd-order, Leinster, and nonabelian.
This is the final transport layer from concrete semidirect products to
the canonical Fin n predicate.
-/
theorem infinitelyMany_of_finite_group_family
    (G : ℕ → Type*) [∀ n, Group (G n)] [∀ n, Fintype (G n)]
    (hcard : StrictMono (fun n => Fintype.card (G n)))
    (hfamily : ∀ n, IsOddOrderLeinster (G n) ∧
      ∃ x y : G n, x * y ≠ y * x) :
    InfinitelyManyOddOrderNonabelianLeinsterGroups := by
  apply infinitelyMany_of_strictMono_family
    (fun n => Fintype.card (G n)) hcard
  intro n
  exact hasOddOrderNonabelianLeinster_of_group
    (G n) (hfamily n).1 (hfamily n).2

end Leinster
