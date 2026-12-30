import Mathlib

namespace Springer.ProjectiveCollision

open scoped BigOperators

/-- The determinant pairing of two rational column vectors. -/
def detPair (x y : ℚ × ℚ) : ℚ := x.1 * y.2 - x.2 * y.1

abbrev EvenIndex (k : ℕ) := Σ r : Fin (k + 1), Fin (2 * r.val + 1)

private theorem card_evenIndex (k : ℕ) :
    Fintype.card (EvenIndex k) = (k + 1)^2 := by
  classical
  unfold EvenIndex
  rw [Fintype.card_sigma]
  simp only [Fintype.card_fin]
  induction k with
  | zero => norm_num
  | succ k ih =>
      rw [Fin.sum_univ_castSucc]
      simp only [Fin.val_castSucc, Fin.val_last]
      rw [ih]
      ring

/-- Monomials of even total degree at most 2k, evaluated on a finite family. -/
def evenMon {ι : Type*} (v : ι → ℚ × ℚ) (k : ℕ)
    (p : EvenIndex k) : ι → ℚ :=
  fun j => (v j).1 ^ (2 * p.1.val - p.2.val) * (v j).2 ^ p.2.val

private def evenSpan {ι : Type*} (v : ι → ℚ × ℚ) (k : ℕ) :
    Submodule ℚ (ι → ℚ) := Submodule.span ℚ (Set.range (evenMon v k))

private theorem det_pow_mem {ι : Type*} (v : ι → ℚ × ℚ)
    (k r : ℕ) (hr : r ≤ k) (i : ι) :
    (fun j => detPair (v i) (v j) ^ (2 * r)) ∈ evenSpan v k := by
  classical
  let m := 2 * r
  let coeff (a : ℕ) : ℚ :=
    (-1 : ℚ) ^ (a + m) * (v i).1 ^ a * (v i).2 ^ (m - a) * (m.choose a : ℚ)
  have hsum : (fun j => detPair (v i) (v j) ^ (2 * r)) =
      ∑ a ∈ Finset.range (m + 1),
        coeff a • (fun j : ι => (v j).1 ^ (m - a) * (v j).2 ^ a) := by
    funext j
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, detPair, coeff]
    change ((v i).1 * (v j).2 - (v i).2 * (v j).1) ^ m = _
    rw [sub_pow]
    apply Finset.sum_congr rfl
    intro a ha
    rw [mul_pow, mul_pow]
    ring
  rw [hsum]
  apply Submodule.sum_mem
  intro a ha
  apply Submodule.smul_mem
  apply Submodule.subset_span
  have ha' : a < 2 * r + 1 := by
    simpa [m] using Finset.mem_range.mp ha
  refine ⟨⟨⟨r, by omega⟩, ⟨a, ha'⟩⟩, ?_⟩
  rfl

open Polynomial in
private theorem level_degree (s : Finset ℚ) :
    (∏ a ∈ s, (1 - C (a⁻¹) * X : ℚ[X])).natDegree ≤ s.card := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
      rw [Finset.prod_insert ha, Finset.card_insert_of_notMem ha]
      have hf : (1 - C (a⁻¹) * X : ℚ[X]).natDegree ≤ 1 := by
        rw [sub_eq_add_neg, Polynomial.natDegree_one_add, Polynomial.natDegree_neg]
        exact (Polynomial.natDegree_C_mul_le _ _).trans (by simp)
      exact (Polynomial.natDegree_mul_le).trans (by omega)

/-- Cardinality bound when all off-diagonal determinant squares lie in
a specified finite set of nonzero levels. -/
theorem card_le_sq_of_det_sq_mem {ι : Type*} [Fintype ι]
    (v : ι → ℚ × ℚ) (s : Finset ℚ) (h0 : 0 ∉ s)
    (hs : ∀ i j, i ≠ j → detPair (v i) (v j) ^ 2 ∈ s) :
    Fintype.card ι ≤ (s.card + 1)^2 := by
  classical
  let p : Polynomial ℚ := ∏ a ∈ s, (1 - Polynomial.C (a⁻¹) * Polynomial.X)
  have hpdeg : p.natDegree ≤ s.card := level_degree s
  have heval (z : ℚ) : p.eval z =
      ∑ r ∈ Finset.range (s.card + 1), p.coeff r * z ^ r := by
    rw [Polynomial.eval_eq_sum]
    exact Polynomial.sum_over_range' p (f := fun e a => a * z ^ e)
      (fun _ => zero_mul _) (s.card + 1)
      (Nat.lt_succ_of_le hpdeg)
  have hrow (i : ι) : (fun j => p.eval (detPair (v i) (v j) ^ 2)) ∈
      evenSpan v s.card := by
    have hsum : (fun j => p.eval (detPair (v i) (v j) ^ 2)) =
        ∑ r ∈ Finset.range (s.card + 1),
          p.coeff r • (fun j : ι => detPair (v i) (v j) ^ (2 * r)) := by
      funext j
      rw [heval]
      simp [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, pow_mul]
    rw [hsum]
    apply Submodule.sum_mem
    intro r hr
    apply Submodule.smul_mem
    exact det_pow_mem v s.card r (Nat.le_of_lt_succ (Finset.mem_range.mp hr)) i
  have hdelta (i : ι) : (fun j : ι => if j = i then (1 : ℚ) else 0) ∈
      evenSpan v s.card := by
    convert hrow i using 1
    funext j
    by_cases hij : j = i
    · subst j
      rw [show detPair (v i) (v i) = 0 by unfold detPair; ring]
      simp [p, Polynomial.eval_prod]
    · have hm := hs i j (Ne.symm hij)
      have hn : detPair (v i) (v j) ^ 2 ≠ 0 := fun h => h0 (h ▸ hm)
      simp only [if_neg hij, p, Polynomial.eval_prod]
      symm
      exact Finset.prod_eq_zero hm (by simp [hn])
  have htop : evenSpan v s.card = ⊤ := by
    apply top_unique
    intro x _
    have hx : x = ∑ i : ι, x i • (fun j : ι => if j = i then (1 : ℚ) else 0) := by
      funext j
      simp [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, mul_ite]
    rw [hx]
    exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (hdelta i)
  have hdim := finrank_le_of_span_eq_top (R := ℚ) (v := evenMon v s.card) htop
  rw [Module.finrank_fintype_fun_eq_card, card_evenIndex] at hdim
  exact hdim

/-- Squared determinant-level bound forces a projective collision. -/
theorem exists_det_zero_of_card_gt {ι : Type*} [Fintype ι]
    (v : ι → ℚ × ℚ) (s : Finset ℚ) (h0 : 0 ∉ s)
    (hs : ∀ i j, i ≠ j → detPair (v i) (v j) ≠ 0 →
      detPair (v i) (v j) ^ 2 ∈ s)
    (hcard : (s.card + 1)^2 < Fintype.card ι) :
    ∃ i j, i ≠ j ∧ detPair (v i) (v j) = 0 := by
  by_contra hn
  have hne (i j : ι) (hij : i ≠ j) : detPair (v i) (v j) ≠ 0 := by
    intro hd
    exact hn ⟨i, j, hij, hd⟩
  exact (not_lt_of_ge (card_le_sq_of_det_sq_mem v s h0
    (fun i j hij => hs i j hij (hne i j hij)))) hcard

/-- Absolute determinant levels give the same collision bound, by squaring. -/
theorem exists_det_zero_of_abs_levels {ι : Type*} [Fintype ι]
    (v : ι → ℚ × ℚ) (s : Finset ℚ) (h0 : 0 ∉ s)
    (hs : ∀ i j, i ≠ j → detPair (v i) (v j) ≠ 0 →
      |detPair (v i) (v j)| ∈ s)
    (hcard : (s.card + 1)^2 < Fintype.card ι) :
    ∃ i j, i ≠ j ∧ detPair (v i) (v j) = 0 := by
  classical
  let t := s.image (fun a => a ^ 2)
  have ht0 : 0 ∉ t := by
    intro hm
    obtain ⟨a, ha, heq⟩ := Finset.mem_image.mp hm
    have hz : a = 0 := by simpa using heq
    exact h0 (hz ▸ ha)
  have hmem (i j : ι) (hij : i ≠ j) (hne : detPair (v i) (v j) ≠ 0) :
      detPair (v i) (v j) ^ 2 ∈ t := by
    exact Finset.mem_image.mpr ⟨|detPair (v i) (v j)|, hs i j hij hne, sq_abs _⟩
  have hsize : t.card ≤ s.card := Finset.card_image_le
  have hp : (t.card + 1)^2 ≤ (s.card + 1)^2 := by gcongr
  exact exists_det_zero_of_card_gt v t ht0 hmem (lt_of_le_of_lt hp hcard)

#print axioms card_le_sq_of_det_sq_mem
#print axioms exists_det_zero_of_card_gt
#print axioms exists_det_zero_of_abs_levels

end Springer.ProjectiveCollision
