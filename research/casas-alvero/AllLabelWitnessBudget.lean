import Mathlib

/-!
# Formal arithmetic consequence of the all-label Pascal budget

The analytic/interpolation theorem is recorded in
research/casas-alvero/all_label_pascal_witness_budget.md.
This file formalizes the finite-sum step used to obtain the
maximum-root witness cap from its pairwise inequalities.
-/

namespace CasasAlvero.AllLabelWitnessBudget

open scoped BigOperators

/-- If every pair of distinct labels obeys x i + x j ≤ n, and the
total label weight is n + δ, then any one label has weight at most
n - δ/(r-2). This is the exact integer-cleared form of the
all-partners summation. -/
theorem pairwise_pointwise_cap
    {α : Type*} [Fintype α] [DecidableEq α]
    (x : α → ℤ) (n δ : ℤ)
    (hcard : 2 ≤ Fintype.card α)
    (htotal : (∑ i : α, x i) = n + δ)
    (hpair : ∀ i j : α, i ≠ j → x i + x j ≤ n)
    (i : α) :
    ((Fintype.card α : ℤ) - 2) * x i ≤
      ((Fintype.card α : ℤ) - 2) * n - δ := by
  classical
  let s : Finset α := Finset.univ.erase i
  have hsum : s.sum (fun j => x i + x j) ≤ s.sum (fun _ => n) := by
    apply Finset.sum_le_sum
    intro j hj
    have hji : j ≠ i := (Finset.mem_erase.mp hj).1
    exact hpair i j hji
  have hconst_i :
      s.sum (fun _ : α => x i) = (s.card : ℤ) * x i := by
    simp
  have hconst_n :
      s.sum (fun _ : α => n) = (s.card : ℤ) * n := by
    simp
  have hsplit :
      s.sum (fun j => x i + x j) =
        s.sum (fun _ : α => x i) + s.sum (fun j => x j) := by
    rw [Finset.sum_add_distrib]
  have hremove :
      s.sum (fun j => x j) + x i = ∑ j : α, x j := by
    dsimp [s]
    simpa using
      (Finset.sum_erase_add (s := Finset.univ) (a := i) (f := x)
        (Finset.mem_univ i))
  have hrest :
      s.sum (fun j => x j) = n + δ - x i := by
    rw [htotal] at hremove
    linarith
  have hcard' : (s.card : ℤ) = (Fintype.card α : ℤ) - 1 := by
    dsimp [s]
    simp
  rw [hsplit, hconst_i, hrest, hconst_n, hcard'] at hsum
  linarith

#print axioms pairwise_pointwise_cap

end CasasAlvero.AllLabelWitnessBudget