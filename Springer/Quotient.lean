import Mathlib

/-!
# The last generation step in Kourovka 19.79

Given a rational two-dimensional representation, we give an exact criterion
for surjectivity. No classification or analytic theorem is assumed here.
The existence of the required translations is a separate question.
-/

namespace Springer
open Matrix
abbrev S := Matrix.SpecialLinearGroup (Fin 2) ℚ

def U (x : ℚ) : S := ⟨!![1, x; 0, 1], by simp [Matrix.det_fin_two]⟩

lemma determinant (g : S) :
    g 0 0 * g 1 1 - g 0 1 * g 1 0 = 1 := by
  simpa only [Matrix.det_fin_two] using g.property

lemma same_three (g h : S)
    (ha : g 0 0 = h 0 0) (hc : g 1 0 = h 1 0) (hd : g 1 1 = h 1 1)
    (hne : h 1 0 ≠ 0) : g = h := by
  have e := determinant g
  rw [ha, hc, hd] at e
  have hb : g 0 1 = h 0 1 := by
    apply mul_right_cancel₀ hne
    linarith [determinant h]
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j
  · exact ha
  · exact hb
  · exact hc
  · exact hd

lemma coord (a b : S) (i j : Fin 2) :
    (a * b) i j = a i 0 * b 0 j + a i 1 * b 1 j := by
  change ((a.val * b.val) i j) = _
  simp only [Matrix.mul_apply, Fin.sum_univ_two]

lemma sandwich (g : S) (s t : ℚ) :
    (U s * g * U t) 0 0 = g 0 0 + s * g 1 0 ∧
    (U s * g * U t) 1 0 = g 1 0 ∧
    (U s * g * U t) 1 1 = g 1 1 + g 1 0 * t := by
  simp only [coord]
  simp [U, add_comm]

lemma bridge (g : S) (t : ℚ) :
    (g * U t * g) 1 0 =
      g 1 0 * g 0 0 + (g 1 0 * t + g 1 1) * g 1 0 := by
  simp only [coord]
  simp [U]

/-- A nonzero lower-left entry can be prescribed with just two copies of g.
    Left and right translations then prescribe both diagonal entries. -/
theorem open_cell (H : Subgroup S) (hU : ∀ x : ℚ, U x ∈ H)
    (g : S) (hg : g ∈ H) (hc : g 1 0 ≠ 0) (x : S) (hx : x 1 0 ≠ 0) :
    x ∈ H := by
  let t := (x 1 0 - g 1 0 * g 0 0 - g 1 1 * g 1 0) / (g 1 0)^2
  let b := g * U t * g
  have hb : b ∈ H := H.mul_mem (H.mul_mem hg (hU t)) hg
  have he : b 1 0 = x 1 0 := by
    dsimp only [b]
    rw [bridge]
    dsimp only [t]
    field_simp
    ring
  let s := (x 0 0 - b 0 0) / x 1 0
  let r := (x 1 1 - b 1 1) / x 1 0
  obtain ⟨ha, hc', hd⟩ := sandwich b s r
  have h : U s * b * U r = x := by
    apply same_three _ _ _ _ _ hx
    · rw [ha, he]
      dsimp only [s]
      field_simp
      ring
    · exact hc'.trans he
    · rw [hd, he]
      dsimp only [r]
      field_simp
      ring
  rw [← h]
  exact H.mul_mem (H.mul_mem (hU s) hb) (hU r)

theorem generate (H : Subgroup S) (hU : ∀ x : ℚ, U x ∈ H)
    (g : S) (hg : g ∈ H) (hc : g 1 0 ≠ 0) : H = ⊤ := by
  apply top_unique
  intro x _
  by_cases h : x 1 0 = 0
  · have ha : x 0 0 ≠ 0 := by
      intro hz
      have hdet := determinant x
      simp [h, hz] at hdet
    have hcx : (g * x) 1 0 ≠ 0 := by
      simp [Matrix.SpecialLinearGroup.coe_mul, Matrix.mul_apply,
        Fin.sum_univ_two, h, hc, ha]
    have hmem := H.mul_mem (H.inv_mem hg) (open_cell H hU g hg hc (g * x) hcx)
    simpa only [inv_mul_cancel_left] using hmem
  · exact open_cell H hU g hg hc x h

variable {G : Type*} [Group G]

theorem quotient_of_translations (ρ : G →* S)
    (hU : ∀ x : ℚ, U x ∈ ρ.range)
    (g : G) (hc : ρ g 1 0 ≠ 0) :
    Nonempty (G ⧸ ρ.ker ≃* S) := by
  have ht := generate ρ.range hU (ρ g) ⟨g, rfl⟩ hc
  have hs : Function.Surjective ρ := MonoidHom.range_eq_top.mp ht
  exact ⟨QuotientGroup.quotientKerEquivOfSurjective ρ hs⟩

#print axioms quotient_of_translations
end Springer
