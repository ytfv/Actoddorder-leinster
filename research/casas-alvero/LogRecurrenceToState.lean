import Mathlib
open scoped BigOperators
open Polynomial
namespace CasasAlvero.LogRecurrenceToState
variable {K : Type*} [Field K]

/-- Convert a logarithmic derivative identity to the companion recurrence
with natural-index zero padding and finite memory. -/
theorem recurrence_from_log (A B G : K[X]) (d k : ℕ)
    (h : A*G.derivative=B*G) (hA0 : A.coeff 0=1)
    (hA : A.natDegree≤d+1) (hB : B.natDegree≤d) :
    ((k+1:ℕ):K)*G.coeff (k+1) =
      ∑ j : Fin (d+1), (B.coeff j.val - ((k:K)-(j.val:K))*A.coeff (j.val+1)) *
        (if j.val≤k then G.coeff (k-j.val) else 0) := by
  classical
  have hc := congrArg (fun P : K[X] => P.coeff k) h
  simp only [Polynomial.coeff_mul, Polynomial.coeff_derivative, Nat.cast_add, Nat.cast_one] at hc
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ
    (fun j l => A.coeff j * (G.coeff (l+1) * ((l:K)+1))) k,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ
    (fun j l => B.coeff j * G.coeff l) k] at hc
  rw [Finset.sum_range_succ'] at hc
  have hp : (∑ j ∈ Finset.range k,
      A.coeff (j+1) * (G.coeff (k-(j+1)+1) * (((k-(j+1):ℕ):K)+1))) =
      ∑ j ∈ Finset.range k, ((k:K)-(j:K))*A.coeff (j+1)*G.coeff (k-j) := by
    apply Finset.sum_congr rfl
    intro j hj
    have hj' := Finset.mem_range.mp hj
    have hnat : k-(j+1)+1=k-j := by omega
    have hcst : (((k-(j+1):ℕ):K)+1)=(k:K)-(j:K) := by
      calc
        _ = ((k-(j+1)+1:ℕ):K) := by simp only [Nat.cast_add, Nat.cast_one]
        _ = _ := by rw [hnat, Nat.cast_sub (by omega)]
    rw [hnat,hcst]
    ring
  rw [hp] at hc
  simp only [Nat.sub_zero,hA0,one_mul] at hc
  have hsum :
      ((k+1:ℕ):K)*G.coeff (k+1) =
        ∑ j ∈ Finset.range (k+1),
          (B.coeff j - ((k:K)-(j:K))*A.coeff (j+1))*G.coeff (k-j) := by
    have hT : (∑ j ∈ Finset.range (k+1), ((k:K)-(j:K))*A.coeff (j+1)*G.coeff (k-j)) =
        ∑ j ∈ Finset.range k, ((k:K)-(j:K))*A.coeff (j+1)*G.coeff (k-j) := by
      rw [Finset.sum_range_succ]; simp
    have hsub : (∑ j ∈ Finset.range (k+1), (B.coeff j-((k:K)-(j:K))*A.coeff (j+1))*G.coeff (k-j)) =
        (∑ j ∈ Finset.range (k+1), B.coeff j*G.coeff (k-j)) -
        ∑ j ∈ Finset.range (k+1), ((k:K)-(j:K))*A.coeff (j+1)*G.coeff (k-j) := by
      rw [← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro j _
      ring
    rw [hsub,hT,Nat.cast_add,Nat.cast_one]
    linear_combination hc
  rw [hsum]
  let F : ℕ → K := fun j =>
    (B.coeff j - ((k:K)-(j:K))*A.coeff (j+1))*(if j≤k then G.coeff (k-j) else 0)
  change _ = ∑ j : Fin (d+1), F j.val
  rw [Fin.sum_univ_eq_sum_range]
  have hF (j : ℕ) (hj : k+1≤j ∨ d+1≤j) : F j=0 := by
    rcases hj with hj|hj
    · simp [F, show ¬j≤k by omega]
    · have hBj := Polynomial.coeff_eq_zero_of_natDegree_lt (p := B) (n := j) (by omega)
      have hAj := Polynomial.coeff_eq_zero_of_natDegree_lt (p := A) (n := j+1) (by omega)
      simp [F,hBj,hAj]
  calc
    _ = ∑ j ∈ Finset.range (k+1), F j := by
      apply Finset.sum_congr rfl
      intro j hj
      simp [F,show j≤k by exact Nat.le_of_lt_succ (Finset.mem_range.mp hj)]
    _ = ∑ j ∈ Finset.range (max (k+1) (d+1)), F j := by
      exact Finset.sum_subset (Finset.range_mono (le_max_left _ _))
        (fun j _ hj => hF j (Or.inl (Nat.le_of_not_gt (fun hlt => hj (Finset.mem_range.mpr hlt)))))
    _ = ∑ j ∈ Finset.range (d+1), F j := by
      symm
      exact Finset.sum_subset (Finset.range_mono (le_max_right _ _))
        (fun j _ hj => hF j (Or.inr (Nat.le_of_not_gt (fun hlt => hj (Finset.mem_range.mpr hlt)))))
    _ = _ := rfl

#print axioms recurrence_from_log
end CasasAlvero.LogRecurrenceToState
