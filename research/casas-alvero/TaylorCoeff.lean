import Mathlib

open scoped BigOperators
open Polynomial
namespace CasasAlvero.TaylorCoeff
variable {K : Type*} [Field K]

noncomputable def reverseHom : K[X] →* K[X] where
  toFun := Polynomial.reverse
  map_one' := by simpa using (Polynomial.reverse_C (1 : K))
  map_mul' := Polynomial.reverse_mul_of_domain

private theorem reverse_taylor_linear (a b : K) :
    Polynomial.reverse (Polynomial.taylor a (X-C b)) = 1+C (a-b)*X := by
  rw [map_sub, Polynomial.taylor_X, Polynomial.taylor_C, add_sub_assoc, ← C_sub]
  rw [Polynomial.reverse_add_C]
  have hx : (X : K[X]).reverse = 1 := by
    calc
      _ = (X * (1 : K[X])).reverse := by rw [mul_one]
      _ = (1 : K[X]).reverse := Polynomial.reverse_X_mul _
      _ = 1 := by simpa using (Polynomial.reverse_C (1 : K))
  simp [hx]

/-- Reversal of the translated root factorization. -/
theorem reverse_taylor_factors {ι : Type*} [Fintype ι]
    (a : K) (roots : ι → K) (mult : ι → ℕ) :
    Polynomial.reverse (Polynomial.taylor a (∏ i, (X-C (roots i))^(mult i))) =
      ∏ i, (1+C (a-roots i)*X)^(mult i) := by
  classical
  change reverseHom ((Polynomial.taylorAlgHom a) (∏ i, (X-C (roots i))^(mult i))) = _
  rw [map_prod, map_prod]
  apply Finset.prod_congr rfl
  intro i _
  rw [map_pow, map_pow]
  change (Polynomial.reverse (Polynomial.taylor a (X-C (roots i))))^(mult i) = _
  rw [reverse_taylor_linear]

/-- The reverse Taylor coefficient is precisely the complementary-order Hasse value. -/
theorem complementary_hasse_coeff (P : K[X]) (a : K) (k : ℕ)
    (hk : k ≤ P.natDegree) :
    (Polynomial.reverse (Polynomial.taylor a P)).coeff k =
      (Polynomial.hasseDeriv (P.natDegree-k) P).eval a := by
  rw [Polynomial.coeff_reverse, Polynomial.natDegree_taylor, revAt_le hk, Polynomial.taylor_coeff]

/-- Explicit equality for the factorized polynomial, the first tensor-recurrence bridge. -/
theorem factor_coeff_eq_hasse {ι : Type*} [Fintype ι]
    (a : K) (roots : ι → K) (mult : ι → ℕ) (k : ℕ)
    (hk : k ≤ ∑ i, mult i) :
    (∏ i, (1+C (a-roots i)*X)^(mult i)).coeff k =
      (Polynomial.hasseDeriv ((∑ i, mult i)-k)
        (∏ i, (X-C (roots i))^(mult i))).eval a := by
  have hdeg : (∏ i, (X-C (roots i))^(mult i)).natDegree = ∑ i, mult i := by
    rw [Polynomial.natDegree_prod_of_monic]
    · simp
    · intro i _
      exact (Polynomial.monic_X_sub_C (roots i)).pow _
  rw [← reverse_taylor_factors]
  rw [complementary_hasse_coeff _ _ _ (hdeg.symm ▸ hk), hdeg]

/-- The product of the first tensor observations vanishes whenever some
factorized root witnesses the corresponding Hasse derivative. -/
theorem product_observation_zero {ι : Type*} [Fintype ι]
    (roots : ι → K) (mult : ι → ℕ) (k : ℕ)
    (hk : k ≤ ∑ i, mult i)
    (hw : ∃ i : ι, (Polynomial.hasseDeriv ((∑ i, mult i)-k)
      (∏ i, (X-C (roots i))^(mult i))).eval (roots i) = 0) :
    (∏ i, (∏ j, (1+C (roots i-roots j)*X)^(mult j)).coeff k) = 0 := by
  classical
  obtain ⟨i, hi⟩ := hw
  apply Finset.prod_eq_zero (Finset.mem_univ i)
  rw [factor_coeff_eq_hasse _ _ _ _ hk]
  exact hi

/-- The complete tensor observation for a labelled root configuration. -/
noncomputable def observation {ι : Type*} [Fintype ι]
    (roots : ι → K) (mult : ι → ℕ) (k : ℕ) : K :=
  ∏ i, (∏ j, (1+C (roots i-roots j)*X)^(mult j)).coeff k

theorem observation_zero_index {ι : Type*} [Fintype ι]
    (roots : ι → K) (mult : ι → ℕ) : observation roots mult 0 = 1 := by
  classical
  unfold observation
  simp only [Polynomial.coeff_zero_eq_eval_zero, Polynomial.eval_prod, Polynomial.eval_pow,
    Polynomial.eval_add, Polynomial.eval_one, Polynomial.eval_mul, Polynomial.eval_C,
    Polynomial.eval_X, mul_zero, add_zero, one_pow, Finset.prod_const_one]

/-- Any label of multiplicity M makes all observations beyond n−M vanish. -/
theorem observation_zero_after {ι : Type*} [Fintype ι]
    (roots : ι → K) (mult : ι → ℕ) (i : ι) (k : ℕ)
    (hk : (∑ j, mult j) - mult i < k) : observation roots mult k = 0 := by
  classical
  unfold observation
  apply Finset.prod_eq_zero (Finset.mem_univ i)
  apply Polynomial.coeff_eq_zero_of_natDegree_lt
  let P : ι → K[X] := fun j => (1+C (roots i-roots j)*X)^(mult j)
  change (∏ j, P j).natDegree < k
  have hP : P i = 1 := by simp [P]
  have hprod : (∏ j, P j) = ∏ j ∈ (Finset.univ : Finset ι).erase i, P j := by
    rw [← Finset.prod_erase_mul Finset.univ P (Finset.mem_univ i), hP, mul_one]
  have hdeg : ∀ j, (P j).natDegree ≤ mult j := by
    intro j
    have hlin : (1+C (roots i-roots j)*X : K[X]).natDegree ≤ 1 := by
      apply Polynomial.natDegree_add_le_of_degree_le
      · simp
      · simpa only [pow_one] using Polynomial.natDegree_C_mul_X_pow_le (roots i-roots j) 1
    unfold P
    exact Polynomial.natDegree_pow_le.trans (by simpa using Nat.mul_le_mul_left (mult j) hlin)
  have hsum : ∑ j ∈ (Finset.univ : Finset ι).erase i, mult j = (∑ j, mult j)-mult i := by
    have h := Finset.sum_erase_add Finset.univ mult (Finset.mem_univ i)
    omega
  rw [hprod]
  exact ((Polynomial.natDegree_prod_le _ _).trans
    ((Finset.sum_le_sum fun j _ => hdeg j).trans hsum.le)).trans_lt hk

/-- Exact equivalence between common-root coverage and the truncated
coefficient zero-cover: later observations are automatic at the chosen label
of largest multiplicity (indeed at any chosen label's own deficiency). -/
theorem zero_cover_iff_hasse {ι : Type*} [Fintype ι]
    (roots : ι → K) (mult : ι → ℕ) (imax : ι) :
    (∀ k : ℕ, 0 < k → k ≤ (∑ i, mult i)-mult imax →
      observation roots mult k = 0) ↔
    (∀ j : ℕ, 0 < j → j < ∑ i, mult i → ∃ i,
      (Polynomial.hasseDeriv j (∏ i, (X-C (roots i))^(mult i))).eval (roots i) = 0) := by
  classical
  let n := ∑ i, mult i
  constructor
  · intro h j hj hjn
    change j < n at hjn
    let k := n-j
    have hk : k ≤ n := by dsimp [k]; omega
    have hk0 : 0 < k := by dsimp [k]; omega
    have hz : observation roots mult k = 0 := by
      by_cases hle : k ≤ n-mult imax
      · exact h k hk0 hle
      · exact observation_zero_after roots mult imax k (lt_of_not_ge hle)
    unfold observation at hz
    obtain ⟨i,_,hi⟩ := Finset.prod_eq_zero_iff.mp hz
    rw [factor_coeff_eq_hasse _ _ _ _ hk] at hi
    have he : n-k=j := by dsimp [k]; omega
    exact ⟨i, by simpa only [← he] using hi⟩
  · intro h k hk0 hk
    change k ≤ n-mult imax at hk
    have hM : 0 < mult imax ∨ mult imax = 0 := by omega
    by_cases hklt : k < n
    · have hj : 0 < n-k := by omega
      have hjn : n-k<n := by omega
      obtain ⟨i,hi⟩ := h (n-k) hj hjn
      exact product_observation_zero roots mult k (by omega) ⟨i,hi⟩
    · -- k=n can only occur if the selected multiplicity is zero. The
      -- factorization must have a positive multiplicity somewhere since n>0.
      have hkn : k = n := by omega
      have hex : ∃ i : ι, 0 < mult i := by
        by_contra! hn
        have hz : n = 0 := by
          dsimp [n]
          exact Finset.sum_eq_zero fun i _ => Nat.eq_zero_of_le_zero (hn i)
        omega
      obtain ⟨i,hi⟩ := hex
      exact observation_zero_after roots mult i k (by omega)

#print axioms observation_zero_index
#print axioms observation_zero_after
#print axioms zero_cover_iff_hasse
#print axioms reverse_taylor_factors
#print axioms complementary_hasse_coeff
#print axioms factor_coeff_eq_hasse
#print axioms product_observation_zero
end CasasAlvero.TaylorCoeff
