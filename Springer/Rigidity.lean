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
    fin_cases i <;> fin_cases j <;>
      first | ring | linear_combination parallel g | linear_combination -parallel g
  let χ : G →* ℂ := {
    toFun := c
    map_one' := by simp [c, w, hi]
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
  fin_cases i
  · linear_combination v 0 * hd + (1 - σ x 1 1) * e₀ + σ x 0 1 * e₁
  · linear_combination v 1 * hd + (1 - σ x 0 0) * e₁ + σ x 1 0 * e₀

theorem trace_choice (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (σ : G →* CM 2) : (∀ x, (σ x).trace = 2) ∨ ∀ x, (σ x).trace = (ρ x).trace := by
  by_cases hs : Irred σ
  · exact Or.inr ((h 2 (by decide)).2 ρ σ hi hs).trace_eq
  · exact Or.inl (reducible_trace h σ hs)

open Cardinal MvPolynomial

/-- A proper ideal in this polynomial ring admits a complex specialization.
    Its action on the coefficient field need only fix rational numbers. -/
theorem specialize {ι : Type} (hi : #ι ≤ #ℂ) (I : Ideal (MvPolynomial ι ℂ))
    (hne : I ≠ ⊤) :
    ∃ f : MvPolynomial ι ℂ →+* ℂ, I ≤ RingHom.ker f := by
  obtain ⟨J, hJ, hIJ⟩ := Ideal.exists_le_maximal I hne
  let R := MvPolynomial ι ℂ
  let K := R ⧸ J
  letI : Field K := Ideal.Quotient.field J
  let L := AlgebraicClosure K
  let φ : R →+* L := (algebraMap K L).comp (Ideal.Quotient.mk J)
  let ιC : ℂ →+* L := φ.comp C
  letI : CharZero L := CharZero.of_injective_ringHom ιC ιC.injective
  have un : ℵ₀ < #ℂ := Cardinal.aleph0_lt_mk ℂ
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

end
end Springer.Rigidity
