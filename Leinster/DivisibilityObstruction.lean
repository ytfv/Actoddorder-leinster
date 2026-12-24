import Leinster.Basic
import Leinster.ArithmeticObstruction

namespace Leinster

/-- A Leinster group cannot have order divisible by q while its normal
subgroup order sum is one modulo q. -/
theorem not_leinster_of_sum_one_mod
    (G : Type*) [Group G] [Fintype G]
    (q a c : ℕ) (hq : 1 < q)
    (hcard : Fintype.card G = q * c)
    (hsum : normalSubgroupOrderSum G = 1 + q * a) :
    ¬ IsLeinster G := by
  intro h
  have heq : 1 + q * a = 2 * (q * c) := by
    calc
      1 + q * a = normalSubgroupOrderSum G := hsum.symm
      _ = 2 * Fintype.card G := h
      _ = 2 * (q * c) := by rw [hcard]
  exact normal_sum_obstruction q a c hq heq

/-- The same obstruction applies to odd-order candidates. -/
theorem not_oddOrderLeinster_of_sum_one_mod
    (G : Type*) [Group G] [Fintype G]
    (q a c : ℕ) (hq : 1 < q)
    (hcard : Fintype.card G = q * c)
    (hsum : normalSubgroupOrderSum G = 1 + q * a) :
    ¬ IsOddOrderLeinster G := by
  intro h
  exact not_leinster_of_sum_one_mod G q a c hq hcard hsum h.1

end Leinster
