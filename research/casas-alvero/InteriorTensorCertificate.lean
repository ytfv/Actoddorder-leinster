import Mathlib

open scoped BigOperators
open Polynomial

namespace CasasAlvero.InteriorTensorCertificate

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

/-- Reversal of a translated split polynomial is the product of its
root-difference factors. -/
theorem reverse_taylor_factors {ι : Type*} [Fintype ι]
    (a : K) (roots : ι → K) (mult : ι → ℕ) :
    Polynomial.reverse
        (Polynomial.taylor a (∏ i, (X-C (roots i))^(mult i))) =
      ∏ i, (1+C (a-roots i)*X)^(mult i) := by
  classical
  change reverseHom ((Polynomial.taylorAlgHom a)
      (∏ i, (X-C (roots i))^(mult i))) = _
  rw [map_prod, map_prod]
  apply Finset.prod_congr rfl
  intro i _
  rw [map_pow, map_pow]
  change (Polynomial.reverse (Polynomial.taylor a (X-C (roots i))))^(mult i) = _
  rw [reverse_taylor_linear]

/-- The complementary-order Hasse derivative is the corresponding
reverse-Taylor coefficient. -/
theorem complementary_hasse_coeff (P : K[X]) (a : K) (k : ℕ)
    (hk : k ≤ P.natDegree) :
    (Polynomial.reverse (Polynomial.taylor a P)).coeff k =
      (Polynomial.hasseDeriv (P.natDegree-k) P).eval a := by
  rw [Polynomial.coeff_reverse, Polynomial.natDegree_taylor, revAt_le hk,
    Polynomial.taylor_coeff]

/-- For a split monic polynomial, each root-indexed coefficient is the
corresponding Hasse derivative value. -/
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

/-- If at least one marked label in a finite selected set witnesses the
degree-(n-k) Hasse derivative, the selected tensor observation vanishes. -/
theorem selected_product_observation_zero {ι : Type*} [Fintype ι]
    (roots : ι → K) (mult : ι → ℕ) (I : Finset ι) (k : ℕ)
    (hk : k ≤ ∑ i, mult i)
    (hw : ∃ i ∈ I,
      (Polynomial.hasseDeriv ((∑ i, mult i)-k)
        (∏ j, (X-C (roots j))^(mult j))).eval (roots i) = 0) :
    I.prod (fun i =>
      (∏ j, (1+C (roots i-roots j)*X)^(mult j)).coeff k) = 0 := by
  classical
  obtain ⟨i, hiI, hi⟩ := hw
  apply Finset.prod_eq_zero hiI
  rw [factor_coeff_eq_hasse (roots i) roots mult k hk]
  exact hi

/-- The chosen high-order witness labels kill every observation in the
finite window 1,...,delta. -/
theorem selected_product_zero_on_window {ι : Type*} [Fintype ι]
    (roots : ι → K) (mult : ι → ℕ) (I : Finset ι)
    (delta : ℕ) (hdelta : delta ≤ ∑ i, mult i)
    (hw : ∀ k, 1 ≤ k → k ≤ delta →
      ∃ i ∈ I,
        (Polynomial.hasseDeriv ((∑ i, mult i)-k)
          (∏ j, (X-C (roots j))^(mult j))).eval (roots i) = 0) :
    ∀ k, 1 ≤ k → k ≤ delta →
      I.prod (fun i =>
        (∏ j, (1+C (roots i-roots j)*X)^(mult j)).coeff k) = 0 := by
  intro k hk1 hkdelta
  exact selected_product_observation_zero roots mult I k
    (Nat.le_trans hkdelta hdelta) (hw k hk1 hkdelta)

#print axioms reverse_taylor_factors
#print axioms complementary_hasse_coeff
#print axioms factor_coeff_eq_hasse
#print axioms selected_product_observation_zero
#print axioms selected_product_zero_on_window

end CasasAlvero.InteriorTensorCertificate
