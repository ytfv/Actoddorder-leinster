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

#print axioms reverse_taylor_factors
#print axioms complementary_hasse_coeff
#print axioms factor_coeff_eq_hasse
#print axioms product_observation_zero
end CasasAlvero.TaylorCoeff
