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


/-! ## Passing from finite relations to words of unbounded length

The two words in the quotient test may change with the partial assignment.
Only the finite alphabet is fixed. -/

open scoped Classical

abbrev PairSpace := CM 2 × CM 2
def depth := Module.finrank ℂ PairSpace + 1

def ball (T : Finset G) : ℕ → Finset G
  | 0 => {1}
  | n+1 => ball T n ∪ (T ×ˢ ball T n).image (fun p => p.1 * p.2)

lemma ball_mono (T : Finset G) : Monotone (ball T) := by
  apply monotone_nat_of_le_succ
  intro n
  rw [ball]
  exact Finset.subset_union_left

def Matches (ρ : G →* CM 2) (E : Finset (G × G)) (F : CM 2 → CM 2) :=
  F 1 = 1 ∧ ∀ p ∈ E, F (ρ (p.1*p.2)) = F (ρ p.1) * F (ρ p.2)

def word (ρ : G →* CM 2) (F : CM 2 → CM 2) (w : List G) : CM 2 :=
  (w.map (fun x => F (ρ x))).prod

def Uses (T : Finset G) (w : List G) : Prop := ∀ a ∈ w, a ∈ T

lemma stable_step (V : ℕ → Submodule ℂ PairSpace) (hm : Monotone V) :
    ∃ n < depth, V (n+1) = V n := by
  by_contra! bad
  have inc (i : ℕ) (hi : i < depth) :
      Module.finrank ℂ (V i) < Module.finrank ℂ (V (i+1)) := by
    by_contra! he
    exact bad i hi (Submodule.eq_of_le_of_finrank_le (hm (Nat.le_succ i)) he).symm
  have ub (i : ℕ) (hi : i ≤ depth) : i ≤ Module.finrank ℂ (V i) := by
    induction i with
    | zero => exact Nat.zero_le _
    | succ i ih => exact Nat.succ_le_of_lt ((ih (by omega)).trans_lt (inc i hi))
  have impossible := (ub depth le_rfl).trans (V depth).finrank_le
  unfold depth at impossible
  exact Nat.not_succ_le_self _ impossible

lemma propagate (ρ θ : G →* CM 2) (T : Finset G) (F : CM 2 → CM 2)
    (hm : Matches ρ (T ×ˢ ball T depth) F)
    (he : ∀ x ∈ ball T depth, (F (ρ x)).trace = (θ x).trace) :
    ∀ w : List G, Uses T w → (word ρ F w).trace = (θ w.prod).trace := by
  let v (x : G) : PairSpace := (F (ρ x), θ x)
  let V (i : ℕ) : Submodule ℂ PairSpace := Submodule.span ℂ (v '' (ball T i : Set G))
  have mono : Monotone V := by
    intro i j hij
    exact Submodule.span_mono (Set.image_mono (fun _ ha => ball_mono T hij ha))
  obtain ⟨n, hn, stab⟩ := stable_step V mono
  have step (g : G) (hg : g ∈ T) (q : PairSpace) (hq : q ∈ V n) :
      v g * q ∈ V n := by
    change q ∈ Submodule.span ℂ (v '' (ball T n : Set G)) at hq
    induction hq using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨y,hy,rfl⟩ := hx
      have hmul : F (ρ (g*y)) = F (ρ g) * F (ρ y) :=
        hm.2 (g,y) (Finset.mem_product.mpr ⟨hg, ball_mono T hn.le hy⟩)
      have eq : v g * v y = v (g*y) := Prod.ext hmul.symm (map_mul θ g y).symm
      rw [eq, ← stab]
      apply Submodule.subset_span
      refine ⟨g*y, ?_, rfl⟩
      change g*y ∈ ball T (n+1)
      rw [ball]
      exact Finset.mem_union_right _ (Finset.mem_image.mpr
        ⟨(g,y), Finset.mem_product.mpr ⟨hg,hy⟩,rfl⟩)
    | zero => rw [mul_zero]; exact (V n).zero_mem
    | add x y _ _ hx hy => rw [mul_add]; exact (V n).add_mem hx hy
    | smul c x _ hx => rw [mul_smul_comm]; exact (V n).smul_mem c hx
  have agrees (q : PairSpace) (hq : q ∈ V n) : q.1.trace = q.2.trace := by
    change q ∈ Submodule.span ℂ (v '' (ball T n : Set G)) at hq
    induction hq using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨y,hy,rfl⟩ := hx
      exact he y (ball_mono T hn.le hy)
    | zero => rfl
    | add x y _ _ hx hy =>
      change (x.1+y.1).trace = (x.2+y.2).trace
      rw [Matrix.trace_add, Matrix.trace_add, hx, hy]
    | smul c x _ hx =>
      change (c • x.1).trace = (c • x.2).trace
      rw [Matrix.trace_smul, Matrix.trace_smul, hx]
  intro w hw
  apply agrees (word ρ F w, θ w.prod)
  induction w with
  | nil =>
    have h1 : v 1 ∈ V n := Submodule.subset_span ⟨1,
      ball_mono T (Nat.zero_le n) (by simp [ball]),rfl⟩
    simpa [word, v, hm.1] using h1
  | cons g l ih =>
    have hg := hw g (by simp)
    have hp := step g hg _ (ih (fun a ha => hw a (List.mem_cons_of_mem _ ha)))
    simp only [List.prod_cons, map_mul θ]
    exact hp

theorem word_rigidity (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (T : Finset G) :
    ∃ E : Finset (G × G), ∀ F : CM 2 → CM 2, Matches ρ E F →
      (∀ w, Uses T w → (word ρ F w).trace = 2) ∨
      (∀ w, Uses T w → (word ρ F w).trace = (ρ w.prod).trace) := by
  obtain ⟨s,hs⟩ := finite_rigidity h hi (ball T depth)
  refine ⟨s ∪ (T ×ˢ ball T depth), ?_⟩
  intro F hf
  have hm : Matches ρ (T ×ˢ ball T depth) F :=
    ⟨hf.1, fun p hp => hf.2 p (Finset.mem_union_right _ hp)⟩
  rcases hs F hf.1 (fun p hp => hf.2 p (Finset.mem_union_left _ hp)) with ht | ht
  · have h2 : (1 : CM 2).trace = 2 := by norm_num [Matrix.trace, Matrix.diag, Fin.sum_univ_two]
    have he : ∀ x ∈ ball T depth, (F (ρ x)).trace = ((1 : G →* CM 2) x).trace :=
      fun x hx => (ht x hx).trans h2.symm
    exact Or.inl (fun w hw => (propagate ρ 1 T F hm he w hw).trans h2)
  · exact Or.inr (propagate ρ ρ T F hm ht)

#print axioms word_rigidity


/-- One finite alphabet suffices. The two words and even the matrix
    assignment are allowed to change after each finite set of equations. -/
def WordTests (ρ : G →* CM 2) : Prop :=
  ∃ T : Finset G, ∀ E : Finset (G × G),
    ∃ (F : CM 2 → CM 2) (u a : List G), Matches ρ E F ∧ Uses T u ∧ Uses T a ∧
      (word ρ F u).trace = 2 ∧
      (word ρ F (u ++ a)).trace - (word ρ F a).trace = 1

theorem quotient_iff_word_tests (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔ WordTests ρ := by
  rw [quotient_iff_unit_pair h hi]
  constructor
  · rintro ⟨u,a,hu,ha⟩
    refine ⟨{u,a}, fun E => ⟨id,[u],[a], ⟨rfl, fun p _ => map_mul ρ _ _⟩, ?_, ?_, ?_, ?_⟩⟩
    · simp [Uses]
    · simp [Uses]
    · simpa [word] using hu
    · simpa [word, map_mul] using ha
  · rintro ⟨T,hw⟩
    obtain ⟨E,hE⟩ := word_rigidity h hi T
    obtain ⟨F,u,a,hf,hu,ha,ht,hd⟩ := hw E
    have hpair : Uses T (u ++ a) := by
      intro x hx
      rcases List.mem_append.mp hx with e | e
      · exact hu x e
      · exact ha x e
    rcases hE F hf with e | e
    · rw [e _ hpair, e _ ha, sub_self] at hd
      exact (zero_ne_one hd).elim
    · rw [e _ hpair, e _ ha, List.prod_append] at hd
      exact ⟨u.prod, a.prod, (e _ hu).symm.trans ht, hd⟩

#print axioms quotient_iff_word_tests


/-- A fixed candidate pair can instead be tested with arbitrarily small
    errors in its two trace equations. Multiplication on the finite test
    set remains exact. -/
theorem quotient_iff_near_tests (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔
    ∃ u a : G, ∀ (E : Finset (G × G)) (ε : ℝ), 0 < ε →
      ∃ F : CM 2 → CM 2, Matches ρ E F ∧
        ‖(F (ρ u)).trace - 2‖ < ε ∧
        ‖(F (ρ (u*a))).trace - (F (ρ a)).trace - 1‖ < ε := by
  rw [quotient_iff_unit_pair h hi]
  constructor
  · rintro ⟨u,a,hu,ha⟩
    refine ⟨u,a,fun E ε hε => ⟨id,⟨rfl,fun p _ => map_mul ρ _ _⟩, ?_, ?_⟩⟩
    · simpa [hu] using hε
    · simpa only [id_eq, ha, sub_self, norm_zero] using hε
  · rintro ⟨u,a,test⟩
    obtain ⟨E,hE⟩ := finite_rigidity h hi {u,a,u*a}
    have close (ε : ℝ) (hε : 0 < ε) :
        ‖(ρ u).trace - 2‖ < ε ∧ ‖(ρ (u*a)).trace - (ρ a).trace - 1‖ < ε := by
      obtain ⟨F,hf,ht,hd⟩ := test E (min ε 1) (lt_min hε one_pos)
      rcases hE F hf.1 hf.2 with e | e
      · have bad := lt_of_lt_of_le hd (min_le_right _ _)
        rw [e (u*a) (by simp), e a (by simp), sub_self, zero_sub, norm_neg, norm_one] at bad
        exact (lt_irrefl _ bad).elim
      · rw [e u (by simp)] at ht
        rw [e (u*a) (by simp), e a (by simp)] at hd
        exact ⟨lt_of_lt_of_le ht (min_le_left _ _), lt_of_lt_of_le hd (min_le_left _ _)⟩
    refine ⟨u,a, ?_, ?_⟩
    · by_contra hn
      exact lt_irrefl _ (close _ (norm_pos_iff.mpr (sub_ne_zero.mpr hn))).1
    · by_contra hn
      exact lt_irrefl _ (close _ (norm_pos_iff.mpr (sub_ne_zero.mpr hn))).2

#print axioms quotient_iff_near_tests


/-! ## Algebraic part of the trace-difference construction -/
namespace Difference

lemma det_sub_one (X : M) (hx : X.det = 1) : (X-1).det = 2 - X.trace := by
  simp [Matrix.det_fin_two, Matrix.trace, Matrix.diag, Fin.sum_univ_two] at hx ⊢
  linear_combination hx

lemma neg_square (X : M) (hx : X.det = 1) : (X-1)^2 = -(X-1).det • X := by
  rw [det_sub_one X hx]
  simp [Matrix.det_fin_two] at hx
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.trace, Matrix.diag, Fin.sum_univ_two, Matrix.mul_apply, pow_two] <;>
      first | ring1 | linear_combination -hx

/-- A prescribed trace-difference fiber admits a rational parametrized
    family with a freely chosen change of basis P. -/
def middle (d b t : ℚ) : M := !![b, t; -d / t, 0]

def witness (X P : M) (b t : ℚ) : M :=
  (X - 1)⁻¹ * (P * middle (X - 1).det b t * P⁻¹)

theorem witness_spec (X P : M) (hx : X.det = 1) (hne : X.trace ≠ 2)
    (hp : P.det ≠ 0) (b t : ℚ) (ht : t ≠ 0) :
    (witness X P b t).det = 1 ∧
    (X * witness X P b t).trace - (witness X P b t).trace = b := by
  have ha : (X-1).det ≠ 0 := by rw [det_sub_one X hx]; exact sub_ne_zero.mpr hne.symm
  have hb : (middle (X-1).det b t).det = (X-1).det := by
    simp [middle, Matrix.det_fin_two]
    field_simp
    ring
  have hp' := Matrix.nonsing_inv_mul P (isUnit_iff_ne_zero.mpr hp)
  have he : (X-1) * witness X P b t = P * middle (X-1).det b t * P⁻¹ := by
    unfold witness
    rw [← mul_assoc, Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr ha), one_mul]
  constructor
  · have hc := congrArg Matrix.det he
    rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_mul, hb] at hc
    have hu := congrArg Matrix.det hp'
    rw [Matrix.det_mul, Matrix.det_one] at hu
    apply mul_left_cancel₀ ha
    linear_combination hc + (X-1).det * hu
  · rw [← Matrix.trace_sub, ← sub_one_mul, he, Matrix.trace_mul_comm, ← mul_assoc,
      hp', one_mul]
    simp [middle, Matrix.trace, Matrix.diag, Fin.sum_univ_two]

#print axioms neg_square
#print axioms witness_spec

end Difference

/-! ## Finite detection of an actual nonidentity matrix of trace two

Perfectness eliminates nontrivial triangular assignments on the marked
generators, even when no partner word is supplied by an assignment. -/

set_option maxHeartbeats 600000 in
lemma commute_of_two (X Y : CM 2)
    (hx : X.trace = 2) (hy : Y.trace = 2)
    (hxx : (X*X).trace = 2) (hyy : (Y*Y).trace = 2)
    (hxy : (X*Y).trace = 2) : X*Y = Y*X := by
  simp only [Matrix.trace, Matrix.diag, Fin.sum_univ_two, Matrix.mul_apply] at hx hy hxx hyy hxy
  have ex : X 1 1 = 2 - X 0 0 := by linear_combination hx
  have ey : Y 1 1 = 2 - Y 0 0 := by linear_combination hy
  rw [ex] at hxx hxy
  rw [ey] at hyy hxy
  have f : (X 0 0-1)^2 + X 0 1 * X 1 0 = 0 := by linear_combination (1/2:ℂ)*hxx
  have g : (Y 0 0-1)^2 + Y 0 1 * Y 1 0 = 0 := by linear_combination (1/2:ℂ)*hyy
  have k : 2*(X 0 0-1)*(Y 0 0-1) + X 0 1 * Y 1 0 + X 1 0 * Y 0 1 = 0 := by
    linear_combination hxy
  have d : X 0 1 * Y 1 0 - X 1 0 * Y 0 1 = 0 := by
    apply sq_eq_zero_iff.mp
    linear_combination (X 0 1 * Y 1 0 + X 1 0 * Y 0 1 - 2*(X 0 0-1)*(Y 0 0-1))*k +
      4*(Y 0 0-1)^2*f - 4*X 0 1*X 1 0*g
  have a : (X 0 0-1)*Y 0 1 - (Y 0 0-1)*X 0 1 = 0 := by
    apply sq_eq_zero_iff.mp
    linear_combination (Y 0 1)^2*f + (X 0 1)^2*g - X 0 1*Y 0 1*k
  have b : (X 0 0-1)*Y 1 0 - (Y 0 0-1)*X 1 0 = 0 := by
    apply sq_eq_zero_iff.mp
    linear_combination (Y 1 0)^2*f + (X 1 0)^2*g - X 1 0*Y 1 0*k
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two, ex, ey]
  · linear_combination d
  · linear_combination 2*a
  · linear_combination -2*b
  · linear_combination -d

open Filter

lemma eventually_trivial [Group.IsPerfect G] {ι : Type*} (l : Filter ι) (f : ι → G → CM 2)
    (one : ∀ᶠ i in l, f i 1 = 1)
    (mul : ∀ x y, ∀ᶠ i in l, f i (x*y) = f i x * f i y)
    (tr₂ : ∀ x, ∀ᶠ i in l, (f i x).trace = 2) (g : G) :
    ∀ᶠ i in l, f i g = 1 := by
  let N : Subgroup G := {
    carrier := {x | ∀ᶠ i in l, f i x = 1}
    one_mem' := one
    mul_mem' := by
      intro x y hx hy
      change ∀ᶠ i in l, f i x = 1 at hx
      change ∀ᶠ i in l, f i y = 1 at hy
      change ∀ᶠ i in l, f i (x*y) = 1
      filter_upwards [mul x y, hx, hy] with i hm ex ey
      rw [hm, ex, ey, one_mul]
    inv_mem' := by
      intro x hx
      change ∀ᶠ i in l, f i x = 1 at hx
      change ∀ᶠ i in l, f i x⁻¹ = 1
      filter_upwards [mul x x⁻¹, hx, one] with i hm ex eo
      rwa [mul_inv_cancel, eo, ex, one_mul, eq_comm] at hm }
  apply whole_of_commutators N _ g
  intro x y
  change ∀ᶠ i in l, f i (x*y*x⁻¹*y⁻¹) = 1
  filter_upwards [mul (x*y) (x⁻¹*y⁻¹), mul (y*x) (x⁻¹*y⁻¹),
    mul x y, mul y x, mul x x, mul y y, tr₂ x, tr₂ y,
    tr₂ (x*x), tr₂ (y*y), tr₂ (x*y), one] with i e e' a b c d s t u v w h
  rw [c] at u
  rw [d] at v
  rw [a] at w
  have eq := commute_of_two _ _ s t u v w
  rw [mul_assoc (x*y), e, a, eq, ← b, ← e', mul_assoc y x, ← mul_assoc x, mul_inv_cancel,
    one_mul, mul_inv_cancel, h]

lemma finite_perfect [Group.IsPerfect G] (ρ : G →* CM 2) (g : G) :
    ∃ E : Finset (G × G), ∀ F, Matches ρ E F →
    (∀ p ∈ E, (F (ρ p.1)).trace = 2) → F (ρ g) = 1 := by
  by_contra! bad
  choose F hm ht hn using bad
  let f (E : Finset (G × G)) (x : G) := F E (ρ x)
  have one : ∀ᶠ E in atTop, f E 1 = 1 := Eventually.of_forall (fun E => by
    simp only [f, map_one, (hm E).1])
  have mul (x y : G) : ∀ᶠ E in atTop, f E (x*y) = f E x * f E y := by
    filter_upwards [eventually_ge_atTop ({(x,y)} : Finset (G × G))] with E he
    exact (hm E).2 (x,y) (he (Finset.mem_singleton_self _))
  have tr₂ (x : G) : ∀ᶠ E in atTop, (f E x).trace = 2 := by
    filter_upwards [eventually_ge_atTop ({(x,x)} : Finset (G × G))] with E he
    exact ht E (x,x) (he (Finset.mem_singleton_self _))
  obtain ⟨E,he⟩ := (eventually_trivial atTop f one mul tr₂ g).exists
  exact hn E he

#print axioms finite_perfect

/-- No trace-two branch with a nonidentity letter. -/
theorem faithful_traces (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (T : Finset G) :
    ∃ E : Finset (G × G), ∀ F, Matches ρ E F →
      (∀ x ∈ T, F (ρ x) = 1) ∨
      (∀ w, Uses T w → (word ρ F w).trace = (ρ w.prod).trace) := by
  let _ : Group.IsPerfect G := perfect h
  choose s hs using finite_perfect ρ
  let A := T.biUnion s
  let B := T ∪ A.image Prod.fst
  obtain ⟨D,hD⟩ := word_rigidity h hi B
  refine ⟨A ∪ D, ?_⟩
  intro F hf
  rcases hD F ⟨hf.1,fun p hp => hf.2 p (Finset.mem_union_right _ hp)⟩ with e | e
  · left
    intro x hx
    have sub : s x ⊆ A := fun p hp => Finset.mem_biUnion.mpr ⟨x,hx,hp⟩
    apply hs x F ⟨hf.1,fun p hp => hf.2 p (Finset.mem_union_left _ (sub hp))⟩
    intro p hp
    have hb : p.1 ∈ B := Finset.mem_union_right _ (Finset.mem_image_of_mem _ (sub hp))
    simpa [word] using e [p.1] (by simpa [Uses] using hb)
  · exact Or.inr (fun w hw => e w (fun a ha => Finset.mem_union_left _ (hw a ha)))

#print axioms faithful_traces

/-- Perfectness and irreducibility produce three test letters for the
    traceless part of the matrix algebra. -/
lemma trace_triple (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    ∃ x y z : G, (ρ (x*y*z)).trace ≠ (ρ (y*x*z)).trace := by
  let _ : Group.IsPerfect G := perfect h
  by_contra! no
  let N : Subgroup G := {
    carrier := {x | ∀ z, (ρ (x*z)).trace = (ρ z).trace}
    one_mem' := by
      intro z
      rw [one_mul]
    mul_mem' := by
      intro x y hx hy z
      change ∀ z, (ρ (x*z)).trace = (ρ z).trace at hx
      change ∀ z, (ρ (y*z)).trace = (ρ z).trace at hy
      rw [mul_assoc, hx, hy]
    inv_mem' := by
      intro x hx z
      simpa only [mul_inv_cancel_left] using (hx (x⁻¹*z)).symm }
  have all (g : G) : g ∈ N := by
    apply whole_of_commutators N _ g
    intro x y z
    rw [mul_assoc (x*y*x⁻¹), mul_assoc (x*y), no x y, mul_assoc y x,
      mul_inv_cancel_left, mul_inv_cancel_left]
  apply trace_not_constant h hi
  intro g
  have e := (show ∀ z, (ρ (g*z)).trace = (ρ z).trace from all g) 1
  rw [mul_one, map_one] at e
  exact e.trans (by norm_num [Matrix.trace, Matrix.diag, Fin.sum_univ_two])

/- The difference of the two triple traces is a three-by-three determinant.
    Apply its cofactors to the linear equations for U - I. -/
set_option maxHeartbeats 1200000 in
lemma detect_one (U X Y Z : CM 2) (h : (X*Y*Z).trace ≠ (Y*X*Z).trace)
    (hu : U.trace = 2)
    (hx : (U*X).trace = X.trace) (hy : (U*Y).trace = Y.trace)
    (hz : (U*Z).trace = Z.trace) : U = 1 := by
  simp only [Matrix.trace, Matrix.diag, Fin.sum_univ_two, Matrix.mul_apply] at h hu hx hy hz
  have eq : U 1 1 = 2 - U 0 0 := by linear_combination hu
  rw [eq] at hx hy hz
  have dn := sub_ne_zero.mpr h
  have e₀ : U 0 0 - 1 = 0 := by
    apply mul_right_cancel₀ dn
    linear_combination (Y 0 1*Z 1 0-Y 1 0*Z 0 1)*hx +
      (Z 0 1*X 1 0-Z 1 0*X 0 1)*hy +
      (X 0 1*Y 1 0-X 1 0*Y 0 1)*hz
  have e₁ : U 0 1 = 0 := by
    apply mul_right_cancel₀ dn
    linear_combination ((Y 0 0-Y 1 1)*Z 0 1-(Z 0 0-Z 1 1)*Y 0 1)*hx +
      ((Z 0 0-Z 1 1)*X 0 1-(X 0 0-X 1 1)*Z 0 1)*hy +
      ((X 0 0-X 1 1)*Y 0 1-(Y 0 0-Y 1 1)*X 0 1)*hz
  have e₂ : U 1 0 = 0 := by
    apply mul_right_cancel₀ dn
    linear_combination (Y 1 0*(Z 0 0-Z 1 1)-Z 1 0*(Y 0 0-Y 1 1))*hx +
      (Z 1 0*(X 0 0-X 1 1)-X 1 0*(Z 0 0-Z 1 1))*hy +
      (X 1 0*(Y 0 0-Y 1 1)-Y 1 0*(X 0 0-X 1 1))*hz
  ext i j
  fin_cases i <;> fin_cases j <;> norm_num [eq, sub_eq_zero.mp e₀, e₁, e₂]

#print axioms trace_triple
#print axioms detect_one

theorem unipotent_transfer (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (T : Finset G) :
    ∃ E : Finset (G × G), ∀ F, Matches ρ E F → ∀ w, Uses T w →
      word ρ F w ≠ 1 → (word ρ F w).trace = 2 →
      ρ w.prod ≠ 1 ∧ (ρ w.prod).trace = 2 := by
  obtain ⟨x,y,z,hxyz⟩ := trace_triple h hi
  let A := T ∪ {x,y,z}
  have ax : x ∈ A := by simp [A]
  have ay : y ∈ A := by simp [A]
  have az : z ∈ A := by simp [A]
  obtain ⟨E,hE⟩ := faithful_traces h hi A
  refine ⟨E, ?_⟩
  intro F hf w hw hn ht
  have hw' : Uses A w := fun a ha => Finset.mem_union_left _ (hw a ha)
  rcases hE F hf with e | e
  · exfalso
    apply hn
    change (w.map (fun a => F (ρ a))).prod = 1
    apply List.prod_eq_one
    intro M hM
    obtain ⟨g,hg,rfl⟩ := List.mem_map.mp hM
    exact e g (hw' g hg)
  · refine ⟨?_, (e w hw').symm.trans ht⟩
    intro eq
    have test (a : G) (ha : a ∈ A) :
        (word ρ F w * F (ρ a)).trace = (F (ρ a)).trace := by
      have ha' : Uses A [a] := by simpa [Uses] using ha
      have ha'' : Uses A (w ++ [a]) := by
        intro g hg
        rcases List.mem_append.mp hg with m | m
        · exact hw' g m
        · exact ha' g m
      have p := e _ ha''
      rw [List.prod_append, map_mul, eq, one_mul, ← e _ ha'] at p
      simpa [word] using p
    have t₁ := e [x,y,z] (by simp [Uses, ax, ay, az])
    have t₂ := e [y,x,z] (by simp [Uses, ax, ay, az])
    simp only [word, List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one,
      ← mul_assoc] at t₁ t₂
    apply hn
    apply detect_one _ _ _ _ _ ht (test x ax) (test y ay) (test z az)
    rw [t₁,t₂]
    exact hxyz

/-- No auxiliary trace constraint or partner is imposed in the finite models.
    The word is chosen *after* the finite set of multiplication relations. -/
theorem unipotent_iff_finite_tests (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    (∃ g : G, ρ g ≠ 1 ∧ (ρ g).trace = 2) ↔
    ∃ T : Finset G, ∀ E : Finset (G × G),
      ∃ (F : CM 2 → CM 2) (w : List G), Matches ρ E F ∧ Uses T w ∧
        word ρ F w ≠ 1 ∧ (word ρ F w).trace = 2 := by
  constructor
  · rintro ⟨g,hg,ht⟩
    refine ⟨{g},fun E => ⟨id,[g],⟨rfl,fun _ _ => map_mul ρ _ _⟩,?_,?_,?_⟩⟩
    · simp [Uses]
    · simpa [word] using hg
    · simpa [word] using ht
  · rintro ⟨T,test⟩
    obtain ⟨E,hE⟩ := unipotent_transfer h hi T
    obtain ⟨F,w,hf,hw,hn,ht⟩ := test E
    exact ⟨w.prod, hE F hf w hw hn ht⟩

#print axioms unipotent_transfer
#print axioms unipotent_iff_finite_tests

end
end Springer.Rigidity
