import Mathlib
import Leinster.Infinitude
import Leinster.CyclicSquareTarget

/-!
# Conditional infinitude from cyclic-square cores

This file closes the logical packaging gap in the cyclic-square route.
An unbounded family of nonabelian cores B_r with
  |B_r| = r^2+r+1,  D(B_r)=2r^2
would give an unbounded family of odd-order Leinster groups
B_r × C_(r^2).

The theorem is conditional: it does not construct the cores B_r.
-/

namespace Leinster

/--
If there are nonabelian odd-order cores for a strictly increasing
sequence of odd primes, with the cyclic-square target order and
normal-subgroup sum, then there are infinitely many odd-order
nonabelian Leinster groups.
-/
theorem infinitelyMany_of_cyclicSquare_core_family
    (r : ℕ → ℕ)
    (hr : StrictMono r)
    (hprime : ∀ i, Nat.Prime (r i))
    (hodd : ∀ i, Odd (r i))
    (G : ℕ → Type)
    [∀ i, Group (G i)] [∀ i, Fintype (G i)]
    (hG : ∀ i, Fintype.card (G i) = cyclicSquareCoreOrder (r i))
    (hD : ∀ i, normalSubgroupOrderSum (G i) =
      cyclicSquareCoreNormalSum (r i))
    (hnonab : ∀ i, ∃ x y : G i, x * y ≠ y * x) :
    InfinitelyManyOddOrderNonabelianLeinsterGroups := by
  let P : ℕ → Type := fun i =>
    G i × Multiplicative (ZMod (r i ^ 2))
  letI : ∀ i, Group (P i) := fun i => inferInstance
  letI : ∀ i, Fintype (P i) := fun i => inferInstance
  have hcardP : ∀ i, Fintype.card (P i) =
      cyclicSquareCoreOrder (r i) * (r i ^ 2) := by
    intro i
    simp [P, hG i]
  have hstrict : StrictMono (fun i => Fintype.card (P i)) := by
    intro i j hij
    rw [hcardP i, hcardP j]
    have hr' : r i < r j := hr hij
    have hcore :
        cyclicSquareCoreOrder (r i) <
          cyclicSquareCoreOrder (r j) :=
      cyclicSquareCoreOrder_strictMono hr'
    have hsq : r i ^ 2 < r j ^ 2 := by
      nlinarith
    exact lt_trans
      (Nat.mul_lt_mul_of_pos_right hcore (by positivity))
      (Nat.mul_lt_mul_of_pos_left hsq (by positivity))
  have hfamily : ∀ i, IsOddOrderLeinster (P i) ∧
      ∃ x y : P i, x * y ≠ y * x := by
    intro i
    letI : NeZero ((r i) ^ 2) := ⟨pow_ne_zero 2 (hprime i).ne_zero⟩
    refine ⟨cyclicSquare_product_with_cyclic_correction_isOddOrderLeinster
      (r i) (hprime i) (hodd i) (G i) (hG i) (hD i), ?_⟩
    rcases hnonab i with ⟨x, y, hxy⟩
    exact ⟨(x, 1), (y, 1), by simpa using hxy⟩
  exact infinitelyMany_of_finite_group_family P hstrict hfamily

end Leinster
