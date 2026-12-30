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


/-! ## A rational projective collision gives integral shear conjugacy. -/

open Matrix

abbrev SL := Matrix.SpecialLinearGroup (Fin 2) ℚ

/-- Action of a determinant-one rational matrix on a column vector. -/
def act (g : SL) (x : ℚ × ℚ) : ℚ × ℚ :=
  (g 0 0 * x.1 + x.2 * g 0 1, g 1 0 * x.1 + x.2 * g 1 1)

private theorem sl_det (g : SL) :
    g 0 0 * g 1 1 - g 0 1 * g 1 0 = 1 := by
  simpa only [Matrix.det_fin_two] using g.property

private theorem sl_coord (g h : SL) (i j : Fin 2) :
    (g * h) i j = g i 0 * h 0 j + g i 1 * h 1 j := by
  change ((g.val * h.val) i j) = _
  simp only [Matrix.mul_apply, Fin.sum_univ_two]

private theorem act_mul (g h : SL) (x : ℚ × ℚ) :
    act (g * h) x = act g (act h x) := by
  apply Prod.ext
  · simp only [act, sl_coord]
    ring
  · simp only [act, sl_coord]
    ring

private theorem det_act (g : SL) (x y : ℚ × ℚ) :
    detPair (act g x) (act g y) = detPair x y := by
  calc
    _ = (g 0 0 * g 1 1 - g 0 1 * g 1 0) * detPair x y := by
      unfold detPair act
      ring
    _ = _ := by rw [sl_det, one_mul]

/-- The shear along (1,n), with rational parameter t. Its value is
V(n) U(t) V(-n), written entrywise. -/
def projectiveShear (n t : ℚ) : SL :=
  ⟨!![1 - n*t, t; -(n^2)*t, 1+n*t], by
    simp [Matrix.det_fin_two] <;> ring⟩

/-- An eigenvector with multiplier α scales the shear parameter by α². -/
theorem conjugate_shear_of_eigenvector (g : SL) (n α t : ℚ)
    (h : act g (1, n) = (α, α*n)) :
    g * projectiveShear n t * g⁻¹ = projectiveShear n (α^2*t) := by
  have ha : g 0 0 + n*g 0 1 = α := by
    simpa [act] using congrArg Prod.fst h
  have hb : g 1 0 + n*g 1 1 = α*n := by
    simpa [act] using congrArg Prod.snd h
  have hd := sl_det g
  have hr : α*(g 1 1 - n*g 0 1) = 1 := by
    linear_combination hd - g 1 1*ha + g 0 1*hb
  have hq : g 1 0 - n*g 0 0 = -n*(g 1 1-n*g 0 1) := by
    linear_combination hb - n*ha
  have hr' : α^2*(g 1 1 - n*g 0 1) = α := by
    linear_combination α*hr
  have hq' : α^2*(g 1 0 - n*g 0 0) = -n*α := by
    linear_combination α^2*hq - n*hr'
  have he : g * projectiveShear n t = projectiveShear n (α^2*t) * g := by
    apply Subtype.ext
    ext i j
    fin_cases i <;> fin_cases j <;> simp only [sl_coord] <;>
      simp [projectiveShear]
    · linear_combination -n*t*ha - t*hq'
    · linear_combination t*ha - t*hr'
    · linear_combination -n*t*hb - n*t*hq'
    · linear_combination t*hb - n*t*hr'
  rw [he, mul_assoc, mul_inv_cancel, mul_one]

/-- Clear the rational denominator of a nonzero squared multiplier. -/
theorem integral_square_multiple (α : ℚ) (hα : α ≠ 0) :
    ∃ m k : ℤ, m ≠ 0 ∧ k ≠ 0 ∧ (k : ℚ) = α^2*(m : ℚ) := by
  let q := α^2
  have hq : q ≠ 0 := pow_ne_zero _ hα
  refine ⟨(q.den : ℤ), q.num, ?_, Rat.num_ne_zero.mpr hq, ?_⟩
  · exact_mod_cast q.den_ne_zero
  · have hd : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_ne_zero
    have he := (div_eq_iff hd).mp (Rat.num_div_den q)
    push_cast
    exact he

/-- If A and B carry (1,n) to the same projective line, then A⁻¹B
scales that line by a nonzero rational α. The external shear has a
nonzero integral power conjugated by A⁻¹B to another such power. -/
theorem collision_conjugates_integral_shear (A B : SL) (n : ℚ)
    (h : detPair (act A (1, n)) (act B (1, n)) = 0) :
    ∃ (α : ℚ) (m k : ℤ), α ≠ 0 ∧ m ≠ 0 ∧ k ≠ 0 ∧
      (k : ℚ) = α^2*(m : ℚ) ∧
      act (A⁻¹ * B) (1, n) = (α, α*n) ∧
      (A⁻¹ * B) * projectiveShear n (m : ℚ) * (A⁻¹ * B)⁻¹ =
        projectiveShear n (k : ℚ) := by
  let g := A⁻¹ * B
  have hg : A*g = B := by simp [g]
  have hd : detPair (1, n) (act g (1, n)) = 0 := by
    calc
      _ = detPair (act A (1, n)) (act A (act g (1, n))) :=
        (det_act A (1, n) (act g (1, n))).symm
      _ = 0 := by rw [← act_mul, hg]; exact h
  let α := (act g (1, n)).1
  have hy : (act g (1, n)).2 = α*n := by
    unfold detPair at hd
    dsimp only [α]
    linear_combination hd
  have hv : act g (1, n) = (α, α*n) := Prod.ext rfl hy
  have hα : α ≠ 0 := by
    intro hz
    have ha : g 0 0 + n*g 0 1 = 0 := by
      simpa [act, hz] using congrArg Prod.fst hv
    have hb : g 1 0 + n*g 1 1 = 0 := by
      simpa [act, hz] using congrArg Prod.snd hv
    have hf : (0 : ℚ) = 1 := by
      linear_combination sl_det g - g 1 1*ha + g 0 1*hb
    norm_num at hf
  obtain ⟨m,k,hm,hk,he⟩ := integral_square_multiple α hα
  refine ⟨α,m,k,hα,hm,hk,he,hv,?_⟩
  rw [show A⁻¹ * B = g by rfl, he]
  exact conjugate_shear_of_eigenvector g n α (m : ℚ) hv

/-- Combine the signed rank collision theorem with the concrete
determinant-one shear conjugacy. No free-product or Springer existence
hypothesis is used in this finite family implication. -/
theorem integral_shear_relation_of_abs_levels {ι : Type*} [Fintype ι]
    (A : ι → SL) (n : ℚ) (s : Finset ℚ) (h0 : 0 ∉ s)
    (hs : ∀ i j, i ≠ j →
      detPair (act (A i) (1,n)) (act (A j) (1,n)) ≠ 0 →
      |detPair (act (A i) (1,n)) (act (A j) (1,n))| ∈ s)
    (hcard : (s.card + 1)^2 < Fintype.card ι) :
    ∃ (i j : ι) (α : ℚ) (m k : ℤ), i ≠ j ∧
      α ≠ 0 ∧ m ≠ 0 ∧ k ≠ 0 ∧ (k : ℚ) = α^2*(m : ℚ) ∧
      act ((A i)⁻¹ * A j) (1,n) = (α,α*n) ∧
      ((A i)⁻¹ * A j) * projectiveShear n (m : ℚ) *
        ((A i)⁻¹ * A j)⁻¹ = projectiveShear n (k : ℚ) := by
  obtain ⟨i,j,hij,hdet⟩ := exists_det_zero_of_abs_levels
    (fun i => act (A i) (1,n)) s h0 hs hcard
  obtain ⟨α,m,k,hα,hm,hk,he,hv,hconj⟩ :=
    collision_conjugates_integral_shear (A i) (A j) n hdet
  exact ⟨i,j,α,m,k,hij,hα,hm,hk,he,hv,hconj⟩

#print axioms card_le_sq_of_det_sq_mem
#print axioms exists_det_zero_of_card_gt
#print axioms exists_det_zero_of_abs_levels
#print axioms conjugate_shear_of_eigenvector
#print axioms integral_square_multiple
#print axioms collision_conjugates_integral_shear
#print axioms integral_shear_relation_of_abs_levels

end Springer.ProjectiveCollision
