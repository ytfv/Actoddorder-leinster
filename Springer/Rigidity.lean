import Springer.Quotient

/-!
# A finite system of relations forcing the character in Springer's question

The generators in this file are indexed by matrices in the given image.
This avoids any size bound on the group in the original question.
-/

namespace Springer.Rigidity
open Matrix
noncomputable section

variable {G : Type*} [Group G]

/-- A reducible two-dimensional representation has constant trace two.
    The invariant line supplies a character, which must be trivial. -/
theorem reducible_trace (h : SpringerProperty G) (σ : G →* CM 2)
    (hs : ¬ Irred σ) (x : G) : (σ x).trace = 2 := by
  unfold Irred at hs
  push Not at hs
  obtain ⟨v, b, hv, hb, hm⟩ := hs
  let w (g : G) := σ g *ᵥ v
  have orth (g : G) : b 0 * w g 0 + b 1 * w g 1 = 0 := by
    simpa only [w, Matrix.mulVec, dotProduct, Fin.sum_univ_two] using hm g
  have orth' : b 0 * v 0 + b 1 * v 1 = 0 := by simpa [w] using orth 1
  have parallel (g : G) : v 0 * w g 1 - v 1 * w g 0 = 0 := by
    by_cases bp : b 0 = 0
    · have bn : b 1 ≠ 0 := by
        intro be
        apply hb
        funext i
        fin_cases i <;> simp [bp, be]
      apply mul_left_cancel₀ bn
      linear_combination v 0 * orth g - w g 0 * orth'
    · apply mul_left_cancel₀ bp
      linear_combination w g 1 * orth' - v 1 * orth g
  obtain ⟨i, hi⟩ : ∃ i, v i ≠ 0 := by
    by_contra! hn
    exact hv (funext hn)
  let c (g : G) := w g i / v i
  have line (g : G) : σ g *ᵥ v = c g • v := by
    funext j
    change w g j = w g i / v i * v j
    field_simp
    have di : i = 0 ∨ i = 1 := by fin_cases i <;> simp
    have dj : j = 0 ∨ j = 1 := by fin_cases j <;> simp
    rcases di with rfl | rfl <;> rcases dj with rfl | rfl
    · ring
    · linear_combination parallel g
    · linear_combination -parallel g
    · ring
  let χ : G →* ℂ := {
    toFun := c
    map_one' := by simp only [c, w, map_one, Matrix.one_mulVec, div_self hi]
    map_mul' := by
      intro g k
      have eq := line (g*k)
      rw [map_mul, ← Matrix.mulVec_mulVec, line k, Matrix.mulVec_smul, line g] at eq
      apply mul_right_cancel₀ hi
      simpa [mul_comm, mul_left_comm, mul_assoc] using (congrFun eq i).symm }
  have fixed : σ x *ᵥ v = v := by
    have he : c x = 1 := character_trivial h χ x
    rw [line x, he, one_smul]
  have e₀ := congrFun fixed 0
  have e₁ := congrFun fixed 1
  simp only [Matrix.mulVec, dotProduct, Fin.sum_univ_two] at e₀ e₁
  have hd := det_one h σ x
  rw [Matrix.det_fin_two] at hd
  simp only [Matrix.trace, Matrix.diag, Fin.sum_univ_two]
  apply mul_right_cancel₀ hi
  have di : i = 0 ∨ i = 1 := by fin_cases i <;> simp
  rcases di with rfl | rfl
  · linear_combination v 0 * hd + (1 - σ x 1 1) * e₀ + σ x 0 1 * e₁
  · linear_combination v 1 * hd + (1 - σ x 0 0) * e₁ + σ x 1 0 * e₀

theorem trace_choice (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (σ : G →* CM 2) : (∀ x, (σ x).trace = 2) ∨ ∀ x, (σ x).trace = (ρ x).trace := by
  by_cases hs : Irred σ
  · exact Or.inr ((h 2 (by decide)).2 ρ σ hi hs).trace_eq
  · exact Or.inl (reducible_trace h σ hs)

open Cardinal MvPolynomial

lemma complex_size : ℵ₀ < #ℂ := by
  have h : ℵ₀ < #ℝ := by rw [Cardinal.mk_real]; exact Cardinal.aleph0_lt_continuum
  exact h.trans_le (Cardinal.mk_le_of_injective Complex.ofReal_injective)

/-- A proper ideal in this polynomial ring admits a complex specialization.
    Its action on the coefficient field need only fix rational numbers. -/
theorem specialize {ι : Type} (hi : #ι ≤ #ℂ) (I : Ideal (MvPolynomial ι ℂ))
    (hne : I ≠ ⊤) :
    ∃ f : MvPolynomial ι ℂ →+* ℂ, I ≤ RingHom.ker f := by
  obtain ⟨J, hJ, hIJ⟩ := Ideal.exists_le_maximal I hne
  let R := MvPolynomial ι ℂ
  let K := R ⧸ J
  let _ : Field K := Ideal.Quotient.field J
  let L := AlgebraicClosure K
  let φ : R →+* L := (algebraMap K L).comp (Ideal.Quotient.mk J)
  let ιC : ℂ →+* L := φ.comp C
  let _ : CharZero L := ⟨by
    intro n m eq
    apply Nat.cast_injective (R := ℂ)
    apply ιC.injective
    rw [map_natCast, map_natCast, eq]⟩
  have un : ℵ₀ < #ℂ := complex_size
  have upper : #R ≤ #ℂ :=
    MvPolynomial.cardinalMk_le_max.trans (max_le (max_le le_rfl hi) un.le)
  have bound : #K ≤ #ℂ :=
    (Cardinal.mk_le_of_surjective (Ideal.Quotient.mk_surjective (I := J))).trans upper
  have card : #ℂ = #L := le_antisymm
    (Cardinal.mk_le_of_injective ιC.injective)
    ((Algebra.IsAlgebraic.cardinalMk_le_max K L).trans (max_le bound un.le))
  obtain ⟨e⟩ := IsAlgClosed.ringEquiv_of_equiv_of_charZero un (Cardinal.eq.mp card)
  refine ⟨e.symm.toRingHom.comp φ, fun p hp => ?_⟩
  have hz : Ideal.Quotient.mk J p = 0 := Ideal.Quotient.eq_zero_iff_mem.mpr (hIJ hp)
  change e.symm (algebraMap K L (Ideal.Quotient.mk J p)) = 0
  rw [hz, map_zero, map_zero]

#print axioms trace_choice
#print axioms specialize


/-- Finite character for simultaneous vanishing. The relation index type can
    be larger than the ring. Only the number of variables is bounded. -/
theorem finite_inconsistent {ι : Type} (hi : #ι ≤ #ℂ)
    {A : Type*} (P : A → MvPolynomial ι ℂ)
    (bad : ∀ f : MvPolynomial ι ℂ →+* ℂ, (∀ a, f (P a) = 0) → False) :
    ∃ s : Finset A, ∀ f : MvPolynomial ι ℂ →+* ℂ, (∀ a ∈ s, f (P a) = 0) → False := by
  classical
  let R := MvPolynomial ι ℂ
  have whole : Ideal.span (Set.range P) = ⊤ := by
    by_contra hn
    obtain ⟨f, hf⟩ := specialize hi _ hn
    exact bad f (fun a => hf (Ideal.subset_span (Set.mem_range_self a)))
  have fin (p : R) (hp : p ∈ Submodule.span R (Set.range P)) :
      ∃ s : Finset A, ∀ f : R →+* ℂ, (∀ a ∈ s, f (P a) = 0) → f p = 0 := by
    induction hp using Submodule.span_induction with
    | mem q hq =>
      obtain ⟨a, rfl⟩ := hq
      exact ⟨{a}, fun _ hf => hf a (Finset.mem_singleton_self _)⟩
    | zero => exact ⟨∅, fun f _ => f.map_zero⟩
    | add a b _ _ ha hb =>
      obtain ⟨s,hs⟩ := ha
      obtain ⟨t,ht⟩ := hb
      refine ⟨s ∪ t, fun f hf => ?_⟩
      rw [map_add, hs f (fun a ha => hf a (Finset.mem_union_left _ ha)),
        ht f (fun b hb => hf b (Finset.mem_union_right _ hb)), add_zero]
    | smul r a _ ha =>
      obtain ⟨s,hs⟩ := ha
      refine ⟨s, fun f hf => ?_⟩
      rw [smul_eq_mul, map_mul, hs f hf, mul_zero]
  have hone : (1 : R) ∈ Ideal.span (Set.range P) := by rw [whole]; trivial
  obtain ⟨s,hs⟩ := fin 1 hone
  exact ⟨s, fun f hf => one_ne_zero (f.map_one.symm.trans (hs f hf))⟩

abbrev Vars := CM 2 × Fin 2 × Fin 2 × Fin 2
abbrev Poly := MvPolynomial Vars ℂ

theorem vars_bound : #Vars ≤ #ℂ := by
  let w (x : CM 2) := ((x 0 0,x 0 1),(x 1 0,x 1 1))
  have inj : Function.Injective w := by
    intro x y e
    simp [w] at e
    ext i j
    have di : i = 0 ∨ i = 1 := by fin_cases i <;> simp
    have dj : j = 0 ∨ j = 1 := by fin_cases j <;> simp
    rcases di with rfl | rfl <;> rcases dj with rfl | rfl <;> tauto
  have hc : ℵ₀ ≤ #ℂ := complex_size.le
  have h₁ : #(CM 2) ≤ #ℂ := by
    have hh := Cardinal.mk_le_of_injective inj
    simpa only [Cardinal.mk_prod, Cardinal.lift_id, Cardinal.mul_eq_self hc] using hh
  have h₂ : #(Fin 2 × Fin 2 × Fin 2) ≤ #ℂ :=
    (Cardinal.mk_le_aleph0 (α := Fin 2 × Fin 2 × Fin 2)).trans hc
  unfold Vars
  simp only [Cardinal.mk_prod, Cardinal.lift_id]
  exact (mul_le_mul' h₁ h₂).trans_eq (Cardinal.mul_eq_self hc)

inductive Rule (G : Type*) where
  | unit (i j : Fin 2)
  | mult (g k : G) (i j : Fin 2)
  | exclude

def letter (A : CM 2) (i j : Fin 2) : Poly := X (A,0,i,j)
def aux : Poly := X (1,1,0,0)
def tr (A : CM 2) : Poly := letter A 0 0 + letter A 1 1

def relations (ρ : G →* CM 2) (x y : G) (t : ℚ) : Rule G → Poly
  | .unit i j => letter 1 i j - if i = j then 1 else 0
  | .mult g k i j => letter (ρ (g*k)) i j -
      (letter (ρ g) i 0 * letter (ρ k) 0 j + letter (ρ g) i 1 * letter (ρ k) 1 j)
  | .exclude => aux * ((tr (ρ x) - 2) * (tr (ρ y) - C (t : ℂ))) - 1

def matOf (f : Poly →+* ℂ) (A : CM 2) : CM 2 := Matrix.of fun i j => f (letter A i j)

lemma tr_of (f : Poly →+* ℂ) (A : CM 2) : f (tr A) = (matOf f A).trace := by
  simp [tr, matOf, Matrix.trace, Matrix.diag, Fin.sum_univ_two]

theorem inconsistent (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (x y : G) {t : ℚ} (ht : (t : ℂ) = (ρ y).trace)
    (f : Poly →+* ℂ) (hf : ∀ a, f (relations ρ x y t a) = 0) : False := by
  let σ : G →* CM 2 := {
    toFun := fun g => matOf f (ρ g)
    map_one' := by
      rw [map_one]
      ext i j
      have he := hf (.unit i j)
      by_cases ij : i = j <;>
        simpa [relations, ij, matOf, Matrix.one_apply, sub_eq_zero] using he
    map_mul' := by
      intro g k
      ext i j
      have he := hf (.mult g k i j)
      simpa only [relations, map_sub, map_add, map_mul f, sub_eq_zero, matOf,
        Matrix.of_apply, Matrix.mul_apply, Fin.sum_univ_two] using he }
  have fix : f (C (t : ℂ)) = (t : ℂ) := map_ratCast (f.comp C) t
  have he := hf .exclude
  simp only [relations, map_sub, map_one, map_mul, tr_of, map_ofNat, fix] at he
  rw [ht] at he
  change f aux * (((σ x).trace - 2) * ((σ y).trace - (ρ y).trace)) - 1 = 0 at he
  rcases trace_choice h hi σ with e | e
  · simp [e x] at he
  · simp [e y] at he

#print axioms inconsistent


def pair : Rule G → G × G
  | .mult g k _ _ => (g,k)
  | _ => (1,1)

set_option maxHeartbeats 800000 in
/-- Exact finite constraint on two characters. Only the indicated finite
    multiplication tests are needed, even for functions which are not
    homomorphisms. No bound on the size of G is imposed. -/
theorem pair_rigidity (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (x y : G) :
    ∃ s : Finset (G × G), ∀ F : CM 2 → CM 2, F 1 = 1 →
      (∀ p ∈ s, F (ρ (p.1*p.2)) = F (ρ p.1) * F (ρ p.2)) →
      (F (ρ x)).trace = 2 ∨ (F (ρ y)).trace = (ρ y).trace := by
  classical
  obtain ⟨t, ht⟩ := rational_trace h hi (by decide) y
  obtain ⟨S, hS⟩ := finite_inconsistent vars_bound _ (inconsistent h hi x y ht)
  refine ⟨S.image pair, ?_⟩
  intro F hu hm
  by_contra! hn
  let d := ((F (ρ x)).trace - 2) * ((F (ρ y)).trace - (ρ y).trace)
  have hd : d ≠ 0 := mul_ne_zero (sub_ne_zero.mpr hn.1) (sub_ne_zero.mpr hn.2)
  let u : Vars → ℂ := fun (A,k,i,j) => if k = 0 then F A i j else d⁻¹
  let f : Poly →+* ℂ := (aeval u).toRingHom
  have letter_eval (A : CM 2) (i j : Fin 2) : f (letter A i j) = F A i j := by
    simp [letter, f, u]
  have aux_eval : f aux = d⁻¹ := by simp [f, aux, u]
  have tr_eval (A : CM 2) : f (tr A) = (F A).trace := by
    simp only [tr, map_add, letter_eval, Matrix.trace, Matrix.diag, Fin.sum_univ_two]
  have fix : f (C (t : ℂ)) = (t : ℂ) := map_ratCast (f.comp C) t
  apply hS f
  intro a ha
  cases a with
  | unit i j =>
    by_cases ij : i = j <;>
      simp [relations, letter_eval, hu, ij]
  | mult g k i j =>
    have eq : F (ρ (g*k)) = F (ρ g) * F (ρ k) :=
      hm (g,k) (Finset.mem_image.mpr ⟨.mult g k i j, ha, rfl⟩)
    simp only [relations, map_sub, map_add, map_mul f, letter_eval, eq,
      Matrix.mul_apply, Fin.sum_univ_two, sub_self]
  | exclude =>
    simp only [relations, map_sub, map_one, map_mul, aux_eval, tr_eval, map_ofNat,
      fix]
    rw [ht]
    exact sub_eq_zero.mpr (inv_mul_cancel₀ hd)

#print axioms pair_rigidity


/-- A single finite set of multiplication tests controls the *entire* trace
    pattern on the requested set. One cannot mix the two branches. -/
theorem finite_rigidity (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (T : Finset G) :
    ∃ s : Finset (G × G), ∀ F : CM 2 → CM 2, F 1 = 1 →
      (∀ p ∈ s, F (ρ (p.1*p.2)) = F (ρ p.1) * F (ρ p.2)) →
      (∀ x ∈ T, (F (ρ x)).trace = 2) ∨
      (∀ y ∈ T, (F (ρ y)).trace = (ρ y).trace) := by
  classical
  choose b hb using pair_rigidity h hi
  refine ⟨T.biUnion (fun x => T.biUnion (b x)), ?_⟩
  intro F hu hm
  by_cases he : ∀ x ∈ T, (F (ρ x)).trace = 2
  · exact Or.inl he
  push Not at he
  obtain ⟨x,hx,hn⟩ := he
  refine Or.inr (fun y hy => (hb x y F hu ?_).resolve_left hn)
  exact fun p hp => hm p (Finset.mem_biUnion.mpr ⟨x, hx,
    Finset.mem_biUnion.mpr ⟨y, hy, hp⟩⟩)

#print axioms finite_rigidity

end
end Springer.Rigidity
