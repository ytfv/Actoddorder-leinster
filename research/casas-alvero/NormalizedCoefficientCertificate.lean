import Mathlib
open scoped BigOperators
namespace CasasAlvero.NormalizedCoefficientCertificate
variable {K : Type*} [Field K]

/-- The triangular normalized witness equations imply integrality in every
subring containing all the selected witnesses. -/
theorem integral_normalized_coefficients (S : Subring K) (b w : ℕ → K) (N : ℕ)
    (hb : b 0 = 1) (hw : ∀ j, 1 ≤ j → j ≤ N → w j ∈ S)
    (he : ∀ j, 1 ≤ j → j ≤ N →
      (∑ i ∈ Finset.range (j+1), (j.choose i : K) * b i * (w j)^(j-i)) = 0) :
    ∀ j, j ≤ N → b j ∈ S := by
  intro j
  induction j using Nat.strong_induction_on with
  | ind j ih =>
    intro hj
    by_cases hz : j=0
    · subst j
      rw [hb]
      exact S.one_mem
    · have hpos : 1 ≤ j := by omega
      have h := he j hpos hj
      rw [Finset.sum_range_succ] at h
      simp only [Nat.choose_self, Nat.cast_one, one_mul, Nat.sub_self, pow_zero, mul_one] at h
      have hs : (∑ i ∈ Finset.range j, (j.choose i : K) * b i * (w j)^(j-i)) ∈ S := by
        apply S.sum_mem
        intro i hi
        have hi' := Finset.mem_range.mp hi
        exact S.mul_mem (S.mul_mem (natCast_mem S _) (ih i hi' (by omega)))
          (S.pow_mem (hw j hpos hj) _)
      have eq : b j = -(∑ i ∈ Finset.range j, (j.choose i : K) * b i * (w j)^(j-i)) := by
        linear_combination h
      rw [eq]
      exact S.neg_mem hs

/-- Difference of the full and degree-q normalized equations at a common
unit witness, after multiplying the shorter equation by binomial(n,q). -/
theorem normalized_witness_difference (n q δ : ℕ) (b : ℕ → K)
    (hqd : q ≤ δ) (hdn : δ ≤ n)
    (hf : (∑ j ∈ Finset.range (δ+1), (n.choose j : K) * b j) = 0)
    (hg : (∑ j ∈ Finset.range (q+1), (q.choose j : K) * b j) = 0) :
    (∑ j ∈ Finset.range (δ+1), (n.choose j : K) * b j) -
      (∑ j ∈ Finset.range (q+1), (n.choose j : K) * ((n-j).choose (q-j) : K) * b j) = 0 := by
  rw [hf, zero_sub, neg_eq_zero]
  have hident : (∑ j ∈ Finset.range (q+1),
      (n.choose j : K) * ((n-j).choose (q-j) : K) * b j) =
      (n.choose q : K) * ∑ j ∈ Finset.range (q+1), (q.choose j : K) * b j := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j hj
    have hj' := Finset.mem_range.mp hj
    have hnat : n.choose q * q.choose j = n.choose j * (n-j).choose (q-j) :=
      Nat.choose_mul (by omega)
    have heq := congrArg (fun z : ℕ => (z:K)) hnat
    push_cast at heq
    rw [← heq, mul_assoc]
  rw [hident, hg, mul_zero]

#print axioms integral_normalized_coefficients
#print axioms normalized_witness_difference
end CasasAlvero.NormalizedCoefficientCertificate
