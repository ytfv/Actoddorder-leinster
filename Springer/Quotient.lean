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

/-! ## Detecting surjectivity from a two-dimensional character

If a rational representation has the same trace on every group element as
a surjective rational representation, it is itself surjective. We give an
elementary proof over ℚ, without requiring a conjugation theorem. -/

abbrev M := Matrix (Fin 2) (Fin 2) ℚ

def L : S := ⟨!![1, 0; 1, 1], by simp [Matrix.det_fin_two]⟩

lemma trace_separates (X Y : M) (h : ∀ s : S, (X * s.val).trace = (Y * s.val).trace) :
    X = Y := by
  have hi := h 1
  have hu := h (U 1)
  have hl := h L
  have hb := h (U 1 * L)
  change (X * ((U 1).val * L.val)).trace = (Y * ((U 1).val * L.val)).trace at hb
  change (X * (1 : M)).trace = (Y * (1 : M)).trace at hi
  simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two, U, L] at hi hu hl hb
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> linarith

/-- Send the basis I, U(1), L, U(1)L to I, A, B, AB respectively. -/
def transport (A B : S) : M →ₗ[ℚ] M where
  toFun X := (X 0 0 - X 0 1 - X 1 0) • (1 : M) +
    (X 0 1 - X 0 0 + X 1 1) • A.val +
    (X 1 0 - X 0 0 + X 1 1) • B.val +
    (X 0 0 - X 1 1) • (A * B).val
  map_add' X Y := by
    ext i j
    simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    ring
  map_smul' t X := by
    ext i j
    simp only [RingHom.id_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    ring

lemma transport_id (X : M) : transport (U 1) L X = X := by
  have hh : (U 1 * L).val = (U 1).val * L.val := rfl
  have hb : (U 1 * L).val = !![(2 : ℚ), 1; 1, 1] := by
    rw [hh]
    ext i j
    fin_cases i <;> fin_cases j <;>
      norm_num [Matrix.mul_apply, Fin.sum_univ_two, U, L]
  change (X 0 0 - X 0 1 - X 1 0) • (1 : M) +
    (X 0 1 - X 0 0 + X 1 1) • (U 1).val +
    (X 1 0 - X 0 0 + X 1 1) • L.val +
    (X 0 0 - X 1 1) • (U 1 * L).val = X
  rw [hb]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [U, L] <;> ring

lemma transport_trace (A B : S) (X Y : M) :
    (transport A B X * Y).trace =
      (X 0 0 - X 0 1 - X 1 0) * Y.trace +
      (X 0 1 - X 0 0 + X 1 1) * (A.val * Y).trace +
      (X 1 0 - X 0 0 + X 1 1) * (B.val * Y).trace +
      (X 0 0 - X 1 1) * ((A * B).val * Y).trace := by
  simp [transport, add_mul, Matrix.trace_add, Matrix.trace_smul]

lemma trace_determinant (X : M) :
    2 * X.det = X.trace ^ 2 - (X * X).trace := by
  simp [Matrix.det_fin_two, Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two]
  ring

/-- Equal rational characters transfer surjectivity, even if the representations
    were originally identified only over the complex numbers. -/
theorem surjective_of_trace (φ ρ : G →* S) (hs : Function.Surjective φ)
    (ht : ∀ g : G, (ρ g).val.trace = (φ g).val.trace) : Function.Surjective ρ := by
  obtain ⟨u, hu⟩ := hs (U 1)
  obtain ⟨l, hl⟩ := hs L
  let F := transport (ρ u) (ρ l)
  have hp (a b : G) :
      ((ρ a).val * (ρ b).val).trace = ((φ a).val * (φ b).val).trace := by
    simpa only [map_mul, Matrix.SpecialLinearGroup.coe_mul] using ht (a * b)
  have hp' (g : G) :
      ((ρ u * ρ l).val * (ρ g).val).trace = ((U 1 * L).val * (φ g).val).trace := by
    simpa only [map_mul, hu, hl] using hp (u * l) g
  have hform (X : M) (g : G) :
      (F X * (ρ g).val).trace = (X * (φ g).val).trace := by
    have aux := transport_trace (U 1) L X (φ g).val
    rw [transport_id] at aux
    dsimp only [F]
    rw [transport_trace, ht, hp, hp, hu, hl, hp']
    exact aux.symm
  have hsep (X Y : M) (h : ∀ g : G, (X * (φ g).val).trace = (Y * (φ g).val).trace) :
      X = Y := by
    apply trace_separates
    intro s
    obtain ⟨g, rfl⟩ := hs s
    exact h g
  have hinj : Function.Injective F := by
    intro X Y h
    apply hsep
    intro g
    rw [← hform, ← hform, h]
  have hsurj : Function.Surjective F :=
    LinearMap.surjective_of_injective hinj
  have hF (g : G) : F (φ g).val = (ρ g).val := by
    obtain ⟨X, hX⟩ := hsurj (ρ g).val
    have hx : X = (φ g).val := by
      apply hsep
      intro a
      rw [← hform, hX, hp]
    rw [← hx, hX]
  have trF (X : M) : (F X).trace = X.trace := by
    simpa using hform X 1
  have trFF (X : M) : (F X * F X).trace = (X * X).trace := by
    have aux := transport_trace (U 1) L X X
    rw [transport_id] at aux
    have haux (g : G) : ((ρ g).val * F X).trace = ((φ g).val * X).trace := by
      rw [Matrix.trace_mul_comm, hform, Matrix.trace_mul_comm]
    have hab := haux (u * l)
    rw [map_mul, map_mul, hu, hl] at hab
    change (transport (ρ u) (ρ l) X * F X).trace = _
    rw [transport_trace, trF, haux, haux, hu, hl, hab]
    exact aux.symm
  intro x
  obtain ⟨Y, hY⟩ := hsurj x.val
  have hd : Y.det = 1 := by
    have hz := trace_determinant (F Y)
    rw [trF, trFF, hY, x.property] at hz
    linarith [trace_determinant Y]
  obtain ⟨g, hg⟩ := hs (⟨Y, hd⟩ : S)
  refine ⟨g, Subtype.ext ?_⟩
  rw [← hF, hg]
  exact hY

/-- This is the rational character consequence of uniqueness which is used
    here. Deriving the rational representation is a separate step. -/
theorem quotient_iff_surjective (ρ : G →* S)
    (rigid : ∀ φ : G →* S, Function.Surjective φ →
      ∀ g : G, (ρ g).val.trace = (φ g).val.trace) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔
      Function.Surjective ρ := by
  constructor
  · rintro ⟨N, hN, ⟨e⟩⟩
    let φ := e.toMonoidHom.comp (QuotientGroup.mk' N)
    have hs : Function.Surjective φ :=
      e.surjective.comp (QuotientGroup.mk'_surjective N)
    exact surjective_of_trace φ ρ hs (rigid φ hs)
  · intro hs
    exact ⟨ρ.ker, inferInstance, ⟨QuotientGroup.quotientKerEquivOfSurjective ρ hs⟩⟩

#print axioms quotient_iff_surjective

/-- A trace-two element other than the identity is necessary for *any*
    such quotient when the degree-two character is unique. -/
theorem trace_two_necessary (ρ : G →* S)
    (rigid : ∀ φ : G →* S, Function.Surjective φ →
      ∀ g : G, (ρ g).val.trace = (φ g).val.trace)
    (hq : ∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) :
    ∃ g : G, ρ g ≠ 1 ∧ (ρ g).val.trace = 2 := by
  obtain ⟨g, hg⟩ := (quotient_iff_surjective ρ rigid).mp hq (U 1)
  refine ⟨g, ?_, ?_⟩
  · rw [hg]
    intro h
    have he := congrArg (fun X : S => X.val 0 1) h
    change (1 : ℚ) = 0 at he
    exact one_ne_zero he
  · rw [hg]
    norm_num [Matrix.trace, Matrix.diag, Fin.sum_univ_two, U]

#print axioms trace_two_necessary
end Springer
