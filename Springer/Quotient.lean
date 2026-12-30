import Mathlib

/-!
# Kourovka 19.79 — rational characters, descent and the quotient criterion

Starting with the original hypothesis in matrix form, we reduce the quotient
question to two trace equations on a single pair of group elements in
`quotient_iff_unit_pair`. Existence of that pair remains open. Alternative
criteria include `quotient_iff_all_roots` in the image and the finite
height bounds in `quotient_iff_small_power`. We also prove an overlap estimate for cosets of
subgroups without nonidentity unipotents and derive perfectness and an
infinite family of distinct traces using a 2-adic argument. Eigenvalue interpolation
then excludes all nontrivial finite images. Finally `difference_span`
proves additive generation over the integers for each fixed nonidentity
image element. The single-element trace equations remain unresolved.
`quotient_iff_commutator` restates them as one commutator of trace three
with an element of trace two.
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

namespace Springer

/-! ## The representation hypothesis

Work in bases. The orbit of every nonzero column spans the space exactly
when no nonzero row annihilates it. This is the matrix-coefficient form of
irreducibility, valid in every positive finite dimension. A monoid map from
a group automatically takes values in invertible matrices. -/

open Matrix
noncomputable section

abbrev CM (n : ℕ) := Matrix (Fin n) (Fin n) ℂ

variable {G : Type*} [Group G] {n : ℕ}

def Irred (ρ : G →* CM n) : Prop :=
  ∀ v b : Fin n → ℂ, v ≠ 0 → b ≠ 0 →
    ∃ g : G, (∑ i, b i * ∑ j, ρ g i j * v j) ≠ 0

def Equivalent (ρ σ : G →* CM n) : Prop :=
  ∃ P Q : CM n, P * Q = 1 ∧ Q * P = 1 ∧ ∀ g, σ g = P * ρ g * Q

def SpringerProperty (G : Type*) [Group G] : Prop :=
  ∀ n : ℕ, 0 < n →
    (∃ ρ : G →* CM n, Irred ρ) ∧
    ∀ ρ σ : G →* CM n, Irred ρ → Irred σ → Equivalent ρ σ

lemma Equivalent.trace_eq {ρ σ : G →* CM n} (h : Equivalent ρ σ) (g : G) :
    (σ g).trace = (ρ g).trace := by
  obtain ⟨P, Q, _, hQ, he⟩ := h
  rw [he, Matrix.trace_mul_comm, ← mul_assoc, hQ, one_mul]

lemma dim_one (ρ : G →* CM 1) : Irred ρ := by
  intro v b hv hb
  have h₁ : v 0 ≠ 0 := fun h => hv (by funext i; fin_cases i; exact h)
  have h₂ : b 0 ≠ 0 := fun h => hb (by funext i; fin_cases i; exact h)
  exact ⟨1, by simp [h₁, h₂]⟩

theorem det_one (h : SpringerProperty G) (ρ : G →* CM n) (g : G) :
    (ρ g).det = 1 := by
  let δ : G →* CM 1 :=
    { toFun := fun a => Matrix.of (fun _ _ => (ρ a).det)
      map_one' := by
        ext i j
        fin_cases i
        fin_cases j
        simp
      map_mul' := by
        intro a b
        ext i j
        simp [Matrix.mul_apply, Matrix.det_mul] }
  have e := ((h 1 (by decide)).2 1 δ (dim_one _) (dim_one _)).trace_eq g
  simp [Matrix.trace, Matrix.diag] at e
  exact e

def twist (ρ : G →* CM n) (e : ℂ ≃+* ℂ) : G →* CM n where
  toFun g := Matrix.of (fun i j => e (ρ g i j))
  map_one' := by
    ext i j
    simp [Matrix.one_apply]
  map_mul' a b := by
    ext i j
    simp [Matrix.mul_apply, map_sum]

@[simp] lemma twist_entry (ρ : G →* CM n) (e : ℂ ≃+* ℂ) (g : G) (i j : Fin n) :
    twist ρ e g i j = e (ρ g i j) := rfl

lemma Irred.twist_irred {ρ : G →* CM n} (h : Irred ρ) (e : ℂ ≃+* ℂ) :
    Irred (twist ρ e) := by
  intro v b hv hb
  have nz (x : Fin n → ℂ) (hx : x ≠ 0) : (fun i => e.symm (x i)) ≠ 0 := by
    intro hz
    apply hx
    funext i
    simpa using congrArg e (congrFun hz i)
  obtain ⟨g, hg⟩ := h _ _ (nz v hv) (nz b hb)
  refine ⟨g, ?_⟩
  have hne := e.injective.ne hg
  simpa [map_sum] using hne

theorem trace_fixed (h : SpringerProperty G) {ρ : G →* CM n}
    (hi : Irred ρ) (hn : 0 < n) (g : G) (e : ℂ ≃+* ℂ) :
    e (ρ g).trace = (ρ g).trace := by
  have eq := ((h n hn).2 ρ _ hi (hi.twist_irred e)).trace_eq g
  simpa [Matrix.trace, Matrix.diag, map_sum] using eq

section FixedField
open MvPolynomial

/-- Extend polynomial automorphisms along a transcendence basis. -/
lemma fixed_eval {F : Type} [Field F] [Algebra F ℂ]
    {ι : Type} {v : ι → ℂ} (hv : IsTranscendenceBasis F v)
    (p : MvPolynomial ι F)
    (hp : ∀ e : ℂ ≃+* ℂ, e (aeval v p) = aeval v p)
    (f : MvPolynomial ι F ≃+* MvPolynomial ι F) :
    aeval v (f p) = aeval v p := by
  let := IsAlgClosed.isAlgClosure_of_transcendence_basis v hv
  let a := hv.1.aevalEquiv.toRingEquiv
  let b := a.symm.trans (f.trans a)
  have ht := IsAlgClosure.equivOfEquiv_algebraMap ℂ ℂ b (a p)
  have he : b (a p) = a (f p) := by simp [b]
  rw [he] at ht
  exact ht.symm.trans (hp _)

theorem fixed_is_algebraic (z : ℂ) (hz : ∀ e : ℂ ≃+* ℂ, e z = z) :
    IsAlgebraic ℚ z := by
  by_contra ht
  have hs : AlgebraicIndepOn ℚ id ({z} : Set ℂ) := by
    apply (algebraicIndependent_singleton_iff
      (ι := ↥({z} : Set ℂ)) ⟨z, Set.mem_singleton z⟩).2
    exact ht
  obtain ⟨s, hzs, h⟩ := exists_isTranscendenceBasis_superset hs
  let i : s := ⟨z, hzs (Set.mem_singleton z)⟩
  let f : MvPolynomial s ℚ ≃ₐ[ℚ] MvPolynomial s ℚ :=
    AlgEquiv.ofAlgHom (aeval (fun j => X j + 1))
      (aeval (fun j => X j - 1)) (by ext; simp) (by ext; simp)
  have he := fixed_eval h (X i) (by simpa [i] using hz) f.toRingEquiv
  have hf : f (X i) = X i + 1 := by
    change aeval (fun j : s => (X j + 1 : MvPolynomial s ℚ)) (X i : MvPolynomial s ℚ) = _
    simp
  change aeval _ (f (X i)) = _ at he
  simp [hf] at he

/-- The fixed field of the abstract field automorphisms of ℂ is ℚ. -/
theorem fixed_is_rational (z : ℂ) (hz : ∀ e : ℂ ≃+* ℂ, e z = z) :
    ∃ q : ℚ, (q : ℂ) = z := by
  let K := algebraicClosure ℚ ℂ
  let y : K := ⟨z, mem_algebraicClosure_iff.mpr (fixed_is_algebraic z hz)⟩
  obtain ⟨s, hs⟩ := exists_isTranscendenceBasis K ℂ
  have hy : y ∈ Set.range (algebraMap ℚ K) := by
    apply (InfiniteGalois.mem_range_algebraMap_iff_fixed (k := ℚ) y).2
    intro σ
    have h₀ : ∀ e : ℂ ≃+* ℂ, e (aeval (fun i : s => (i : ℂ)) (C y)) =
        aeval (fun i : s => (i : ℂ)) (C y) := by
      rw [aeval_C]
      exact hz
    have he := fixed_eval hs (C y) h₀ (mapAlgEquiv s σ).toRingEquiv
    change aeval _ (mapAlgEquiv s σ (C y)) = _ at he
    apply (algebraMap K ℂ).injective
    simpa using he
  obtain ⟨q, hq⟩ := hy
  refine ⟨q, ?_⟩
  have he := congrArg (algebraMap K ℂ) hq
  rw [← IsScalarTower.algebraMap_apply ℚ K ℂ] at he
  simpa [y] using he

end FixedField

theorem rational_trace (h : SpringerProperty G) {ρ : G →* CM n}
    (hi : Irred ρ) (hn : 0 < n) (g : G) :
    ∃ q : ℚ, (q : ℂ) = (ρ g).trace :=
  fixed_is_rational _ (trace_fixed h hi hn g)

#print axioms rational_trace
#print axioms det_one

end
end Springer

namespace Springer
open Matrix
noncomputable section
variable {G : Type*} [Group G]

/-- Extend scalars on a rational two-dimensional representation. -/
def complexify (φ : G →* S) : G →* CM 2 where
  toFun g := Matrix.of (fun i j => (φ g i j : ℂ))
  map_one' := by
    ext i j
    by_cases h : i = j <;> simp [Matrix.one_apply, h]
  map_mul' a b := by
    ext i j
    simp only [map_mul, coord, Matrix.mul_apply, Fin.sum_univ_two, Matrix.of_apply,
      Rat.cast_add, Rat.cast_mul]

@[simp] lemma complexify_entry (φ : G →* S) (g : G) (i j : Fin 2) :
    complexify φ g i j = (φ g i j : ℂ) := rfl

lemma complexify_trace (φ : G →* S) (g : G) :
    (complexify φ g).trace = ((φ g).val.trace : ℂ) := by
  simp [Matrix.trace, Matrix.diag, Fin.sum_univ_two]

lemma complexify_irred (φ : G →* S) (hs : Function.Surjective φ) :
    Irred (complexify φ) := by
  intro v b hv hb
  by_contra! h
  have he (x : S) :
      b 0 * ((x 0 0 : ℂ) * v 0 + (x 0 1 : ℂ) * v 1) +
      b 1 * ((x 1 0 : ℂ) * v 0 + (x 1 1 : ℂ) * v 1) = 0 := by
    obtain ⟨g, rfl⟩ := hs x
    simpa [Fin.sum_univ_two] using h g
  have h₀ := he 1
  have h₁ := he (U 1)
  have h₂ := he L
  have h₃ := he (U 1 * L)
  simp only [coord] at h₃
  norm_num [U, L] at h₀ h₁ h₂ h₃
  have all_zero (i j : Fin 2) : b i * v j = 0 := by
    fin_cases i <;> fin_cases j
    · change b 0 * v 0 = 0
      linear_combination h₃ - h₁ - h₂ + h₀
    · change b 0 * v 1 = 0
      linear_combination h₁ - h₀
    · change b 1 * v 0 = 0
      linear_combination h₂ - h₀
    · change b 1 * v 1 = 0
      linear_combination h₁ + h₂ - h₃
  obtain ⟨i, hi⟩ := Function.ne_iff.mp hb
  apply hv
  funext j
  exact (mul_eq_zero.mp (all_zero i j)).resolve_left hi

/-- Uniqueness gives the quotient test directly, without assuming a
    separate character rigidity condition. -/
theorem quotient_iff_surjective_of_irred (h : SpringerProperty G)
    (ρ : G →* S) (hi : Irred (complexify ρ)) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔
      Function.Surjective ρ := by
  apply quotient_iff_surjective
  intro φ hs g
  have he := ((h 2 (by decide)).2 _ _ (complexify_irred φ hs) hi).trace_eq g
  rw [complexify_trace, complexify_trace] at he
  exact_mod_cast he

/-- Necessity in the original complex representation, before any descent. -/
theorem unipotent_of_quotient (h : SpringerProperty G)
    {ρ : G →* CM 2} (hi : Irred ρ)
    (hq : ∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) :
    ∃ u : G, ρ u ≠ 1 ∧ (ρ u).trace = 2 := by
  obtain ⟨N, hN, ⟨e⟩⟩ := hq
  let φ := e.toMonoidHom.comp (QuotientGroup.mk' N)
  have hs : Function.Surjective φ :=
    e.surjective.comp (QuotientGroup.mk'_surjective N)
  obtain ⟨u, hu⟩ := hs (U 1)
  have hc := (h 2 (by decide)).2 _ _ hi (complexify_irred φ hs)
  have ht := hc.trace_eq u
  rw [complexify_trace, hu] at ht
  refine ⟨u, ?_, ?_⟩
  · intro he
    obtain ⟨P, Q, hPQ, _, hc'⟩ := hc
    have hu' := hc' u
    rw [he, mul_one, hPQ] at hu'
    have hb := congrArg (fun a : CM 2 => a 0 1) hu'
    norm_num [hu, U] at hb
  · rw [← ht]
    norm_num [U, Matrix.trace, Matrix.diag, Fin.sum_univ_two]

#print axioms quotient_iff_surjective_of_irred
#print axioms unipotent_of_quotient
end
end Springer

namespace Springer
open Matrix
noncomputable section
variable {G : Type*} [Group G]

/-! ## Descent in the presence of one nontrivial unipotent

Take a nonzero column v of ρ(u) − I. The trace and determinant force it
to be fixed by ρ(u). Irreducibility supplies a second basis vector ρ(a)v.
Trace differences in this basis recover all four coefficients over ℚ.
-/

lemma fixed_column (X : CM 2) (hd : X.det = 1)
    (ht : X.trace = 2) (hne : X ≠ 1) :
    ∃ v : Fin 2 → ℂ, v ≠ 0 ∧ ∀ i, X i 0 * v 0 + X i 1 * v 1 = v i := by
  have h : X * (X - 1) = X - 1 := by
    simp [Matrix.det_fin_two, Matrix.trace, Matrix.diag, Fin.sum_univ_two] at hd ht
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_two] <;>
      first | linear_combination X 0 0 * ht - hd
            | linear_combination X 0 1 * ht
            | linear_combination X 1 0 * ht
            | linear_combination X 1 1 * ht - hd
  have hn : ∃ j, (fun i => (X - 1) i j) ≠ 0 := by
    by_contra! e
    apply hne
    apply sub_eq_zero.mp
    ext i j
    exact congrFun (e j) i
  obtain ⟨j, hj⟩ := hn
  refine ⟨_, hj, fun i => ?_⟩
  simpa only [Matrix.mul_apply, Fin.sum_univ_two] using congrArg (fun A : CM 2 => A i j) h

def conjugated (ρ : G →* CM 2) (P : CM 2) (hp : IsUnit P.det) : G →* CM 2 where
  toFun g := P⁻¹ * ρ g * P
  map_one' := by rw [map_one, mul_one, Matrix.nonsing_inv_mul _ hp]
  map_mul' a b := by
    rw [map_mul]
    have e (x : CM 2) : P * (P⁻¹ * x) = x := by
      rw [← mul_assoc, Matrix.mul_nonsing_inv P hp, one_mul]
    simp only [mul_assoc, e]

theorem adapted_basis (h : SpringerProperty G) {ρ : G →* CM 2}
    (hi : Irred ρ) (u : G) (hne : ρ u ≠ 1) (ht : (ρ u).trace = 2) :
    ∃ (τ : G →* CM 2) (a : G), Equivalent ρ τ ∧
      τ u 0 0 = 1 ∧ τ u 1 0 = 0 ∧ τ u 1 1 = 1 ∧ τ u 0 1 ≠ 0 ∧
      τ a 0 0 = 0 ∧ τ a 1 0 = 1 := by
  obtain ⟨v, hv, hfix⟩ := fixed_column _ (det_one h ρ u) ht hne
  have hb : (![-v 1, v 0] : Fin 2 → ℂ) ≠ 0 := by
    intro he
    have e₀ := congrFun he 0
    have e₁ := congrFun he 1
    simp at e₀ e₁
    apply hv
    funext i
    fin_cases i <;> simp [e₀, e₁]
  obtain ⟨a, ha⟩ := hi v _ hv hb
  let w := fun i => ρ a i 0 * v 0 + ρ a i 1 * v 1
  let P : CM 2 := !![v 0, w 0; v 1, w 1]
  have hp : IsUnit P.det := by
    apply isUnit_iff_ne_zero.mpr
    simp [Fin.sum_univ_two] at ha
    simp [P, w, Matrix.det_fin_two]
    intro he
    apply ha
    linear_combination he
  let τ := conjugated ρ P hp
  have he : Equivalent ρ τ :=
    ⟨P⁻¹, P, Matrix.nonsing_inv_mul _ hp, Matrix.mul_nonsing_inv _ hp, fun _ => rfl⟩
  have col (g : G) (j : Fin 2) (heq : ∀ i, (ρ g * P) i 0 = P i j) (i : Fin 2) :
      τ g i 0 = (1 : CM 2) i j := by
    change (P⁻¹ * ρ g * P) i 0 = _
    rw [mul_assoc, ← Matrix.nonsing_inv_mul P hp]
    change (∑ k, P⁻¹ i k * (ρ g * P) k 0) = ∑ k, P⁻¹ i k * P k j
    simp only [heq]
  have cu := col u 0 (by
    intro i
    fin_cases i <;> simp [Matrix.mul_apply, Fin.sum_univ_two, P, hfix])
  have ca := col a 1 (by
    intro i
    fin_cases i <;> simp [Matrix.mul_apply, Fin.sum_univ_two, P, w])
  have hu₀ : τ u 0 0 = 1 := by simpa using cu 0
  have hu₁ : τ u 1 0 = 0 := by simpa using cu 1
  have hu₂ : τ u 1 1 = 1 := by
    have hs := (he.trace_eq u).trans ht
    simp [Matrix.trace, Matrix.diag, Fin.sum_univ_two, hu₀] at hs
    linear_combination hs
  refine ⟨τ, a, he, hu₀, hu₁, hu₂, ?_, by simpa using ca 0, by simpa using ca 1⟩
  intro hz
  have hu : τ u = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [hu₀, hu₁, hu₂, hz]
  apply hne
  have heq := congrArg (fun X : CM 2 => P * X * P⁻¹) hu
  change P * (P⁻¹ * ρ u * P) * P⁻¹ = P * 1 * P⁻¹ at heq
  rw [← mul_assoc, ← mul_assoc, Matrix.mul_nonsing_inv _ hp, one_mul,
    mul_assoc, Matrix.mul_nonsing_inv _ hp, mul_one, mul_one, Matrix.mul_nonsing_inv _ hp] at heq
  exact heq

end
end Springer

namespace Springer
open Matrix
noncomputable section
variable {G : Type*} [Group G]

lemma entries_from_traces (τ : G →* CM 2)
    (ht : ∀ g, ∃ q : ℚ, (q : ℂ) = (τ g).trace)
    (u a : G) (hu₀ : τ u 0 0 = 1) (hu₁ : τ u 1 0 = 0)
    (hu₂ : τ u 1 1 = 1) (hc : τ u 0 1 ≠ 0)
    (ha₀ : τ a 0 0 = 0) (ha₁ : τ a 1 0 = 1) :
    ∀ g i j, ∃ q : ℚ, (q : ℂ) = τ g i j := by
  have diff (g : G) :
      (τ (u * g)).trace - (τ g).trace = τ u 0 1 * τ g 1 0 := by
    simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two, hu₀, hu₁, hu₂]
  obtain ⟨r, hr⟩ := ht (u * a)
  obtain ⟨s, hs⟩ := ht a
  have c : ((r - s : ℚ) : ℂ) = τ u 0 1 := by
    rw [Rat.cast_sub, hr, hs, diff, ha₁, mul_one]
  have left (g : G) : ∃ q : ℚ, (q : ℂ) = τ g 1 0 := by
    obtain ⟨x, hx⟩ := ht (u * g)
    obtain ⟨y, hy⟩ := ht g
    refine ⟨(x - y) / (r - s), ?_⟩
    rw [Rat.cast_div, c, Rat.cast_sub, hx, hy, diff, mul_div_cancel_left₀ _ hc]
  have shift (g : G) (i : Fin 2) : τ (g * a) i 0 = τ g i 1 := by
    simp [Matrix.mul_apply, Fin.sum_univ_two, ha₀, ha₁]
  have right (g : G) : ∃ q : ℚ, (q : ℂ) = τ g 1 1 := by
    rw [← shift]
    exact left _
  have first (g : G) : ∃ q : ℚ, (q : ℂ) = τ g 0 0 := by
    obtain ⟨x, hx⟩ := ht g
    obtain ⟨y, hy⟩ := right g
    refine ⟨x - y, ?_⟩
    rw [Rat.cast_sub, hx, hy]
    simp [Matrix.trace, Matrix.diag, Fin.sum_univ_two]
  intro g i j
  fin_cases i <;> fin_cases j
  · exact first g
  · change ∃ q : ℚ, (q : ℂ) = τ g 0 1
    rw [← shift]
    exact first _
  · exact left g
  · exact right g

lemma descend_entries (h : SpringerProperty G) (τ : G →* CM 2)
    (hr : ∀ g i j, ∃ q : ℚ, (q : ℂ) = τ g i j) :
    ∃ φ : G →* S, complexify φ = τ := by
  choose x hx using hr
  let X : G → M := fun g => Matrix.of (x g)
  have he (g : G) (i j : Fin 2) : (X g i j : ℂ) = τ g i j := hx g i j
  have hd (g : G) : (X g).det = 1 := by
    have hc : ((X g).det : ℂ) = 1 := by
      rw [← det_one h τ g]
      simp only [Matrix.det_fin_two, Rat.cast_sub, Rat.cast_mul, he]
    exact_mod_cast hc
  let φ : G →* S :=
    { toFun := fun g => ⟨X g, hd g⟩
      map_one' := by
        apply Subtype.ext
        change X 1 = 1
        ext i j
        apply (Rat.cast_injective (α := ℂ))
        rw [he, map_one]
        by_cases hij : i = j <;> simp [Matrix.one_apply, hij]
      map_mul' := by
        intro a b
        apply Subtype.ext
        change X (a * b) = X a * X b
        ext i j
        apply (Rat.cast_injective (α := ℂ))
        simp only [Matrix.mul_apply, Fin.sum_univ_two, Rat.cast_add, Rat.cast_mul, he, map_mul] }
  refine ⟨φ, ?_⟩
  apply MonoidHom.ext
  intro g
  ext i j
  exact he g i j

/-- Conditional on a single trace-two witness, descent uses no arithmetic
    classification theorem. The two displayed entries will generate the
    entire group if the upper root subgroup can be filled. -/
theorem rational_form_of_unipotent (h : SpringerProperty G) {ρ : G →* CM 2}
    (hi : Irred ρ) (u : G) (hne : ρ u ≠ 1) (ht : (ρ u).trace = 2) :
    ∃ (φ : G →* S) (a : G) (c : ℚ), Equivalent ρ (complexify φ) ∧
      c ≠ 0 ∧ φ u = U c ∧ φ a 1 0 = 1 := by
  obtain ⟨τ, a, he, hu₀, hu₁, hu₂, hc, ha₀, ha₁⟩ := adapted_basis h hi u hne ht
  have htr (g : G) : ∃ q : ℚ, (q : ℂ) = (τ g).trace := by
    rw [he.trace_eq]
    exact rational_trace h hi (by decide) g
  obtain ⟨φ, rfl⟩ := descend_entries h τ
    (entries_from_traces τ htr u a hu₀ hu₁ hu₂ hc ha₀ ha₁)
  simp only [complexify_entry] at hu₀ hu₁ hu₂ hc ha₁
  refine ⟨φ, a, φ u 0 1, he, ?_, ?_, ?_⟩
  · exact_mod_cast hc
  · have h₀ : φ u 0 0 = 1 := by exact_mod_cast hu₀
    have h₁ : φ u 1 0 = 0 := by exact_mod_cast hu₁
    have h₂ : φ u 1 1 = 1 := by exact_mod_cast hu₂
    apply Subtype.ext
    ext i j
    fin_cases i <;> fin_cases j <;> simp [U, h₀, h₁, h₂]
  · exact_mod_cast ha₁

#print axioms rational_form_of_unipotent
end
end Springer

namespace Springer
open Matrix
noncomputable section
variable {G : Type*} [Group G]

/-! ## A criterion in the abstract image group

The following condition uses just conjugacy, multiplication and powers.
No reference to a preferred basis, the trace or an ambient field is needed.
-/

def SquarePowers (ρ : G →* CM 2) : Prop :=
  ∃ u : G, ρ u ≠ 1 ∧ ∀ n : ℕ, 0 < n →
    ∃ b : G, ρ b * ρ u = (ρ u) ^ (n ^ 2) * ρ b

lemma pow_trace_two (X : CM 2) (hd : X.det = 1) :
    (X ^ 2).trace = X.trace ^ 2 - 2 := by
  simp [Matrix.trace, Matrix.diag, Matrix.det_fin_two, Matrix.mul_apply,
    Fin.sum_univ_two, pow_two] at hd ⊢
  linear_combination -2 * hd

lemma ch_two (X : CM 2) (hd : X.det = 1) :
    X ^ 2 + 1 = X.trace • X := by
  simp [Matrix.det_fin_two] at hd
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two, pow_two] <;>
      first | ring1 | linear_combination -hd

lemma fifteenth_power (X : CM 2) (hd : X.det = 1) (ht : (X ^ 4).trace = X.trace)
    (hn : X.trace ≠ 2) : X ^ 15 = 1 := by
  have hs : (X ^ 2).det = 1 := by simp [hd]
  rw [show 4 = 2 * 2 from rfl, pow_mul, pow_trace_two _ hs, pow_trace_two X hd] at ht
  have h : (X.trace - 2) * ((X.trace + 1) * (X.trace ^ 2 + X.trace - 1)) = 0 := by
    linear_combination ht
  have hch := ch_two X hd
  have combine (t : ℂ) (Y : CM 2) : t • Y + Y = (t + 1) • Y := by
    rw [add_smul, one_smul]
  rcases mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hn)) with h₃ | h₅
  · have hc : X ^ 2 + X + 1 = 0 := by
      rw [add_right_comm, hch, combine, h₃, zero_smul]
    have h3 : X ^ 3 = 1 := by
      calc
        X ^ 3 = (X ^ 2 + X + 1) * (X - 1) + 1 := by noncomm_ring
        _ = 1 := by rw [hc, zero_mul, zero_add]
    rw [show 15 = 3 * 5 from rfl, pow_mul, h3, one_pow]
  · have hc : X ^ 4 + X ^ 3 + X ^ 2 + X + 1 = 0 := by
      calc
        _ = ((X ^ 2) ^ 2 + 1) + (X ^ 2 + 1) * X + X ^ 2 := by noncomm_ring
        _ = (X.trace ^ 2 + X.trace - 1) • (X ^ 2) := by
          rw [ch_two _ hs, pow_trace_two _ hd, hch, smul_mul_assoc, ← pow_two,
            ← add_smul, combine]
          congr 1
          ring
        _ = 0 := by rw [h₅, zero_smul]
    have h5 : X ^ 5 = 1 := by
      calc
        X ^ 5 = (X ^ 4 + X ^ 3 + X ^ 2 + X + 1) * (X - 1) + 1 := by noncomm_ring
        _ = 1 := by rw [hc, zero_mul, zero_add]
    rw [show 15 = 5 * 3 from rfl, pow_mul, h5, one_pow]

lemma unipotent_from_powers (h : SpringerProperty G) {ρ : G →* CM 2}
    (u : G) (hne : ρ u ≠ 1)
    (hp : ∀ n : ℕ, 0 < n → ∃ b : G, ρ b * ρ u = (ρ u) ^ (n ^ 2) * ρ b) :
    (ρ u).trace = 2 := by
  have conj (n : ℕ) (hn : 0 < n) : ∃ b, ρ b * ρ u * ρ b⁻¹ = (ρ u) ^ (n ^ 2) := by
    obtain ⟨b, hb⟩ := hp n hn
    exact ⟨b, by rw [hb, mul_assoc, ← map_mul, mul_inv_cancel, map_one, mul_one]⟩
  obtain ⟨b, hb⟩ := conj 2 (by decide)
  have ht : ((ρ u) ^ 4).trace = (ρ u).trace := by
    rw [show 4 = 2 ^ 2 from rfl, ← hb, Matrix.trace_mul_comm, ← mul_assoc,
      ← map_mul, inv_mul_cancel, map_one, one_mul]
  by_contra hn
  have he := fifteenth_power _ (det_one h ρ u) ht hn
  obtain ⟨c, hc⟩ := hp 15 (by decide)
  rw [pow_two (15 : ℕ), pow_mul, he, one_pow, one_mul] at hc
  apply hne
  have hx := congrArg (fun A : CM 2 => ρ c⁻¹ * A) hc
  change ρ c⁻¹ * (ρ c * ρ u) = ρ c⁻¹ * ρ c at hx
  rw [← mul_assoc, ← map_mul, inv_mul_cancel, map_one, one_mul] at hx
  exact hx

end
end Springer

namespace Springer
open Matrix
noncomputable section
variable {G : Type*} [Group G]

lemma U_add (x y : ℚ) : U (x + y) = U x * U y := by
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j <;> simp only [Matrix.SpecialLinearGroup.coe_mul,
    Matrix.mul_apply, Fin.sum_univ_two] <;> simp [U, add_comm]

lemma U_zero : U 0 = 1 := by
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j <;> simp [U]

lemma U_nat (x : ℚ) (n : ℕ) : (U x) ^ n = U (n * x) := by
  induction n with
  | zero => simp [U_zero]
  | succ n ih => rw [pow_succ, ih, ← U_add, Nat.cast_succ, add_mul, one_mul]

lemma U_int_mem {H : Subgroup S} {x : ℚ} (hx : U x ∈ H) (m : ℤ) :
    U (m * x) ∈ H := by
  have aux (n : ℕ) : U (n * x) ∈ H := by rw [← U_nat]; exact H.pow_mem hx n
  cases m with
  | ofNat n => simpa using aux n
  | negSucc n =>
    have he (y : ℚ) : U (-y) = (U y)⁻¹ := by
      apply eq_inv_of_mul_eq_one_left
      rw [← U_add, neg_add_cancel, U_zero]
    have hn : (↑(Int.negSucc n) : ℚ) * x = -((↑(n + 1 : ℕ) : ℚ) * x) := by
      simp
      ring
    rw [hn, he]
    exact H.inv_mem (aux (n + 1))

lemma rescale (b : S) (c k : ℚ) (hc : c ≠ 0) (hk : k ≠ 0) (hb : b * U c = U (k*c) * b) :
    b * U (c/k) = U c * b := by
  have h₀ := congrArg (fun a : S => a 0 0) hb
  have h₁ := congrArg (fun a : S => a 0 1) hb
  simp only [coord] at h₀ h₁
  have hz : b 1 0 = 0 := by
    have hx : k * c * b 1 0 = 0 := by
      change b 0 0 * 1 + b 0 1 * 0 = 1 * b 0 0 + k * c * b 1 0 at h₀
      linear_combination -h₀
    exact (mul_eq_zero.mp hx).resolve_left (mul_ne_zero hk hc)
  have he : b 0 0 = k * b 1 1 := by
    apply mul_right_cancel₀ hc
    change b 0 0 * c + b 0 1 * 1 = 1 * b 0 1 + k * c * b 1 1 at h₁
    linear_combination h₁
  apply Subtype.ext
  ext i j
  simp only [coord]
  fin_cases i <;> fin_cases j <;> simp [U, hz, he]
  field_simp
  ring

lemma translations_of_square_powers (H : Subgroup S) (c : ℚ) (hc : c ≠ 0)
    (hu : U c ∈ H)
    (hp : ∀ n : ℕ, 0 < n → ∃ b ∈ H, b * U c = (U c) ^ (n ^ 2) * b) :
    ∀ x : ℚ, U x ∈ H := by
  intro x
  let q := x / c
  obtain ⟨b, hb, he⟩ := hp q.den q.den_pos
  rw [U_nat] at he
  have hd : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_ne_zero
  have hr := rescale b c (↑(q.den ^ 2 : ℕ)) hc (by push_cast; exact pow_ne_zero _ hd) he
  have hu' := H.mul_mem (H.inv_mem hb) (H.mul_mem hu hb)
  rw [← hr, inv_mul_cancel_left] at hu'
  have hz := U_int_mem hu' (q.num * (q.den : ℤ))
  have heq : ((↑(q.num * ↑q.den : ℤ) : ℚ) * (c / ↑(q.den ^ 2 : ℕ))) = x := by
    push_cast
    calc
      _ = (q.num / (q.den : ℚ)) * c := by field_simp
      _ = x := by rw [Rat.num_div_den]; exact div_mul_cancel₀ x hc
  rw [heq] at hz
  exact hz

end
end Springer

namespace Springer
open Matrix
noncomputable section
variable {G : Type*} [Group G]

lemma Equivalent.equal_images {ρ σ : G →* CM 2} (e : Equivalent ρ σ)
    (x y : G) : ρ x = ρ y ↔ σ x = σ y := by
  obtain ⟨P, Q, _, hqp, he⟩ := e
  rw [he x, he y]
  constructor
  · intro h
    rw [h]
  · intro h
    have cancel (X : CM 2) : Q * (P * X * Q) * P = X := by
      rw [← mul_assoc, ← mul_assoc, hqp, one_mul, mul_assoc, hqp, mul_one]
    exact (cancel _).symm.trans ((congrArg (fun Z => Q * Z * P) h).trans (cancel _))

lemma lift_eq (φ : G →* S) (x y : G) :
    complexify φ x = complexify φ y ↔ φ x = φ y := by
  constructor
  · intro e
    apply Subtype.ext
    ext i j
    have he := congrArg (fun A : CM 2 => A i j) e
    simp only [complexify_entry] at he
    exact_mod_cast he
  · intro e
    ext i j
    rw [complexify_entry, complexify_entry, e]

lemma eq_in_form {ρ : G →* CM 2} {φ : G →* S}
    (e : Equivalent ρ (complexify φ)) (x y : G) :
    ρ x = ρ y ↔ φ x = φ y :=
  (e.equal_images x y).trans (lift_eq φ x y)

/-- Every positive integer square acts by conjugation on the upper shear. -/
lemma scale_one (n : ℕ) (hn : 0 < n) :
    ∃ b : S, b * U 1 = (U 1) ^ (n ^ 2) * b := by
  have hn' : (n : ℚ) ≠ 0 := by exact_mod_cast hn.ne'
  let b : S := ⟨!![(n : ℚ), 0; 0, (n : ℚ)⁻¹], by simp [Matrix.det_fin_two, hn']⟩
  refine ⟨b, ?_⟩
  rw [U_nat]
  apply Subtype.ext
  ext i j
  simp only [coord]
  fin_cases i <;> fin_cases j <;> simp [b, U]
  field_simp

theorem powers_of_quotient (h : SpringerProperty G)
    {ρ : G →* CM 2} (hi : Irred ρ)
    (hq : ∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) :
    SquarePowers ρ := by
  obtain ⟨N, hN, ⟨e⟩⟩ := hq
  let φ := e.toMonoidHom.comp (QuotientGroup.mk' N)
  have hs : Function.Surjective φ :=
    e.surjective.comp (QuotientGroup.mk'_surjective N)
  obtain ⟨u, hu⟩ := hs (U 1)
  have he := (h 2 (by decide)).2 _ _ hi (complexify_irred φ hs)
  refine ⟨u, ?_, fun n hn => ?_⟩
  · intro h₀
    have hf := (eq_in_form he u 1).mp (h₀.trans (map_one ρ).symm)
    rw [map_one, hu] at hf
    have hb := congrArg (fun a : S => a 0 1) hf
    exact one_ne_zero (show (1 : ℚ) = 0 from hb)
  · obtain ⟨b, hb⟩ := scale_one n hn
    obtain ⟨x, hx⟩ := hs b
    refine ⟨x, ?_⟩
    rw [← map_pow, ← map_mul, ← map_mul, eq_in_form he, map_mul, map_mul, map_pow, hx, hu]
    exact hb

theorem surjective_form_of_powers (h : SpringerProperty G)
    {ρ : G →* CM 2} (hi : Irred ρ) (hs : SquarePowers ρ) :
    ∃ φ : G →* S, Equivalent ρ (complexify φ) ∧ Function.Surjective φ := by
  obtain ⟨u, hne, hp⟩ := hs
  have ht := unipotent_from_powers h u hne hp
  obtain ⟨φ, a, c, e, hc, hu, ha⟩ := rational_form_of_unipotent h hi u hne ht
  have hp' (n : ℕ) (hn : 0 < n) :
      ∃ b ∈ φ.range, b * U c = (U c) ^ (n ^ 2) * b := by
    obtain ⟨b, hb⟩ := hp n hn
    refine ⟨φ b, ⟨b, rfl⟩, ?_⟩
    rw [← map_pow, ← map_mul, ← map_mul, eq_in_form e, map_mul, map_mul, map_pow, hu] at hb
    exact hb
  have ht' := translations_of_square_powers φ.range c hc ⟨u, hu⟩ hp'
  refine ⟨φ, e, MonoidHom.range_eq_top.mp ?_⟩
  exact generate φ.range ht' (φ a) ⟨a, rfl⟩ (by rw [ha]; exact one_ne_zero)

/-- The full quotient statement is equivalent to a single conjugacy condition
    in the image of any irreducible representation of degree two. -/
theorem quotient_iff_square_powers (h : SpringerProperty G)
    {ρ : G →* CM 2} (hi : Irred ρ) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔
      SquarePowers ρ := by
  refine ⟨powers_of_quotient h hi, fun hp => ?_⟩
  obtain ⟨φ, _, hs⟩ := surjective_form_of_powers h hi hp
  exact ⟨φ.ker, inferInstance, ⟨QuotientGroup.quotientKerEquivOfSurjective φ hs⟩⟩

#print axioms quotient_iff_square_powers
end
end Springer

namespace Springer
noncomputable section

/-! ## An obstruction from rapid growth along a shear

A relation d u = u^q d compresses powers of u into short words. In an
action where u acts freely, summing the overlaps of a nonnegative function
with these translates bounds its mass on every finite set.
-/

variable {L : Type*} [Group L]

lemma short_powers (u d : L) (q : ℕ) (hq : 1 < q) (hd : d * u = u ^ q * d)
    (len : L → ℝ) (h₀ : len 1 = 0)
    (hprod : ∀ x y, len (x * y) ≤ len x + len y) (hinv : ∀ x, len x⁻¹ = len x)
    (ε : ℝ) (hε : 0 ≤ ε) (hu : len u ≤ ε) (hd' : len d ≤ ε)
    (m i : ℕ) (hi : i < q ^ m) :
    len (u ^ i) ≤ m * ((q : ℝ) + 2) * ε := by
  have base (r : ℕ) : len (u ^ r) ≤ r * ε := by
    induction r with
    | zero => simp [h₀]
    | succ r ih =>
      rw [pow_succ, Nat.cast_succ, add_mul, one_mul]
      exact (hprod _ _).trans (add_le_add ih hu)
  have sc (k : ℕ) : d * u ^ k = u ^ (q * k) * d := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ, ← mul_assoc, ih, mul_assoc, hd, ← mul_assoc,
        Nat.mul_succ, pow_add]
  induction m generalizing i with
  | zero =>
    have : i = 0 := by simpa using hi
    simp [this, h₀]
  | succ m ih =>
    have hq' : 0 < q := by omega
    have hk : i / q < q ^ m := by
      rw [Nat.div_lt_iff_lt_mul hq']
      simpa [pow_succ] using hi
    have hr : (↑(i % q) : ℝ) ≤ q := by exact_mod_cast (Nat.mod_lt i hq').le
    have rep : u ^ i = d * u ^ (i / q) * d⁻¹ * u ^ (i % q) := by
      rw [sc, mul_inv_cancel_right, ← pow_add, Nat.div_add_mod]
    rw [rep, Nat.cast_succ]
    calc
      _ ≤ len (d * u ^ (i / q) * d⁻¹) + len (u ^ (i % q)) := hprod _ _
      _ ≤ (len d + len (u ^ (i / q)) + len d⁻¹) + q * ε := by
        exact add_le_add ((hprod _ _).trans (add_le_add (hprod _ _) le_rfl))
          ((base _).trans (mul_le_mul_of_nonneg_right hr hε))
      _ ≤ _ := by rw [hinv]; linarith [ih _ hk]

variable {Y : Type*}

/-- Finite form of the overlap estimate. A uniform bound for every finite
    partial sum also handles functions with infinite support. -/
theorem free_orbit_bound (u d : L) (q : ℕ) (hq : 1 < q)
    (hd : d * u = u ^ q * d) (act : L → Y → Y)
    (free : ∀ x, Function.Injective (fun i : ℕ => act (u ^ i) x))
    (len : L → ℝ) (h₀ : len 1 = 0) (hn : ∀ x, 0 ≤ len x)
    (hprod : ∀ x y, len (x * y) ≤ len x + len y) (hinv : ∀ x, len x⁻¹ = len x)
    (ε : ℝ) (hu : len u ≤ ε) (hd' : len d ≤ ε)
    (f : Y → ℝ) (hf : ∀ x, 0 ≤ f x)
    (M : ℝ) (hm : 0 ≤ M) (mass : ∀ F : Finset Y, ∑ x ∈ F, f x ≤ M)
    (F : Finset Y) (displacement : ∀ g : L,
      (∑ x ∈ F, (f x - f (act g x)) ^ 2) ≤ len g ^ 2)
    (m : ℕ) :
    (∑ x ∈ F, f x ^ 2) ≤ 2 * M ^ 2 / (q : ℝ) ^ m + (m * ((q : ℝ) + 2) * ε) ^ 2 := by
  classical
  let N := q ^ m
  let B := m * ((q : ℝ) + 2) * ε
  have overlap (g : L) : (∑ x ∈ F, f x ^ 2) ≤
      (∑ x ∈ F, 2 * f x * f (act g x)) + len g ^ 2 := by
    refine le_trans ?_ (add_le_add le_rfl (displacement g))
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_le_sum fun x _ => by nlinarith [sq_nonneg (f (act g x))]
  have per (i : ℕ) (hi : i ∈ Finset.range N) :
      (∑ x ∈ F, f x ^ 2) - B ^ 2 ≤ ∑ x ∈ F, 2 * f x * f (act (u ^ i) x) := by
    have hi' := short_powers u d q hq hd len h₀ hprod hinv ε ((hn _).trans hu)
      hu hd' m i (Finset.mem_range.mp hi)
    apply sub_le_iff_le_add.mpr
    exact (overlap _).trans (add_le_add le_rfl (pow_le_pow_left₀ (hn _) hi' 2))
  have bound (x : Y) : (∑ i ∈ Finset.range N, f (act (u ^ i) x)) ≤ M := by
    have ht := mass ((Finset.range N).image (fun i : ℕ => act (u ^ i) x))
    rw [Finset.sum_image (free x).injOn] at ht
    exact ht
  have total := Finset.sum_le_sum per
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Finset.sum_comm] at total
  have he : (N : ℝ) * ((∑ x ∈ F, f x ^ 2) - B ^ 2) ≤ 2 * M ^ 2 := by
    refine total.trans ?_
    calc
      _ ≤ ∑ x ∈ F, 2 * f x * M := by
        apply Finset.sum_le_sum
        intro x _
        rw [← Finset.mul_sum]
        exact mul_le_mul_of_nonneg_left (bound x) (mul_nonneg (by norm_num) (hf x))
      _ ≤ 2 * M ^ 2 := by
        rw [← Finset.sum_mul, ← Finset.mul_sum, mul_assoc, sq]
        exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right (mass F) hm) (by norm_num)
  have hq' : (0 : ℝ) < q := by exact_mod_cast (show 0 < q by omega)
  apply sub_le_iff_le_add.mp
  apply (le_div_iff₀ (pow_pos hq' m)).mpr
  rw [mul_comm]
  simpa [N, B] using he

#print axioms free_orbit_bound
end
end Springer

namespace Springer
open Matrix
noncomputable section

def NoUnipotents (H : Subgroup S) : Prop :=
  ∀ x ∈ H, x.val.trace = 2 → x = 1

lemma shear_cosets_free {H : Subgroup S} (h : NoUnipotents H) (y : S ⧸ H) :
    Function.Injective (fun i : ℕ => (U 1) ^ i • y) := by
  obtain ⟨g, rfl⟩ := QuotientGroup.mk_surjective y
  intro i j hij
  change (((U 1) ^ i * g : S) : S ⧸ H) = (((U 1) ^ j * g : S) : S ⧸ H) at hij
  rw [QuotientGroup.eq, U_nat, U_nat, mul_one, mul_one, _root_.mul_inv_rev,
    mul_assoc, ← mul_assoc (U (i : ℚ))⁻¹] at hij
  have hu (t : ℚ) : (U t)⁻¹ = U (-t) := by
    symm
    apply eq_inv_of_mul_eq_one_left
    rw [← U_add, neg_add_cancel, U_zero]
  rw [hu, ← U_add, ← mul_assoc] at hij
  have tr (t : ℚ) : (g⁻¹ * U t * g).val.trace = 2 := by
    rw [Matrix.SpecialLinearGroup.coe_mul, Matrix.trace_mul_comm,
      ← Matrix.SpecialLinearGroup.coe_mul, mul_inv_cancel_left]
    norm_num [U, Matrix.trace, Matrix.diag, Fin.sum_univ_two]
  have hx := h _ hij (tr _)
  have eq := congrArg (fun z : S => g * z * g⁻¹) hx
  rw [← mul_assoc, ← mul_assoc, mul_inv_cancel, one_mul, mul_inv_cancel_right,
    mul_one, mul_inv_cancel] at eq
  have hz := congrArg (fun z : S => z 0 1) eq
  change -(i : ℚ) + j = 0 at hz
  have he : (i : ℚ) = (j : ℚ) := by linarith
  exact_mod_cast he

/-- On the coset space of a unipotent-free subgroup, the shear and one
    diagonal element suffice for the finite overlap bound. -/
theorem shear_bound {H : Subgroup S} (h : NoUnipotents H)
    (p : ℕ) (hp : 1 < p) :
    ∃ d : S, ∀ (len : S → ℝ) (_ : len 1 = 0) (_ : ∀ x, 0 ≤ len x)
      (_ : ∀ x y, len (x * y) ≤ len x + len y) (_ : ∀ x, len x⁻¹ = len x)
      (ε : ℝ) (_ : len (U 1) ≤ ε) (_ : len d ≤ ε)
      (f : S ⧸ H → ℝ) (_ : ∀ x, 0 ≤ f x)
      (M : ℝ) (_ : 0 ≤ M) (_ : ∀ F : Finset (S ⧸ H), ∑ x ∈ F, f x ≤ M)
      (F : Finset (S ⧸ H))
      (_ : ∀ g : S, (∑ x ∈ F, (f x - f (g • x)) ^ 2) ≤ len g ^ 2)
      (m : ℕ),
      (∑ x ∈ F, f x ^ 2) ≤ 2 * M ^ 2 / ((↑(p ^ 2 : ℕ) : ℝ) ^ m) +
        (m * ((↑(p ^ 2 : ℕ) : ℝ) + 2) * ε) ^ 2 := by
  obtain ⟨d, hd⟩ := scale_one p (by omega)
  exact ⟨d, free_orbit_bound (U 1) d (p ^ 2) (by nlinarith) hd
    (fun g x => g • x) (shear_cosets_free h)⟩

#print axioms shear_bound
end
end Springer

namespace Springer
open Matrix
noncomputable section
variable {G : Type*} [Group G]

lemma character_trivial (h : SpringerProperty G) (χ : G →* ℂ) (g : G) :
    χ g = 1 := by
  let δ : G →* CM 1 :=
    { toFun := fun a => Matrix.of (fun _ _ => χ a)
      map_one' := by
        ext i j
        fin_cases i
        fin_cases j
        simp
      map_mul' := by
        intro a b
        ext i j
        simp [Matrix.mul_apply] }
  have e := ((h 1 (by decide)).2 1 δ (dim_one _) (dim_one _)).trace_eq g
  simp [Matrix.trace, Matrix.diag] at e
  exact e

/-- The usual embedding of the rational circle in the real circle. -/
def rationalCircle : AddCircle (1 : ℚ) →+ AddCircle (1 : ℝ) :=
  QuotientAddGroup.lift (AddSubgroup.zmultiples (1 : ℚ))
    ((QuotientAddGroup.mk' (AddSubgroup.zmultiples (1 : ℝ))).comp
      (Rat.castHom ℝ).toAddMonoidHom) (by
        intro x hx
        obtain ⟨n, rfl⟩ := AddSubgroup.mem_zmultiples_iff.mp hx
        change (((↑(n • (1 : ℚ)) : ℝ)) : AddCircle (1 : ℝ)) = 0
        apply (AddCircle.coe_eq_zero_iff _).mpr
        exact ⟨n, by simp⟩)

lemma rationalCircle_kernel (x : AddCircle (1 : ℚ)) (hx : rationalCircle x = 0) :
    x = 0 := by
  induction x using QuotientAddGroup.induction_on with
  | _ q =>
    change ((q : ℝ) : AddCircle (1 : ℝ)) = 0 at hx
    obtain ⟨n, hn⟩ := (AddCircle.coe_eq_zero_iff _).mp hx
    change (q : AddCircle (1 : ℚ)) = 0
    apply (AddCircle.coe_eq_zero_iff _).mpr
    refine ⟨n, ?_⟩
    simp only [zsmul_eq_mul, mul_one] at hn ⊢
    exact_mod_cast hn

/-- The representation hypothesis forces perfectness even for infinitely
    generated groups. Use characters into ℚ/ℤ to separate the abelianization. -/
theorem perfect (h : SpringerProperty G) : Group.IsPerfect G := by
  apply (Group.subsingleton_abelianization_iff_isPerfect (G := G)).mp
  have trivial (a : Group.Abelianization G) : a = 1 := by
    obtain ⟨g, rfl⟩ := Group.Abelianization.surjective_of G a
    change Additive.ofMul (Group.Abelianization.of g) = (0 : Additive (Group.Abelianization G))
    apply CharacterModule.eq_zero_of_character_apply
    intro c
    let f (x : G) := rationalCircle (c (Additive.ofMul (Group.Abelianization.of x)))
    have fmul (x y : G) : f (x * y) = f x + f y := by
      simp [f, map_mul, map_add]
    have fone : f 1 = 0 := by simp [f]
    let χ : G →* ℂ :=
      { toFun := fun x => Circle.coeHom (AddCircle.toCircle (f x))
        map_one' := by simp [fone]
        map_mul' := fun x y => by rw [fmul, AddCircle.toCircle_add, map_mul] }
    apply rationalCircle_kernel
    apply AddCircle.injective_toCircle (one_ne_zero : (1 : ℝ) ≠ 0)
    rw [AddCircle.toCircle_zero]
    apply Subtype.ext
    exact character_trivial h χ g
  exact ⟨fun a b => (trivial a).trans (trivial b).symm⟩

lemma whole_of_commutators [Group.IsPerfect G] (H : Subgroup G)
    (h : ∀ x y : G, x * y * x⁻¹ * y⁻¹ ∈ H) (g : G) : g ∈ H := by
  have hl : commutator G ≤ H := by
    rw [commutator_def, Subgroup.commutator_le]
    exact fun x _ y _ => h x y
  exact hl (Group.IsPerfect.mem_commutator (g := g))

#print axioms perfect
end
end Springer

namespace Springer
open Matrix
noncomputable section
variable {G : Type*} [Group G]

/-- Trace identities used over the rationals, at 2, and in the residue field. -/
structure TraceLaw {R : Type*} [CommRing R] (t : G → R) : Prop where
  one : t 1 = 2
  cyclic : ∀ x y, t (x * y) = t (y * x)
  skein : ∀ x y, t (x * y) + t (x⁻¹ * y) = t x * t y

namespace TraceLaw
variable {R : Type*} [CommRing R] {t : G → R}

lemma map {S' : Type*} [CommRing S'] (ht : TraceLaw t) (f : R →+* S') :
    TraceLaw (fun x => f (t x)) := by
  constructor
  · simp [ht.one, map_ofNat]
  · intro x y
    exact congrArg f (ht.cyclic x y)
  · intro x y
    simpa only [map_add, map_mul] using congrArg f (ht.skein x y)

lemma inv (ht : TraceLaw t) (x : G) : t x⁻¹ = t x := by
  have e := ht.skein x 1
  rw [mul_one, mul_one, ht.one] at e
  linear_combination e

lemma conj (ht : TraceLaw t) (x y : G) : t (x * y * x⁻¹) = t y := by
  rw [ht.cyclic, inv_mul_cancel_left]

lemma fricke (ht : TraceLaw t) (x y : G) :
    t (x * y * x⁻¹ * y⁻¹) =
      t x ^ 2 + t y ^ 2 + t (x*y) ^ 2 - t x * t y * t (x*y) - 2 := by
  have e := ht.skein (x*y) (y*x)
  rw [ht.cyclic (x*y) (y*x), ← ht.inv ((x*y)⁻¹ * (y*x)),
      _root_.mul_inv_rev, inv_inv, ht.cyclic ((y*x)⁻¹), _root_.mul_inv_rev, ← mul_assoc (x*y),
      ht.cyclic y x] at e
  have h₁ := ht.skein y (x*(x*y))
  rw [← ht.cyclic (x*(x*y)) y⁻¹, mul_assoc x (x*y), mul_inv_cancel_right,
      ← mul_assoc y x (x*y)] at h₁
  have h₂ := ht.skein x (x*y)
  rw [inv_mul_cancel_left] at h₂
  have h₃ := ht.skein x x
  rw [inv_mul_cancel, ht.one] at h₃
  linear_combination e - h₁ + h₃ - t y * h₂

end TraceLaw
end
end Springer

namespace Springer.TraceLaw
noncomputable section
variable {G : Type*} [Group G] [Group.IsPerfect G] {t : G → ZMod 2}

private lemma bit_flip (u v : ZMod 2) (h : u + v = 0) : u = v := by
  revert u v
  decide

private lemma bit_fricke (u v : ZMod 2) :
    (1 : ZMod 2) ^ 2 + u ^ 2 + v ^ 2 - 1 * u * v - 2 = 1 ↔ u = 0 ∧ v = 0 := by
  revert u v
  decide

omit [Group.IsPerfect G] in
lemma reverses (ht : TraceLaw t) (a b : G) (ha : t a = 1)
    (hb : t b = 0) (hab : t (a*b) = 0) (x : G) :
    t (a * (b * x * b⁻¹)) = t (a*x) + t x := by
  have e₁ := ht.skein b (a*b*x)
  rw [hb, zero_mul] at e₁
  have e₂ := ht.skein (b*a) (b*x)
  rw [ht.cyclic b a, hab, zero_mul, mul_inv_rev, mul_assoc a⁻¹, inv_mul_cancel_left] at e₂
  have e₃ := ht.skein a x
  rw [ha, one_mul] at e₃
  calc
    _ = t (b⁻¹ * (a*b*x)) := by rw [← mul_assoc a (b*x), ← mul_assoc a b, ht.cyclic]
    _ = t (b * (a*b*x)) := (bit_flip _ _ e₁).symm
    _ = t (a⁻¹*x) := by rw [mul_assoc a b, ← mul_assoc b a]; exact bit_flip _ _ e₂
    _ = _ := by rw [← e₃, ← add_assoc, show t (a*x) + t (a*x) = 0 from
                         by rw [← two_mul, show (2 : ZMod 2) = 0 by decide, zero_mul], zero_add]

omit [Group.IsPerfect G] in
private lemma commutator_bit (ht : TraceLaw t) (a : G) (ha : t a = 1) (x : G) :
    t (a * (x * a⁻¹ * x⁻¹)) = 1 ↔ t x = 0 ∧ t (a*x) = 0 := by
  rw [← mul_assoc a (x*a⁻¹), ← mul_assoc a x, ht.fricke, ha]
  exact bit_fricke _ _

lemma no_reversal (ht : TraceLaw t) (a b : G) (ha : t a = 1)
    (hb : t b = 0) (hab : t (a*b) = 0) : False := by
  let f (g : G) := t (a * (g * a⁻¹ * g⁻¹))
  have flip (x : G) := ht.reverses a b ha hb hab x
  have action (g x : G) : t (a * (g*x*g⁻¹)) = t (a*x) + f g * t x := by
    by_cases e : f g = 1
    · obtain ⟨h₁, h₂⟩ := (ht.commutator_bit a ha g).mp e
      rw [e, one_mul, ht.reverses a g ha h₁ h₂]
    · have ez : f g = 0 := by
        revert e
        generalize f g = i
        revert i
        decide
      have hbg : f (b*g) = 1 := by
        change t (a * (b*g * a⁻¹ * (b*g)⁻¹)) = 1
        rw [show b*g * a⁻¹ * (b*g)⁻¹ = b * (g * a⁻¹ * g⁻¹) * b⁻¹ by group,
          flip, ht.conj, ht.inv, ha]
        change f g + 1 = _
        rw [ez, zero_add]
      obtain ⟨h₁, h₂⟩ := (ht.commutator_bit a ha (b*g)).mp hbg
      have eq := ht.reverses a (b*g) ha h₁ h₂ x
      rw [show b*g * x * (b*g)⁻¹ = b * (g * x * g⁻¹) * b⁻¹ by group,
          flip, ht.conj] at eq
      rw [ez, zero_mul, add_zero]
      exact add_right_cancel eq
  let C : Subgroup G :=
    { carrier := {g | ∀ x : G, t (a * (g*x*g⁻¹)) = t (a*x)}
      one_mem' := by simp
      mul_mem' := by
        intro g h hg hh x
        rw [show g*h*x*(g*h)⁻¹ = g*(h*x*h⁻¹)*g⁻¹ by group, hg, hh]
      inv_mem' := by
        intro g hg x
        simpa [mul_assoc] using (hg (g⁻¹*x*(g⁻¹)⁻¹)).symm }
  have hall : ∀ g : G, g ∈ C := by
    refine whole_of_commutators C ?_
    intro g h x
    let y := (h*g)⁻¹*x*(h*g)
    have eq (u v : G) : t (a * (u*v*y*(u*v)⁻¹)) =
        t (a*y) + f v * t y + f u * t y := by
      rw [show u*v*y*(u*v)⁻¹ = u*(v*y*v⁻¹)*u⁻¹ by group, action, ht.conj, action]
    rw [show g*h*g⁻¹*h⁻¹*x*(g*h*g⁻¹*h⁻¹)⁻¹ = g*h*y*(g*h)⁻¹ by dsimp [y]; group,
      eq, add_right_comm, ← eq h g, show h*g*y*(h*g)⁻¹ = x by dsimp [y]; group]
  have he := hall b a
  rw [flip, ha] at he
  revert he
  generalize t (a*a) = z
  revert z
  decide

end
end Springer.TraceLaw

namespace Springer.TraceLaw
noncomputable section
variable {G : Type*} [Group G] [Group.IsPerfect G]

private lemma bit_zero (u v w : ZMod 2)
    (h₁ : u = 0 → v = 0 → w = 0)
    (h₂ : u = 0 → w = 0 → v = 0)
    (h₃ : v = 0 → w = 0 → u = 0) :
    u ^ 2 + v ^ 2 + w ^ 2 - u * v * w - 2 = 0 := by
  have bits (i : ZMod 2) : i = 0 ∨ i = 1 := by revert i; decide
  rcases bits u with rfl | rfl <;> rcases bits v with rfl | rfl <;>
    rcases bits w with rfl | rfl <;>
    first | decide | exact False.elim (one_ne_zero (h₁ rfl rfl)) |
      exact False.elim (one_ne_zero (h₂ rfl rfl)) | exact False.elim (one_ne_zero (h₃ rfl rfl))

/-- A determinant-one two-dimensional trace on a perfect group vanishes
    over the prime field of two elements. -/
theorem mod_two {t : G → ZMod 2} (ht : TraceLaw t) (g : G) : t g = 0 := by
  have mul {x y : G} (hx : t x = 0) (hy : t y = 0) : t (x*y) = 0 := by
    by_contra he
    have ha : t (x*y) = 1 := by
      revert he
      generalize t (x*y) = i
      revert i
      decide
    exact ht.no_reversal (x*y) y⁻¹ ha (by rw [ht.inv, hy]) (by rw [mul_inv_cancel_right, hx])
  let C : Subgroup G :=
    { carrier := {x | t x = 0}
      one_mem' := ht.one.trans (by decide)
      mul_mem' := fun hx hy => mul hx hy
      inv_mem' := fun {x} hx => (ht.inv x).trans hx }
  refine whole_of_commutators C ?_ g
  intro x y
  change t _ = 0
  rw [ht.fricke]
  refine bit_zero _ _ _ (fun hx hy => mul hx hy) ?_ ?_
  · intro hx hz
    simpa using mul ((ht.inv x).trans hx) hz
  · intro hy hz
    simpa using mul hz ((ht.inv y).trans hy)

#print axioms mod_two
end
end Springer.TraceLaw

namespace Springer.TraceLaw
noncomputable section
variable {G : Type*} [Group G] [Group.IsPerfect G]

/-- After reduction modulo 2, invariance under squares lifts one power of 2
    at a time. Every commutator is a product of three squares. -/
theorem integral_two {t : G → ℤ_[2]} (ht : TraceLaw t) (g : G) : t g = 2 := by
  have even (x : G) : (2 : ℤ_[2]) ∣ t x := by
    have hx := (ht.map PadicInt.toZMod).mod_two x
    change PadicInt.toZMod (t x) = 0 at hx
    rw [← RingHom.mem_ker, PadicInt.ker_toZMod, PadicInt.maximalIdeal_eq_span_p,
      Ideal.mem_span_singleton] at hx
    exact hx
  have div (n : ℕ) : ∀ x : G, (2 : ℤ_[2])^n ∣ t x - 2 := by
    induction n with
    | zero => simp
    | succ n ih =>
      let m := (2 : ℤ_[2])^(n+1)
      let C : Subgroup G :=
        { carrier := {x | ∀ y, m ∣ t (x*y) - t y}
          one_mem' := by simp
          mul_mem' := by
            intro x y hx hy z
            rw [mul_assoc, ← sub_add_sub_cancel (t (x * (y*z))) (t (y*z)) (t z)]
            exact dvd_add (hx (y*z)) (hy z)
          inv_mem' := by
            intro x hx y
            simpa using dvd_neg.mpr (hx (x⁻¹*y)) }
      have sq (x : G) : x ^ 2 ∈ C := by
        intro y
        have e := ht.skein x (x*y)
        rw [inv_mul_cancel_left] at e
        rw [pow_two, mul_assoc,
          show t (x*(x*y)) - t y = t x * (t (x*y) - 2) +
            2 * ((t x - 2) - (t y - 2)) by linear_combination e]
        dsimp only [m]
        rw [pow_succ']
        exact dvd_add (mul_dvd_mul (even x) (ih _))
          (mul_dvd_mul (dvd_refl _) (dvd_sub (ih x) (ih y)))
      have hall : ∀ x : G, x ∈ C := by
        refine whole_of_commutators C ?_
        intro x y
        rw [show x*y*x⁻¹*y⁻¹ = x^2 * (x⁻¹*y)^2 * (y⁻¹)^2 by
          simp only [pow_two, mul_assoc, mul_inv_cancel_left]]
        exact C.mul_mem (C.mul_mem (sq x) (sq _)) (sq _)
      intro x
      have e := hall x 1
      rwa [mul_one, ht.one] at e
  apply PadicInt.ext_of_toZModPow.mp
  intro n
  rw [← sub_eq_zero, ← map_sub, ← RingHom.mem_ker, PadicInt.ker_toZModPow,
    Ideal.mem_span_singleton]
  exact div n g

#print axioms integral_two
end
end Springer.TraceLaw

namespace Springer
open Matrix
noncomputable section
variable {G : Type*} [Group G]

lemma complex_law (h : SpringerProperty G) (ρ : G →* CM 2) :
    TraceLaw (fun g => (ρ g).trace) := by
  constructor
  · norm_num [Matrix.trace, Matrix.diag, Fin.sum_univ_two]
  · intro x y
    simp only [map_mul, Matrix.trace_mul_comm (ρ x)]
  · intro x y
    have e := congrArg (fun a : CM 2 => a * ρ (x⁻¹ * y)) (ch_two (ρ x) (det_one h ρ x))
    rw [add_mul, one_mul, pow_two, mul_assoc, smul_mul_assoc, ← map_mul,
      mul_inv_cancel_left] at e
    simpa only [map_mul, Matrix.trace_add, Matrix.trace_smul, smul_eq_mul] using
      congrArg Matrix.trace e

lemma trace_not_constant (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (ht : ∀ g, (ρ g).trace = 2) : False := by
  obtain ⟨u, hu⟩ := hi ![1,0] ![0,1] (by intro e; simpa using congrFun e 0) (by intro e; simpa using congrFun e 1)
  have hne : ρ u ≠ 1 := by
    intro e
    simp [e, Fin.sum_univ_two] at hu
  obtain ⟨τ, a, he, h₀, h₁, h₂, hc, _, ha⟩ := adapted_basis h hi u hne (ht u)
  have eq : (τ (u * a)).trace - (τ a).trace = τ u 0 1 * τ a 1 0 := by
    simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two, h₀, h₁, h₂]
  rw [he.trace_eq, he.trace_eq, ht, ht, sub_self, ha, mul_one] at eq
  exact hc eq.symm

/-- In the irreducible representation of dimension two some rational trace
    has 2-adic norm strictly greater than one. No arithmeticity input. -/
theorem nonintegral_trace_two (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    ∃ g : G, ∃ q : ℚ, (q : ℂ) = (ρ g).trace ∧ 1 < ‖(q : ℚ_[2])‖ := by
  let _ := perfect h
  choose r hr using rational_trace h hi (by decide)
  have tl : TraceLaw r := by
    have hC := complex_law h ρ
    constructor
    · apply Rat.cast_injective (α := ℂ)
      rw [hr, Rat.cast_ofNat]
      exact hC.one
    · intro x y
      apply Rat.cast_injective (α := ℂ)
      rw [hr, hr]
      exact hC.cyclic x y
    · intro x y
      apply Rat.cast_injective (α := ℂ)
      rw [Rat.cast_add, Rat.cast_mul, hr, hr, hr, hr]
      exact hC.skein x y
  by_contra! hno
  let s : G → ℤ_[2] := fun g => ⟨(r g : ℚ_[2]), hno g _ (hr g)⟩
  have ts : TraceLaw s := by
    have tr := tl.map (Rat.castHom ℚ_[2])
    constructor
    · exact PadicInt.coe_inj.mp tr.one
    · exact fun x y => PadicInt.coe_inj.mp (tr.cyclic x y)
    · exact fun x y => PadicInt.coe_inj.mp (tr.skein x y)
  apply trace_not_constant h hi
  intro x
  have eq : (r x : ℚ_[2]) = 2 := PadicInt.coe_inj.mpr (ts.integral_two x)
  have e : r x = 2 := by exact_mod_cast eq
  rw [← hr, e, Rat.cast_ofNat]

#print axioms nonintegral_trace_two
end
end Springer

namespace Springer
open Matrix
noncomputable section
variable {G : Type*} [Group G]

/-- Successive squaring gives an explicit infinite family of distinct traces. -/
theorem infinite_traces (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    ∃ x : G, Function.Injective (fun n : ℕ => (ρ (x ^ (2 ^ n))).trace) := by
  obtain ⟨x, q, hx, hq⟩ := nonintegral_trace_two h hi
  choose r hr using rational_trace h hi (by decide)
  let f (n : ℕ) : ℚ_[2] := r (x ^ (2 ^ n))
  have h₀ : 1 < ‖f 0‖ := by
    have e : r x = q := Rat.cast_injective (α := ℂ) ((hr x).trans hx.symm)
    simpa [f, e] using hq
  have recf (n : ℕ) : f (n+1) = f n ^ 2 - 2 := by
    have e : r (x ^ (2^(n+1))) = r (x ^ (2^n)) ^ 2 - 2 := by
      apply Rat.cast_injective (α := ℂ)
      rw [Rat.cast_sub, Rat.cast_pow, Rat.cast_ofNat, hr, hr, pow_succ, pow_mul,
        map_pow ρ _ 2, pow_trace_two _ (det_one h ρ _)]
    simp only [f, e, Rat.cast_sub, Rat.cast_pow, Rat.cast_ofNat]
  have step (n : ℕ) (hn : 1 < ‖f n‖) : ‖f n‖ < ‖f (n+1)‖ := by
    have hs : ‖f n‖ < ‖f n‖^2 := by nlinarith
    have h₂ : ‖(2 : ℚ_[2])‖ ≤ 1 := by simpa using Padic.norm_int_le_one (p := 2) 2
    have he : ‖f (n+1) - f n ^ 2‖ < ‖f n ^ 2‖ := by
      rw [recf, sub_right_comm, sub_self, zero_sub, norm_neg, norm_pow]
      exact h₂.trans_lt (hn.trans hs)
    rw [Padic.norm_eq_of_norm_sub_lt_right he, norm_pow]
    exact hs
  have gt (n : ℕ) : 1 < ‖f n‖ := by
    induction n with
    | zero => exact h₀
    | succ n ih => exact ih.trans (step n ih)
  have mono : StrictMono (fun n => ‖f n‖) := strictMono_nat_of_lt_succ fun n => step n (gt n)
  refine ⟨x, fun i j hij => mono.injective ?_⟩
  have e : r (x^(2^i)) = r (x^(2^j)) := by
    apply Rat.cast_injective (α := ℂ)
    rw [hr, hr]
    exact hij
  simp only [f, e]

#print axioms infinite_traces
end
end Springer

namespace Springer
open Matrix
noncomputable section

/-! ## A finite test for the missing unipotent

The element being tested may vary with the depth.  We only bound the
denominator and the real value of its trace.  A single sufficiently deep
root then forces trace two. -/

namespace RootTest

def tower (s : ℚ) : ℕ → ℚ
  | 0 => s
  | k+1 => (tower s k)^2 - 2

lemma tower_den (s : ℚ) (k : ℕ) : (tower s k).den = s.den ^ (2^k) := by
  induction k with
  | zero => simp [tower]
  | succ k ih =>
    rw [tower, Rat.sub_ofNat_den, Rat.den_pow, ih, pow_succ (2 : ℕ) k, pow_mul]

lemma tower_above {s : ℚ} (hs : 3 ≤ s) (k : ℕ) : (k : ℚ) + 3 ≤ tower s k := by
  induction k with
  | zero => simpa [tower] using hs
  | succ k ih =>
    rw [tower, Nat.cast_succ]
    nlinarith [Nat.cast_nonneg (α := ℚ) k]

lemma tower_fixed (k : ℕ) : tower 2 k = 2 := by
  induction k with
  | zero => rfl
  | succ k ih => rw [tower, ih]; norm_num

lemma tower_shift (s : ℚ) (k : ℕ) : tower s (k+1) = tower (s^2 - 2) k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [tower, ih]; rfl

lemma cubic_integral (r : ℚ) (h : (r^3 - 3*r).den = 1) : r.den = 1 := by
  have d := Rat.add_den_dvd (r^3-3*r) (3*r)
  rw [sub_add_cancel, Rat.den_pow, h, one_mul] at d
  have d' := Rat.mul_den_dvd 3 r
  have le : r.den^3 ≤ r.den := Nat.le_of_dvd r.den_pos
    (d.trans (by simpa using d'))
  have hp := r.den_pos
  by_contra e
  have h₂ : 2 ≤ r.den := by omega
  nlinarith [Nat.mul_le_mul_right r.den (show 4 ≤ r.den^2 by nlinarith)]

/-- No rational cubic trace followed by deep squaring can have bounded
    denominator and bounded value unless the final trace is two. -/
theorem force_two (r : ℚ) (k : ℕ)
    (hd : (tower (r^3 - 3*r) (k+2)).den ≤ 2^(k+2))
    (hv : tower (r^3 - 3*r) (k+2) ≤ (k : ℚ) + 3) :
    tower (r^3 - 3*r) (k+2) = 2 := by
  let s := r^3 - 3*r
  have hs : s.den = 1 := by
    change (tower s (k+2)).den ≤ _ at hd
    rw [tower_den] at hd
    by_contra e
    have hp := s.den_pos
    have hg : 2 ≤ s.den := by omega
    exact (Nat.not_lt.mpr hd) (lt_of_lt_of_le (Nat.lt_two_pow_self)
      (Nat.pow_le_pow_left hg (2^(k+2))))
  have hr := cubic_integral r hs
  have he : (r.num : ℚ) = r := by simpa [hr] using Rat.num_div_den r
  have sb : -2 ≤ s ∧ s ≤ 2 := by
    by_contra! e
    have hz : (s.num : ℚ) = s := by simpa [hs] using Rat.num_div_den s
    have ha : 3 ≤ s^2 - 2 := by
      by_cases h : -2 ≤ s
      · have hh : (2 : ℤ) < s.num := by exact_mod_cast (show (2 : ℚ) < s.num by rw [hz]; exact e h)
        have hd' : (3 : ℚ) ≤ s.num := by exact_mod_cast (show (3 : ℤ) ≤ s.num by omega)
        nlinarith
      · have hh : s.num < (-2 : ℤ) := by exact_mod_cast (show (s.num : ℚ) < -2 by rw [hz]; linarith)
        have hd' : (s.num : ℚ) ≤ -3 := by exact_mod_cast (show s.num ≤ (-3 : ℤ) by omega)
        nlinarith
    have hbig := tower_above ha (k+1)
    change tower s (k+2) ≤ _ at hv
    rw [tower_shift s (k+1)] at hv
    rw [Nat.cast_succ] at hbig
    linarith
  have small : -2 ≤ r ∧ r ≤ 2 := by
    dsimp [s] at sb
    constructor
    · by_contra! hr'
      nlinarith [mul_neg_of_neg_of_pos (show r+2 < 0 by linarith)
        (show 0 < (r-1)^2 by nlinarith)]
    · by_contra! hr'
      nlinarith [mul_pos (show 0 < r-2 by linarith)
        (show 0 < (r+1)^2 by nlinarith)]
  have bounds : -2 ≤ r.num ∧ r.num ≤ 2 := by
    rw [← he] at small
    exact_mod_cast small
  have base : (s^2 - 2)^2 - 2 = 2 := by
    dsimp [s]
    rw [← he]
    obtain ⟨lo,up⟩ := bounds
    interval_cases r.num <;> norm_num
  change tower s (k+2) = 2
  rw [tower_shift s (k+1), tower_shift _ k, base, tower_fixed]

variable {G : Type*} [Group G]

lemma cube_trace (h : SpringerProperty G) (ρ : G →* CM 2) (g : G) :
    (ρ (g^3)).trace = (ρ g).trace^3 - 3 * (ρ g).trace := by
  have e := (complex_law h ρ).skein g (g^2)
  rw [show g⁻¹ * g^2 = g by group, show g * g^2 = g^3 by group, map_pow ρ g 2,
    pow_trace_two _ (det_one h ρ _)] at e
  linear_combination e

lemma trace_tower (h : SpringerProperty G) (ρ : G →* CM 2) (g : G)
    (s : ℚ) (hs : (s : ℂ) = (ρ g).trace) (k : ℕ) :
    (tower s k : ℂ) = (ρ (g^(2^k))).trace := by
  induction k with
  | zero => simpa [tower] using hs
  | succ k ih =>
    rw [tower, Rat.cast_sub, Rat.cast_pow, Rat.cast_ofNat, ih, pow_succ (2 : ℕ) k, pow_mul,
      map_pow ρ _ 2, pow_trace_two _ (det_one h ρ _)]

/-- One exact power equation and two explicit height bounds. -/
theorem deep_root_trace (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (g : G) (k : ℕ) (q : ℚ)
    (he : (q : ℂ) = (ρ (g^(3 * 2^(k+2)))).trace)
    (hd : q.den ≤ 2^(k+2)) (hv : q ≤ (k : ℚ) + 3) : q = 2 := by
  obtain ⟨r, hr⟩ := rational_trace h hi (by decide) g
  have hs : ((r^3 - 3*r : ℚ) : ℂ) = (ρ (g^3)).trace := by
    rw [cube_trace h, Rat.cast_sub, Rat.cast_mul, Rat.cast_pow, Rat.cast_ofNat, hr]
  have e : q = tower (r^3 - 3*r) (k+2) := by
    apply Rat.cast_injective (α := ℂ)
    rw [he, pow_mul, trace_tower h ρ _ _ hs]
  subst q
  exact force_two r k hd hv

#print axioms deep_root_trace
end RootTest
end
end Springer

namespace Springer
open Matrix
noncomputable section
namespace IntegralShears

def J : S := ⟨!![0,-1;1,0], by simp [Matrix.det_fin_two]⟩

variable {H : Subgroup S}

lemma neg_one_mem (h : U 1 ∈ H) : U (-1) ∈ H := by
  simpa using U_int_mem h (-1)

lemma joint (hu : U 1 ∈ H) {a : S} (ha : a ∈ H)
    (ha₀ : a 0 0 = 0) (ha₁ : a 1 0 = 1) : J ∈ H := by
  have hd := determinant a
  rw [ha₀, ha₁] at hd
  have hb : a 0 1 = -1 := by linarith
  have h : a * U (-1) = L * a := by
    apply Subtype.ext
    ext i j
    simp only [coord]
    fin_cases i <;> fin_cases j <;> simp [L,U,ha₀,ha₁,hb]
  have hl := H.mul_mem (H.mul_mem ha (neg_one_mem hu)) (H.inv_mem ha)
  rw [h, mul_inv_cancel_right] at hl
  have he : U (-1) * L * U (-1) = J := by
    apply Subtype.ext
    ext i j
    simp only [coord]
    fin_cases i <;> fin_cases j <;> norm_num [J, L, U]
  rw [← he]
  exact H.mul_mem (H.mul_mem (neg_one_mem hu) hl) (neg_one_mem hu)

lemma int_mem (h : U 1 ∈ H) (m : ℤ) : U (m : ℚ) ∈ H := by
  simpa using U_int_mem h m

lemma reciprocal_mem (hu : U 1 ∈ H) {q : ℚ} (hq : U q ∈ H) :
    U (1 / (q.den : ℚ)) ∈ H := by
  have hg : Int.gcd q.num (q.den : ℤ) = 1 := by
    simpa [Int.gcd_def] using q.reduced.gcd_eq_one
  let r := Int.gcdA q.num (q.den : ℤ)
  let s := Int.gcdB q.num (q.den : ℤ)
  have e : (1 : ℤ) = q.num * r + (q.den : ℤ) * s := by
    simpa [hg, r, s] using Int.gcd_eq_gcd_ab q.num (q.den : ℤ)
  have eq : (1 : ℚ) = q.num * (r : ℚ) + q.den * (s : ℚ) := by exact_mod_cast e
  have hd : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_ne_zero
  have hx : 1 / (q.den : ℚ) = (r : ℚ) * q + s := by
    conv_rhs => rw [← Rat.num_div_den q]
    field_simp
    linear_combination eq
  rw [hx, U_add]
  exact H.mul_mem (U_int_mem hq r) (int_mem hu s)

lemma root_mem (hu : U 1 ∈ H) (q : ℚ) (hq : U (q^2) ∈ H) : U q ∈ H := by
  have h := reciprocal_mem hu hq
  rw [Rat.den_pow, Nat.cast_pow] at h
  have hd : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_ne_zero
  have he : ((q.num * (q.den : ℤ) : ℤ) : ℚ) * (1 / (q.den : ℚ)^2) = q := by
    push_cast
    calc
      _ = (q.num : ℚ) / q.den := by field_simp
      _ = q := Rat.num_div_den q
  simpa only [he] using U_int_mem h (q.num * (q.den : ℤ))

lemma upper (hu : U 1 ∈ H) (g : S) (hg : g ∈ H) (hc : g 1 0 = 0) :
    U (g 0 0) ∈ H := by
  have hd : g 0 0 * g 1 1 = 1 := by simpa [hc] using determinant g
  have he : g * U 1 = U (g 0 0 ^ 2) * g := by
    apply Subtype.ext
    ext i j
    simp only [coord]
    fin_cases i <;> fin_cases j <;> simp [U, hc]
    linear_combination -g 0 0 * hd
  have hx := H.mul_mem (H.mul_mem hg hu) (H.inv_mem hg)
  rw [he, mul_inv_cancel_right] at hx
  exact root_mem hu _ hx

/-- Integer row operations make the lower entry zero. Running the
    Euclidean algorithm backwards recovers translations by both entries. -/
lemma first_col_aux (hu : U 1 ∈ H) (hj : J ∈ H) (d : ℚ)
    (n : ℕ) (a b : ℤ) (hb : b.natAbs = n) (g : S) (hg : g ∈ H)
    (h₀ : g 0 0 = a / d) (h₁ : g 1 0 = b / d) :
    U (g 0 0) ∈ H ∧ U (g 1 0) ∈ H := by
  induction n using Nat.strong_induction_on generalizing a b g with
  | ind n ih =>
    by_cases e : b = 0
    · have hz : g 1 0 = 0 := by simp [h₁, e]
      exact ⟨upper hu g hg hz, by rw [hz, U_zero]; exact H.one_mem⟩
    let z := a / b
    let f := J * (U ((-z : ℤ) : ℚ) * g)
    have hf := H.mul_mem hj (H.mul_mem (int_mem hu (-z)) hg)
    have f₀ : f 0 0 = (-b : ℤ) / d := by
      simp only [f, coord]
      simp [J, U, h₁, neg_div]
    have f₁ : f 1 0 = ((a % b : ℤ) : ℚ) / d := by
      simp only [f, coord]
      rw [Int.emod_def]
      simp [J, U, h₀, h₁, z]
      ring
    have lt : (a % b).natAbs < n := by
      have hp := Int.emod_nonneg a e
      have hl := Int.emod_lt a e
      omega
    obtain ⟨hx,hy⟩ := ih _ lt (-b) (a%b) rfl f hf f₀ f₁
    rw [f₀] at hx
    rw [f₁] at hy
    have hby : U (g 1 0) ∈ H := by simpa [h₁, neg_div] using U_int_mem hx (-1)
    refine ⟨?_, hby⟩
    have eq : g 0 0 = ((a%b : ℤ) : ℚ) / d + (z : ℚ) * g 1 0 := by
      rw [h₀, h₁, Int.emod_def]
      simp only [z, Int.cast_sub, Int.cast_mul]
      ring
    rw [eq, U_add]
    exact H.mul_mem hy (U_int_mem hby z)

lemma first_col (hu : U 1 ∈ H) (hj : J ∈ H) (g : S) (hg : g ∈ H) :
    U (g 0 0) ∈ H ∧ U (g 1 0) ∈ H := by
  let x := g 0 0
  let y := g 1 0
  have hx : (x.den : ℚ) ≠ 0 := by exact_mod_cast x.den_ne_zero
  have hy : (y.den : ℚ) ≠ 0 := by exact_mod_cast y.den_ne_zero
  apply first_col_aux hu hj ((x.den : ℚ) * y.den) _
    (x.num * (y.den : ℤ)) (y.num * (x.den : ℤ)) rfl g hg
  · change x = _
    push_cast
    symm
    calc
      _ = (x.num : ℚ) / x.den := by field_simp
      _ = x := Rat.num_div_den x
  · change y = _
    push_cast
    symm
    calc
      _ = (y.num : ℚ) / y.den := by field_simp
      _ = y := Rat.num_div_den y

lemma entries (hu : U 1 ∈ H) (hj : J ∈ H) (g : S) (hg : g ∈ H)
    (i j : Fin 2) : U (g i j) ∈ H := by
  have fc (a : S) (ha : a ∈ H) : U (a i 0) ∈ H := by
    fin_cases i
    · exact (first_col hu hj a ha).1
    · exact (first_col hu hj a ha).2
  fin_cases j
  · exact fc g hg
  · have h := fc (g * J) (H.mul_mem hg hj)
    rw [coord] at h
    simpa [J] using h

#print axioms entries
end IntegralShears
end
end Springer

namespace Springer.IntegralShears
open Matrix
noncomputable section
variable {G : Type*} [Group G] {H : Subgroup S}

lemma down (hu : U 1 ∈ H) (hj : J ∈ H) (p : ℕ) (hp : 0 < p)
    (hr : U (1 / (p : ℚ)) ∈ H) (x : ℚ) (hx : U x ∈ H) :
    U (x / p) ∈ H := by
  let t : ℚ := p
  have ht : t ≠ 0 := by dsimp [t]; exact_mod_cast hp.ne'
  have hm : U t ∈ H := by simpa [t] using int_mem hu p
  let b := U (1/t) * J * U t * J * U (1/t) * J
  have hb : b ∈ H := H.mul_mem (H.mul_mem
    (H.mul_mem (H.mul_mem (H.mul_mem hr hj) hm) hj) hr) hj
  have e : b * U x = U (x / t^2) * b := by
    apply Subtype.ext
    ext i j
    simp only [b, coord]
    fin_cases i <;> fin_cases j <;> simp [U,J,ht]
    field_simp
  have hm' := H.mul_mem (H.mul_mem hb hx) (H.inv_mem hb)
  rw [e, mul_inv_cancel_right] at hm'
  have h := U_int_mem hm' (p : ℤ)
  rw [Int.cast_natCast, show (p : ℚ) * (x / t^2) = x / t by
    change t * (x / t^2) = _
    field_simp] at h
  exact h

lemma all_shears (hu : U 1 ∈ H) (hj : J ∈ H)
    (hr : ∀ p : ℕ, Nat.Prime p → U (1 / (p : ℚ)) ∈ H) :
    ∀ x : ℚ, U x ∈ H := by
  have unit (n : ℕ) (hn : 0 < n) : U (1 / (n : ℚ)) ∈ H := by
    induction n using Nat.strong_induction_on with
    | ind n ih =>
      by_cases e : n = 1
      · simpa [e] using hu
      obtain ⟨p, hp, hpn⟩ := Nat.exists_prime_and_dvd e
      obtain ⟨m, rfl⟩ := hpn
      have hm : 0 < m := by by_contra! hz; simp [show m = 0 by omega] at hn
      have lt : m < p * m := by simpa using Nat.mul_lt_mul_of_pos_right hp.one_lt hm
      have h := down hu hj p hp.pos (hr p hp) _ (ih m lt hm)
      have he : 1 / ((p * m : ℕ) : ℚ) = 1 / (m : ℚ) / (p : ℚ) := by
        simp only [Nat.cast_mul, div_eq_mul_inv, _root_.mul_inv_rev]; ring
      rw [he]
      exact h
  intro x
  have h := U_int_mem (unit x.den x.den_pos) x.num
  rwa [← mul_div_assoc, mul_one, Rat.num_div_den] at h

/-- A proper overgroup of the two integral generators gives a nontrivial
    representation on a two-dimensional vector space over a finite field. -/
theorem full_of_no_reduction (φ : G →* S) (hu : U 1 ∈ φ.range) (hj : J ∈ φ.range)
    (hfinite : ∀ (p : ℕ) [Fact (Nat.Prime p)]
      (f : G →* Matrix (Fin 2) (Fin 2) (ZMod p)) (g : G), f g = 1) :
    Function.Surjective φ := by
  apply MonoidHom.range_eq_top.mp
  apply generate φ.range _ J hj (show (1 : ℚ) ≠ 0 from one_ne_zero)
  apply all_shears hu hj
  intro p hp
  let _ : Fact (Nat.Prime p) := ⟨hp⟩
  by_contra hn
  have integral (g : G) (i j : Fin 2) : ‖((φ g i j : ℚ) : ℚ_[p])‖ ≤ 1 := by
    apply Padic.norm_rat_le_one
    intro h
    have ht := reciprocal_mem hu (entries hu hj (φ g) ⟨g,rfl⟩ i j)
    obtain ⟨m,hm⟩ := h
    have hm' : (m : ℚ) ≠ 0 := by
      have hx := (φ g i j).den_ne_zero
      rw [hm] at hx
      exact_mod_cast (right_ne_zero_of_mul hx)
    have hp' : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne_zero
    have h' := U_int_mem ht (m : ℤ)
    rw [Int.cast_natCast, hm, Nat.cast_mul, show (m : ℚ) * (1 / (p * (m : ℚ))) =
      1 / (p : ℚ) by field_simp] at h'
    exact hn h'
  let A (g : G) : Matrix (Fin 2) (Fin 2) ℤ_[p] :=
    Matrix.of (fun i j => ⟨(φ g i j : ℚ_[p]), integral g i j⟩)
  have coeA (g : G) (i j : Fin 2) : (A g i j : ℚ_[p]) = (φ g i j : ℚ_[p]) := rfl
  let ψ : G →* Matrix (Fin 2) (Fin 2) ℤ_[p] :=
    { toFun := A
      map_one' := by
        ext i j
        rw [coeA, map_one]
        by_cases e : i = j <;> simp [Matrix.one_apply, e]
      map_mul' := by
        intro a b
        ext i j
        rw [coeA, map_mul, coord, Matrix.mul_apply, Fin.sum_univ_two]
        simp only [PadicInt.coe_add, PadicInt.coe_mul, coeA, Rat.cast_add, Rat.cast_mul] }
  let f : G →* Matrix (Fin 2) (Fin 2) (ZMod p) :=
    (PadicInt.toZMod (p := p)).mapMatrix.toMonoidHom.comp ψ
  obtain ⟨g,hg⟩ := hu
  have eq : A g 0 1 = 1 := by
    apply PadicInt.coe_inj.mp
    rw [coeA,hg]
    simp [U]
  have he := congrArg (fun X : Matrix (Fin 2) (Fin 2) (ZMod p) => X 0 1)
    (hfinite p f g)
  change PadicInt.toZMod (A g 0 1) = (1 : Matrix (Fin 2) (Fin 2) (ZMod p)) 0 1 at he
  simp [eq] at he

#print axioms full_of_no_reduction
end
end Springer.IntegralShears

namespace Springer
open Matrix hiding J
open IntegralShears
noncomputable section
variable {G : Type*} [Group G]

/-- The second equation certifies nontriviality, transversality and
    the unit shear parameter in the basis (v, ρ(a)v) simultaneously. -/
def UnitPair (ρ : G →* CM 2) : Prop :=
  ∃ u a : G, (ρ u).trace = 2 ∧ (ρ (u*a)).trace - (ρ a).trace = 1

lemma integral_form (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (hp : UnitPair ρ) : ∃ φ : G →* S, U 1 ∈ φ.range ∧ J ∈ φ.range := by
  obtain ⟨u,a,ht,hd⟩ := hp
  have hn : ρ u ≠ 1 := by
    intro e
    rw [map_mul,e,one_mul,sub_self] at hd
    exact zero_ne_one hd
  obtain ⟨σ,_,he,h₀,h₁,h₂,hc,_,_⟩ := adapted_basis h hi u hn ht
  have eq : σ u 0 1 * σ a 1 0 = 1 := by
    rw [← he.trace_eq, ← he.trace_eq a, map_mul] at hd
    simpa [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two,
      h₀,h₁,h₂,add_assoc,add_comm,add_left_comm] using hd
  let P : CM 2 := !![1, σ a 0 0; 0, σ a 1 0]
  have hu : IsUnit P.det := by
    simpa [P, Matrix.det_fin_two, isUnit_iff_ne_zero] using right_ne_zero_of_mul_eq_one eq
  let τ := conjugated σ P hu
  have he' : Equivalent σ τ :=
    ⟨P⁻¹, P, Matrix.nonsing_inv_mul _ hu, Matrix.mul_nonsing_inv _ hu, fun _ => rfl⟩
  have ht' (g : G) : ∃ q : ℚ, (q : ℂ) = (τ g).trace := by
    rw [he'.trace_eq, he.trace_eq]
    exact rational_trace h hi (by decide) g
  have hP : σ u * P = P * !![1,1;0,1] := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [P, Matrix.mul_apply, Fin.sum_univ_two, h₀,h₁,h₂,eq,add_comm]
  have eu : τ u = !![1,1;0,1] := by
    change P⁻¹ * σ u * P = _
    rw [mul_assoc, hP, ← mul_assoc, Matrix.nonsing_inv_mul _ hu, one_mul]
  have ea (i : Fin 2) : τ a i 0 = (1 : CM 2) i 1 := by
    have e (j : Fin 2) : (σ a * P) j 0 = P j 1 := by
      fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two, P]
    change (P⁻¹ * σ a * P) i 0 = _
    rw [mul_assoc, ← Matrix.nonsing_inv_mul P hu]
    change (∑ j, P⁻¹ i j * (σ a * P) j 0) = ∑ j, P⁻¹ i j * P j 1
    simp only [e]
  have ea₀ : τ a 0 0 = 0 := by simpa using ea 0
  have ea₁ : τ a 1 0 = 1 := by simpa using ea 1
  obtain ⟨φ,hφ⟩ := descend_entries h τ
    (entries_from_traces τ ht' u a (by simp [eu]) (by simp [eu]) (by simp [eu])
      (by simp [eu]) ea₀ ea₁)
  rw [← hφ] at eu ea₀ ea₁
  simp only [complexify_entry] at ea₀ ea₁
  have hum : U 1 ∈ φ.range := by
    refine ⟨u, Subtype.ext ?_⟩
    ext i j
    have e := congrArg (fun X : CM 2 => X i j) eu
    simp only [complexify_entry] at e
    fin_cases i <;> fin_cases j <;> simp [U] at e ⊢ <;> exact_mod_cast e
  exact ⟨φ, hum, joint hum (a := φ a) ⟨a,rfl⟩ (by exact_mod_cast ea₀) (by exact_mod_cast ea₁)⟩

theorem pair_of_quotient (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (hq : ∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) : UnitPair ρ := by
  obtain ⟨φ,e,hs⟩ := surjective_form_of_powers h hi (powers_of_quotient h hi hq)
  obtain ⟨u,hu⟩ := hs (U 1)
  obtain ⟨a,ha⟩ := hs J
  refine ⟨u,a,?_,?_⟩
  · rw [← e.trace_eq, complexify_trace, hu]
    norm_num [U,Matrix.trace,Matrix.diag,Fin.sum_univ_two]
  · rw [← e.trace_eq, ← e.trace_eq a, complexify_trace, complexify_trace, map_mul, hu, ha]
    rw [show (U 1 * J).val = (U 1).val * J.val from rfl]
    norm_num [U,J,Matrix.trace,Matrix.diag,Matrix.mul_apply,Fin.sum_univ_two]

#print axioms integral_form
#print axioms pair_of_quotient
end
end Springer

namespace Springer.Powers
open Matrix hiding J
open IntegralShears
noncomputable section
variable {G : Type*} [Group G]

/-! ## Symmetric powers in the case of an integral pair

The two integral generators let us perform interpolation on the vectors
(x^i y^(n-i))_i using only nonnegative integer parameters. -/

abbrev I (n : ℕ) := Fin (n+1)

def V (n : ℕ) (x y : ℂ) (i : I n) := x^i.val * y^(n-i.val)

lemma vanish {n : ℕ} (b : I n → ℂ) (h : ∀ m : ℕ, ∑ i, b i * (m : ℂ)^i.val = 0) :
    b = 0 := by
  refine Matrix.eq_zero_of_forall_index_sum_mul_pow_eq_zero
    (f := fun j : I n => (j.val : ℂ)) ?_ (fun j => h j.val)
  intro i j hij
  exact Fin.ext (by dsimp only at hij; exact_mod_cast hij)

lemma test {n : ℕ} {b d : I n → ℂ}
    (h : ∀ x y, ∑ i, b i * V n x y i = ∑ i, d i * V n x y i) : b = d := by
  apply sub_eq_zero.mp
  apply vanish
  intro m
  simpa [V,sub_mul,Finset.sum_sub_distrib,sub_eq_zero] using h m 1

def term (r : ℕ) (a b : ℂ) (i : I r) :=
  a ^ i.val * b ^ (r-i.val) * (r.choose i.val : ℂ)

lemma bin (a b x y : ℂ) (r : ℕ) : (a*x + b*y)^r =
    ∑ i : I r, term r a b i * V r x y i := by
  rw [add_pow, ← Fin.sum_univ_eq_sum_range]
  apply Finset.sum_congr rfl
  intro i _
  simp only [V, term, mul_pow]
  ring

lemma expand (n : ℕ) (i : I n) (a b c d : ℂ) :
    ∃ w : I n → ℂ, ∀ x y : ℂ, ∑ j, w j * V n x y j =
      V n (a*x+b*y) (c*x+d*y) i := by
  let idx (k : I i.val) (l : I (n-i.val)) : I n := ⟨k.val+l.val, by omega⟩
  refine ⟨fun j => ∑ k, ∑ l, if idx k l = j then
    term i.val a b k * term (n-i.val) c d l else 0, ?_⟩
  intro x y
  change _ = (a*x+b*y)^i.val * (c*x+d*y)^(n-i.val)
  rw [bin, bin]
  simp only [Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro k _
  rw [Finset.sum_comm, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro l _
  simp only [ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
  have ee : n - (k.val+l.val) = i.val - k.val + (n-i.val-l.val) := by omega
  simp only [V, idx, ee, pow_add]
  ring

def mat (n : ℕ) (A : CM 2) : CM (n+1) :=
  Matrix.of (fun i => Classical.choose (expand n i (A 0 0) (A 0 1) (A 1 0) (A 1 1)))

lemma act (n : ℕ) (A : CM 2) (x y : ℂ) :
    mat n A *ᵥ V n x y = V n (A 0 0*x + A 0 1*y) (A 1 0*x + A 1 1*y) := by
  funext i
  exact Classical.choose_spec (expand n i (A 0 0) (A 0 1) (A 1 0) (A 1 1)) x y

lemma check_mat {n : ℕ} {A B : CM (n+1)}
    (h : ∀ x y, A *ᵥ V n x y = B *ᵥ V n x y) : A = B := by
  ext i j
  exact congrFun (test (b := A i) (d := B i) (fun x y => congrFun (h x y) i)) j

def sym (n : ℕ) (ρ : G →* CM 2) : G →* CM (n+1) where
  toFun g := mat n (ρ g)
  map_one' := by
    apply check_mat
    intro x y
    rw [act, map_one, Matrix.one_mulVec]
    simp
  map_mul' := by
    intro a b
    apply check_mat
    intro x y
    rw [← Matrix.mulVec_mulVec, act, act, act, map_mul]
    simp only [Matrix.mul_apply, Fin.sum_univ_two]
    congr 1 <;> ring

lemma weights (n : ℕ) :
    ∃ w : I n → ℂ, ∀ i : I n, ∑ j, w j * (j.val : ℂ)^i.val =
      if i.val = n then 1 else 0 := by
  let W : (I n → ℂ) →ₗ[ℂ] (I n → ℂ) :=
    { toFun := fun w i => ∑ j, w j * (j.val : ℂ)^i.val
      map_add' := by intro a b; funext i; simp [add_mul, Finset.sum_add_distrib]
      map_smul' := by intro a b; funext i; simp [Finset.mul_sum,mul_assoc] }
  have inj : Function.Injective W := by
    apply (injective_iff_map_eq_zero W).mpr
    intro v hv
    refine Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero
      (f := fun j : I n => (j.val : ℂ)) ?_ (fun i => congrFun hv i)
    intro i j hij
    exact Fin.ext (by dsimp only at hij; exact_mod_cast hij)
  obtain ⟨w,hw⟩ := LinearMap.surjective_of_injective inj
    (fun i : I n => if i.val = n then (1 : ℂ) else 0)
  exact ⟨w, fun i => congrFun hw i⟩

lemma moment (n : ℕ) (w : I n → ℂ)
    (hw : ∀ i : I n, ∑ j, w j * (j.val : ℂ)^i.val = if i.val = n then 1 else 0)
    (i : I n) (x y : ℂ) :
    ∑ j, w j * V n (x+(j.val : ℂ)*y) y i = V n 1 0 i * V n x y 0 := by
  have eq (j : I n) : V n (x+(j.val : ℂ)*y) y i =
      (∑ k : I i.val, term i.val y x k * (j.val : ℂ)^k.val) * y^(n-i.val) := by
    simp only [V]
    have e := bin y x (j.val : ℂ) 1 i.val
    simp only [V, one_pow, mul_one] at e
    rw [mul_comm (j.val : ℂ), add_comm, e]
  simp only [eq, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  have aux (k : I i.val) :
      ∑ j, w j * (term i.val y x k * (j.val : ℂ)^k.val * y^(n-i.val)) =
      term i.val y x k * y^(n-i.val) * (if k.val = n then 1 else 0) := by
    let l : I n := ⟨k.val, by omega⟩
    rw [← show (∑ j, w j * (j.val : ℂ)^k.val) =
      (if k.val = n then 1 else 0) from hw l, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    ring
  simp only [aux]
  by_cases e : i.val = n
  · let z : I i.val := ⟨n,by omega⟩
    rw [Finset.sum_eq_single z]
    · simp [term,V,z,e]
    · intro b _ hb
      simp [show b.val ≠ n from fun he => hb (Fin.ext he)]
    · simp
  · have ez (k : I i.val) : k.val ≠ n := by omega
    simp [ez,V,zero_pow (show n-i.val ≠ 0 by omega)]

end
end Springer.Powers

namespace Springer.Powers
open Matrix hiding J
open IntegralShears
noncomputable section
variable {G : Type*} [Group G] {φ : G →* S}

lemma params (hu : U 1 ∈ φ.range) (m : ℕ) : U m ∈ φ.range := by
  simpa using int_mem hu m

lemma move_top (hu : U 1 ∈ φ.range) (hj : J ∈ φ.range) (n m : ℕ) :
    ∃ g : G, sym n (complexify φ) g *ᵥ V n 1 0 = V n m 1 := by
  obtain ⟨g,hg⟩ := φ.range.mul_mem (params hu m) hj
  refine ⟨g, ?_⟩
  change mat n (complexify φ g) *ᵥ _ = _
  rw [act]
  simp only [complexify_entry, hg, coord]
  simp [U,J]

lemma bottom (hu : U 1 ∈ φ.range) (hj : J ∈ φ.range) (n : ℕ)
    (v : I n → ℂ) (hv : v ≠ 0) :
    ∃ a : G, (sym n (complexify φ) a *ᵥ v) 0 ≠ 0 := by
  by_contra! he
  let b (i : I n) := (n.choose i.val : ℂ) * v i
  have hb : b = 0 := by
    apply vanish
    intro m
    obtain ⟨a,ha⟩ := φ.range.mul_mem (φ.range.mul_mem hj (int_mem hu (-(m : ℤ))))
      (φ.range.inv_mem hj)
    have h := congrArg (fun u : S => u * J) ha
    change φ a * J = J * U ((-(m : ℤ)) : ℚ) * J⁻¹ * J at h
    rw [inv_mul_cancel_right] at h
    have h₁ := congrArg (fun u : S => u 1 1) h
    have h₀ := congrArg (fun u : S => u 1 0) h
    simp only [coord] at h₁ h₀
    simp [U,J] at h₁ h₀
    have aa : φ a 1 0 = (m : ℚ) := by linarith
    have ab : φ a 1 1 = 1 := by linarith
    have row : (sym n (complexify φ) a) 0 = term n m 1 := by
      apply test
      intro x y
      have hx := congrFun (act n (complexify φ a) x y) 0
      rw [← bin]
      change (mat n (complexify φ a) *ᵥ V n x y) 0 = _
      rw [hx]
      simp [V, aa, ab]
    have eq := he a
    change ∑ j, sym n (complexify φ) a 0 j * v j = 0 at eq
    rw [row] at eq
    rw [← eq]
    apply Finset.sum_congr rfl
    intro j _
    simp only [term, b, one_pow]
    ring
  apply hv
  funext i
  have hpos : (n.choose i.val : ℂ) ≠ 0 := by
    exact_mod_cast (Nat.choose_pos (show i.val ≤ n by omega)).ne'
  exact (mul_eq_zero.mp (congrFun hb i : (n.choose i.val : ℂ) * v i = 0)).resolve_left hpos

lemma extract (hu : U 1 ∈ φ.range) (n : ℕ) :
    ∃ (w : I n → ℂ) (t : I n → G), ∀ v : I n → ℂ,
      ∑ j, w j • (sym n (complexify φ) (t j) *ᵥ v) = v 0 • V n 1 0 := by
  choose t ht using fun j : I n => params hu j.val
  obtain ⟨w,hw⟩ := weights n
  let A := sym n (complexify φ)
  let B : CM (n+1) := Matrix.of fun i l => ∑ j, w j * A (t j) i l
  have e (v : I n → ℂ) :
      B *ᵥ v = ∑ j, w j • (A (t j) *ᵥ v) := by
    funext i
    simp only [B, Matrix.of_apply, Matrix.mulVec, dotProduct, Finset.sum_mul,
      Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum, mul_assoc]
    rw [Finset.sum_comm]
  have eq : B = Matrix.of (fun i l => if l = (0 : I n) then V n 1 0 i else 0) := by
    apply check_mat
    intro x y
    rw [e]
    have hA (j : I n) : A (t j) *ᵥ V n x y = V n (x + (j.val : ℂ)*y) y := by
      change mat n (complexify φ (t j)) *ᵥ _ = _
      rw [act]
      simp [ht, U]
    funext i
    simp only [hA, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    rw [moment n w hw i x y]
    simp [Matrix.mulVec, dotProduct, ite_mul]
  refine ⟨w,t, fun v => ?_⟩
  change (∑ j, w j • (A (t j) *ᵥ v)) = _
  rw [← e,eq]
  funext i
  simp [Matrix.mulVec, dotProduct, mul_comm]

theorem irred (hu : U 1 ∈ φ.range) (hj : J ∈ φ.range) (n : ℕ) :
    Irred (sym n (complexify φ)) := by
  let A := sym n (complexify φ)
  intro v b hv hb
  by_contra! hn
  obtain ⟨a,ha⟩ := bottom hu hj n v hv
  obtain ⟨w,t,ht⟩ := extract hu n
  have hz (g : G) : b ⬝ᵥ (A g *ᵥ v) = 0 := hn g
  apply hb
  apply vanish
  intro m
  obtain ⟨g,hg⟩ := move_top hu hj n m
  have f : b ⬝ᵥ (A g *ᵥ ((A a *ᵥ v) 0 • V n 1 0)) = 0 := by
    rw [← ht (A a *ᵥ v), Matrix.mulVec_sum, dotProduct_sum]
    apply Finset.sum_eq_zero
    intro j _
    change b ⬝ᵥ (A g *ᵥ (w j • (A (t j) *ᵥ A a *ᵥ v))) = 0
    rw [Matrix.mulVec_smul, dotProduct_smul, Matrix.mulVec_mulVec, Matrix.mulVec_mulVec,
      ← map_mul, ← map_mul, hz, smul_zero]
  change A g *ᵥ V n 1 0 = _ at hg
  rw [Matrix.mulVec_smul, dotProduct_smul, hg, smul_eq_mul] at f
  simpa [dotProduct,V] using (mul_eq_zero.mp f).resolve_left ha

#print axioms irred
end
end Springer.Powers

namespace Springer
open Matrix hiding J
open IntegralShears
noncomputable section
variable {G : Type*} [Group G]

/-- Triviality in dimension one and the infinite orbit in each higher
    dimension exclude finite images of nontrivial irreducibles. -/
lemma finite_irred_trivial (h : SpringerProperty G) {φ : G →* S}
    (hu : U 1 ∈ φ.range) (hj : J ∈ φ.range)
    {n : ℕ} (hn : 0 < n) (σ : G →* CM n) (hi : Irred σ)
    {M : Type*} [Monoid M] [Finite M] (f : G →* M)
    (hf : ∀ x y, f x = f y → σ x = σ y) (g : G) : σ g = 1 := by
  cases n with
  | zero => omega
  | succ n =>
    by_cases e : n = 0
    · subst n
      have d := det_one h σ g
      rw [Matrix.det_fin_one] at d
      ext i j
      fin_cases i
      fin_cases j
      simpa using d
    let A := Powers.sym n (complexify φ)
    obtain ⟨P,Q,_,_,eq⟩ := (h (n+1) hn).2 σ A hi (Powers.irred hu hj n)
    choose t ht using Powers.move_top hu hj n
    have hinj : Function.Injective (fun m : ℕ => f (t m)) := by
      intro k l he
      have ha : A (t k) = A (t l) := by rw [eq, eq, hf _ _ he]
      have heq : Powers.V n k 1 = Powers.V n l 1 := by
        rw [← ht k, ← ht l]
        exact congrArg (fun X : CM (n+1) => X *ᵥ Powers.V n 1 0) ha
      have ee := congrFun heq (⟨1,by omega⟩ : Powers.I n)
      simpa [Powers.V] using ee
    let _ : Finite ℕ := Finite.of_injective _ hinj
    exact False.elim (not_finite ℕ)

namespace FiniteAction
variable {R : Type*} [Monoid R] [Finite R]

/-- Right translation on functions modulo constants. Choose representatives
    vanishing at the identity. -/
def D (f : G →* R) (g : G) : (R → ℂ) →ₗ[ℂ] (R → ℂ) where
  toFun v x := v (x * f g) - v (f g)
  map_add' := by intro a b; funext x; simp; ring
  map_smul' := by intro c a; funext x; simp [mul_sub]

omit [Finite R] in
lemma D_mul (f : G →* R) (x y : G) (v : R → ℂ) :
    D f (x*y) v = D f x (D f y v) := by
  funext z
  simp [D, mul_assoc]

def Good (f : G →* R) (W : Submodule ℂ (R → ℂ)) : Prop :=
  (∃ v ∈ W, v ≠ (0 : R → ℂ)) ∧ (∀ v ∈ W, v 1 = 0) ∧
  ∀ g v, v ∈ W → D f g v ∈ W

lemma least (f : G →* R) (r : R) (hr : r ≠ 1) :
    ∃ W, Good f W ∧ ∀ K, Good f K → K ≤ W → K = W := by
  classical
  let _ := Fintype.ofFinite R
  let L : Submodule ℂ (R → ℂ) :=
    { carrier := {v | v 1 = 0}
      zero_mem' := rfl
      add_mem' := by intro a b ha hb; exact (congrArg₂ (· + ·) ha hb).trans (zero_add _)
      smul_mem' := by intro a b hb; exact (congrArg (a • ·) hb).trans (smul_zero _) }
  have gl : Good f L := by
    refine ⟨⟨fun x => if x = r then 1 else 0, ?_, ?_⟩, fun _ h => h, ?_⟩
    · change (if (1 : R) = r then (1 : ℂ) else 0) = 0
      simp [Ne.symm hr]
    · intro h
      simpa using congrFun h r
    · intro g v _
      change v (1 * f g) - v (f g) = 0
      simp
  let p := fun n : ℕ => ∃ W, Good f W ∧ Module.finrank ℂ W = n
  have ex : ∃ n, p n := ⟨_,L,gl,rfl⟩
  obtain ⟨W,hw,hd⟩ := Nat.find_spec ex
  refine ⟨W,hw,fun K hk le => Submodule.eq_of_le_of_finrank_le le ?_⟩
  rw [hd]
  exact Nat.find_min' ex ⟨K,hk,rfl⟩

omit [Finite R] in
lemma fixed_zero [Group.IsPerfect G] (f : G →* R) (hs : Function.Surjective f)
    (v : R → ℂ) (hz : v 1 = 0) (hv : ∀ g, D f g v = v) : v = 0 := by
  have add (x y : G) : v (f (x*y)) = v (f x) + v (f y) := by
    rw [map_mul]
    exact sub_eq_iff_eq_add.mp (congrFun (hv y) (f x))
  have neg (x : G) : v (f x⁻¹) = -v (f x) := by
    have e := add x⁻¹ x
    rw [inv_mul_cancel, map_one, hz] at e
    linear_combination -e
  let K : Subgroup G :=
    { carrier := {g | v (f g) = 0}
      one_mem' := by change v (f 1) = 0; rw [map_one,hz]
      mul_mem' := by intro x y hx hy; exact (add x y).trans ((congrArg₂ (· + ·) hx hy).trans (zero_add _))
      inv_mem' := by intro x hx; exact (neg x).trans ((congrArg Neg.neg hx).trans neg_zero) }
  have hall : ∀ g, g ∈ K := by
    apply whole_of_commutators
    intro x y
    change v (f _) = 0
    rw [add,add,add,neg,neg]
    ring
  funext x
  obtain ⟨g,rfl⟩ := hs x
  exact hall g

end FiniteAction
end
end Springer

namespace Springer.FiniteAction
open Matrix hiding J
open IntegralShears
noncomputable section
variable {G : Type*} [Group G] {R : Type*} [Monoid R] [Finite R]

/-- Turn the action on a minimal nonzero subspace into a matrix
    representation in the sense of the original uniqueness hypothesis. -/
lemma no_surjection_of_triviality (h : SpringerProperty G) (f : G →* R)
    (htriv : ∀ {n : ℕ}, 0 < n → ∀ σ : G →* CM n, Irred σ →
      (∀ x y, f x = f y → σ x = σ y) → ∀ g, σ g = 1)
    (hs : Function.Surjective f) (r : R) : r = 1 := by
  classical
  let _ := perfect h
  let _ := Fintype.ofFinite R
  by_contra hr
  obtain ⟨W,⟨⟨v,hv,hne⟩, hz, stable⟩, minimal⟩ := least f r hr
  let n := Module.finrank ℂ W
  have hn : 0 < n := Module.finrank_pos_iff_exists_ne_zero.mpr
    ⟨⟨v,hv⟩, fun e => hne (congrArg Subtype.val e)⟩
  let e : W ≃ₗ[ℂ] (Fin n → ℂ) := (Module.finBasis ℂ W).equivFun
  let T (g : G) : W →ₗ[ℂ] W := (D f g).restrict (fun w hw => stable g w hw)
  let M (g : G) := LinearMap.toMatrix'
    (e.toLinearMap.comp ((T g).comp e.symm.toLinearMap))
  have act (g : G) (w : W) : M g *ᵥ e w = e (T g w) := by
    simp [M]
  have me (A B : CM n) (ha : ∀ w : W, A *ᵥ e w = B *ᵥ e w) : A = B := by
    apply Matrix.mulVecLin_injective
    apply LinearMap.ext
    intro x
    obtain ⟨w,rfl⟩ := e.surjective x
    exact ha w
  have tm (x y : G) (w : W) : T (x*y) w = T x (T y w) :=
    Subtype.ext (D_mul f x y w.val)
  let σ : G →* CM n :=
    { toFun := M
      map_one' := by
        apply me
        intro w
        rw [act, Matrix.one_mulVec]
        apply congrArg e
        apply Subtype.ext
        change D f 1 w.val = w.val
        funext a
        simp [D,hz w.val w.property]
      map_mul' := by
        intro x y
        apply me
        intro w
        rw [act, ← Matrix.mulVec_mulVec, act, act, tm] }
  have hi : Irred σ := by
    intro z b hnz hnb
    by_contra! bad
    let K : Submodule ℂ (R → ℂ) :=
      { carrier := {w | ∃ u : W, u.val = w ∧ ∀ g, b ⬝ᵥ e (T g u) = 0}
        zero_mem' := ⟨0,rfl,by simp⟩
        add_mem' := by
          rintro _ _ ⟨a,rfl,ha⟩ ⟨c,rfl,hc⟩
          exact ⟨a+c,rfl,fun g => by rw [map_add,map_add,dotProduct_add,ha,hc,zero_add]⟩
        smul_mem' := by
          rintro d _ ⟨a,rfl,ha⟩
          exact ⟨d • a,rfl,fun g => by rw [map_smul,map_smul,dotProduct_smul,ha,smul_zero]⟩ }
    have le : K ≤ W := by
      rintro _ ⟨a,rfl,_⟩
      exact a.property
    have eq : K = W := by
      apply minimal K _ le
      refine ⟨⟨(e.symm z).val, ⟨e.symm z, rfl, ?_⟩, ?_⟩, fun w hw => hz w (le hw), ?_⟩
      · intro g
        rw [← act, e.apply_symm_apply]
        exact bad g
      · intro he
        have eq : e.symm z = 0 := Subtype.ext he
        exact hnz (e.symm.injective (eq.trans (map_zero _).symm))
      · rintro a _ ⟨u,rfl,ha⟩
        exact ⟨T a u, rfl, fun g => by rw [← tm]; exact ha (g*a)⟩
    have all (u : W) : b ⬝ᵥ e u = 0 := by
      have mem : u.val ∈ K := by rw [eq]; exact u.property
      obtain ⟨a,ha,he⟩ := mem
      have h₁ := he 1
      rw [← act, show M 1 = 1 from map_one σ, Matrix.one_mulVec,
        show a = u from Subtype.ext ha] at h₁
      exact h₁
    apply hnb
    funext i
    have he := all (e.symm (Pi.single i 1))
    simpa [dotProduct, Pi.single_apply] using he
  have fac (x y : G) (eq : f x = f y) : σ x = σ y := by
    apply me
    intro u
    change M x *ᵥ e u = M y *ᵥ e u
    rw [act,act]
    apply congrArg e
    apply Subtype.ext
    change D f x u.val = D f y u.val
    simp [D,eq]
  apply hne
  apply fixed_zero f hs v (hz v hv)
  intro g
  let u : W := ⟨v,hv⟩
  have ht : T g u = u := by
    apply e.injective
    rw [← act, show M g = 1 from htriv hn σ hi fac g,
      Matrix.one_mulVec]
  exact congrArg Subtype.val ht

lemma no_surjection (h : SpringerProperty G) {φ : G →* S}
    (hu : U 1 ∈ φ.range) (hj : J ∈ φ.range)
    (f : G →* R) (hs : Function.Surjective f) (r : R) : r = 1 :=
  no_surjection_of_triviality h f (fun hn σ hi => finite_irred_trivial h hu hj hn σ hi f) hs r

theorem no_finite_images (h : SpringerProperty G) {φ : G →* S}
    (hu : U 1 ∈ φ.range) (hj : J ∈ φ.range)
    (f : G →* R) (g : G) : f g = 1 := by
  exact congrArg Subtype.val (no_surjection h hu hj f.mrangeRestrict
    f.mrangeRestrict_surjective (f.mrangeRestrict g))

#print axioms no_finite_images
end
end Springer.FiniteAction

namespace Springer
open IntegralShears
noncomputable section
variable {G : Type*} [Group G]

/-- The finite trace test. No assumption on a rational form, a finite
    quotient, a commensurator or the growth exponent is needed here. -/
theorem quotient_iff_unit_pair (h : SpringerProperty G)
    {ρ : G →* CM 2} (hi : Irred ρ) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔ UnitPair ρ := by
  refine ⟨pair_of_quotient h hi,fun hp => ?_⟩
  obtain ⟨φ,hu,hj⟩ := integral_form h hi hp
  have hs : Function.Surjective φ := full_of_no_reduction φ hu hj
    (fun _ _ f g => FiniteAction.no_finite_images h hu hj f g)
  exact ⟨φ.ker, inferInstance, ⟨QuotientGroup.quotientKerEquivOfSurjective φ hs⟩⟩

#print axioms quotient_iff_unit_pair
end
end Springer

namespace Springer
open Matrix hiding J
open IntegralShears
noncomputable section
variable {G : Type*} [Group G]

/-- Even a single bounded-height power with unit trace difference suffices.
    This replaces the prescribed trace equality by two explicit inequalities. -/
theorem quotient_iff_power_test (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔
    ∃ (g a : G) (k : ℕ) (q : ℚ), (q : ℂ) = (ρ (g^(3*2^(k+2)))).trace ∧
      q.den ≤ 2^(k+2) ∧ q ≤ (k : ℚ) + 3 ∧
      (ρ (g^(3*2^(k+2)) * a)).trace - (ρ a).trace = 1 := by
  constructor
  · intro hq
    obtain ⟨φ,e,hs⟩ := surjective_form_of_powers h hi (powers_of_quotient h hi hq)
    obtain ⟨g,hg⟩ := hs (U (1/12))
    obtain ⟨a,ha⟩ := hs J
    have hh : φ (g^(3*2^(0+2))) = U 1 := by
      rw [map_pow,hg,U_nat]
      norm_num
    refine ⟨g,a,0,2,?_,by decide,by norm_num,?_⟩
    · rw [← e.trace_eq,complexify_trace,hh]
      norm_num [U,Matrix.trace,Matrix.diag,Fin.sum_univ_two]
    · rw [← e.trace_eq,← e.trace_eq a,complexify_trace,complexify_trace,map_mul,hh,ha]
      rw [show (U 1 * J).val = (U 1).val * J.val from rfl]
      norm_num [U,J,Matrix.trace,Matrix.diag,Matrix.mul_apply,Fin.sum_univ_two]
  · rintro ⟨g,a,k,q,he,hd,hv,ha⟩
    apply (quotient_iff_unit_pair h hi).mpr
    exact ⟨g^(3*2^(k+2)),a,by rw [← he, RootTest.deep_root_trace h hi g k q he hd hv, Rat.cast_ofNat],ha⟩

#print axioms quotient_iff_power_test
end
end Springer

namespace Springer
open Matrix
noncomputable section
namespace RootTest

/-- A square removes the possible sign of a root of a nontrivial shear. -/
lemma square_shear {y : S} {c : ℚ} (hc : c ≠ 0) (hy : y * U c = U c * y) :
    ∃ d : ℚ, y^2 = U d := by
  have h₀ := congrArg (fun a : S => a 0 0) hy
  have h₁ := congrArg (fun a : S => a 0 1) hy
  simp only [coord] at h₀ h₁
  have hz : y 1 0 = 0 := by
    change y 0 0 * 1 + y 0 1 * 0 = 1 * y 0 0 + c * y 1 0 at h₀
    exact (mul_eq_zero.mp (show c * y 1 0 = 0 by linear_combination -h₀)).resolve_left hc
  have he : y 0 0 = y 1 1 := by
    apply mul_right_cancel₀ hc
    change y 0 0 * c + y 0 1 * 1 = 1 * y 0 1 + c * y 1 1 at h₁
    linear_combination h₁
  have hd : y 1 1 * y 1 1 = 1 := by simpa [he,hz] using determinant y
  refine ⟨(y^2) 0 1,Subtype.ext ?_⟩
  ext i j
  rw [pow_two]
  simp only [coord]
  fin_cases i <;> fin_cases j <;> simp [U,hz,he,hd]

/-- A numerator no bigger than n can be absorbed by an n!-th root. -/
lemma multiplier (s : ℚ) (n : ℕ) (hp : 0 < s.num.natAbs) (hs : s.num.natAbs ≤ n) :
    ∃ j : ℤ, (j : ℚ) * s = (n.factorial : ℚ) := by
  obtain ⟨b,hb⟩ := Nat.dvd_factorial hp hs
  have h : ∃ a : ℤ, (n.factorial : ℤ) = s.num * a := by
    by_cases h₀ : 0 ≤ s.num
    · refine ⟨b, ?_⟩
      rw [hb, Nat.cast_mul, Int.natCast_natAbs, abs_of_nonneg h₀]
    · refine ⟨-(b : ℤ), ?_⟩
      rw [hb, Nat.cast_mul, Int.natCast_natAbs, abs_of_neg (lt_of_not_ge h₀)]
      ring
  obtain ⟨a,ha⟩ := h
  have he : (n.factorial : ℚ) = (s.num : ℚ) * (a : ℚ) := by exact_mod_cast ha
  have hd : (s.den : ℚ) ≠ 0 := by exact_mod_cast s.den_ne_zero
  refine ⟨a * (s.den : ℤ), ?_⟩
  push_cast
  conv_lhs =>
    rhs
    rw [← Rat.num_div_den s]
  rw [he]
  field_simp

variable {G : Type*} [Group G]

lemma difference {ρ : G →* CM 2} {φ : G →* S} (e : Equivalent ρ (complexify φ))
    (u a : G) {c : ℚ} (hu : φ u = U c) :
    (ρ (u*a)).trace - (ρ a).trace = ((c * φ a 1 0 : ℚ) : ℂ) := by
  rw [← e.trace_eq,← e.trace_eq a,complexify_trace,complexify_trace,map_mul,hu]
  rw [show (U c * φ a).val = (U c).val * (φ a).val from rfl]
  simp [U, Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two]

/-- Extract a unit pair from a trace-two element with one sufficiently
    divisible root. The root is only required in the image. -/
theorem pair_of_root (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (u a z : G) (n : ℕ) (s : ℚ) (ht : (ρ u).trace = 2)
    (hz : ρ (z^(2*n.factorial)) = ρ u)
    (hs : (s : ℂ) = (ρ (u*a)).trace - (ρ a).trace)
    (hp : 0 < s.num.natAbs) (hb : s.num.natAbs ≤ n) :
    UnitPair ρ := by
  have hn : ρ u ≠ 1 := by
    intro he
    rw [map_mul,he,one_mul,sub_self] at hs
    have he' : s = 0 := by exact_mod_cast hs
    simp [he'] at hp
  obtain ⟨φ,_,c,e,hc,hu,_⟩ := rational_form_of_unipotent h hi u hn ht
  have hh := (eq_in_form e _ _).mp hz
  rw [hu,map_pow] at hh
  have hcom : φ z * U c = U c * φ z := by
    rw [← hh, ← pow_succ', ← pow_succ]
  obtain ⟨d,hd⟩ := square_shear hc hcom
  rw [pow_mul,hd,U_nat] at hh
  have hc' : (n.factorial : ℚ) * d = c := congrArg (fun y : S => y 0 1) hh
  rw [difference e u a hu] at hs
  have hs' : s = c * φ a 1 0 := Rat.cast_injective (α := ℂ) hs
  obtain ⟨j,hj⟩ := multiplier s n hp hb
  have hm : U d ∈ φ.range := ⟨z^2, by rw [map_pow,hd]⟩
  obtain ⟨v,hv⟩ := U_int_mem hm j
  refine ⟨v,a,?_,?_⟩
  · rw [← e.trace_eq,complexify_trace,hv]
    norm_num [U,Matrix.trace,Matrix.diag,Fin.sum_univ_two]
  · have eq : (j : ℚ) * d * φ a 1 0 = 1 := by
      apply mul_left_cancel₀ (show (n.factorial : ℚ) ≠ 0 by positivity)
      rw [mul_one]
      calc
        _ = (j : ℚ) * ((n.factorial * d) * φ a 1 0) := by ring
        _ = n.factorial := by rw [hc',← hs',hj]
    rw [difference e v a hv,eq,Rat.cast_one]

/-- Nonidentity in the image and divisibility there, without a preferred
    basis, prescribed eigenvalues or a hypothesis on the conjugators. -/
def HasAllRoots (ρ : G →* CM 2) : Prop :=
  ∃ u : G, ρ u ≠ 1 ∧ ∀ m : ℕ, 0 < m → ∃ z : G, ρ (z^m) = ρ u

/-- Only two size bounds on a trace and a bound on the absolute numerator
    of a nonzero difference. No prescribed trace values. -/
def SmallPower (ρ : G →* CM 2) : Prop :=
  ∃ (g a : G) (n : ℕ) (q s : ℚ),
    let u := (g^(2*n.factorial))^(3*2^(n+2))
    (q : ℂ) = (ρ u).trace ∧ (s : ℂ) = (ρ (u*a)).trace - (ρ a).trace ∧
    q.den ≤ 2^(n+2) ∧ q ≤ (n : ℚ) + 3 ∧ 0 < s.num.natAbs ∧ s.num.natAbs ≤ n

theorem pair_of_small_power (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (hw : SmallPower ρ) : UnitPair ρ := by
  obtain ⟨g,a,n,q,s,he,hs,hd,hv,hp,hb⟩ := hw
  have ht := deep_root_trace h hi (g^(2*n.factorial)) n q he hd hv
  refine pair_of_root h hi _ a (g^(3*2^(n+2))) n s ?_ ?_ hs hp hb
  · rw [← he,ht,Rat.cast_ofNat]
  · rw [← pow_mul g (3*2^(n+2)), ← pow_mul g (2*n.factorial), mul_comm (3*2^(n+2))]

theorem small_power_of_roots (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (hw : HasAllRoots ρ) : SmallPower ρ := by
  obtain ⟨u,hn,hr⟩ := hw
  obtain ⟨q,hq⟩ := rational_trace h hi (by decide) u
  obtain ⟨k,hk⟩ := exists_nat_gt q
  let l := max k q.den
  have hd : q.den ≤ 2^(l+2) := by
    have hle : q.den ≤ l := le_max_right _ _
    exact le_trans (by omega : q.den ≤ l+2) (Nat.lt_two_pow_self.le)
  have hv : q ≤ (l : ℚ) + 3 := by
    have hle : (k : ℚ) ≤ l := by exact_mod_cast (show k ≤ l from le_max_left _ _)
    linarith
  obtain ⟨x,hx⟩ := hr (3*2^(l+2)) (by positivity)
  have ht : (ρ u).trace = 2 := by
    have hq' := deep_root_trace h hi x l q (by rw [hx,hq]) hd hv
    rw [← hq,hq',Rat.cast_ofNat]
  obtain ⟨φ,a,c,e,hc,hu,ha⟩ := rational_form_of_unipotent h hi u hn ht
  let n := c.num.natAbs
  have hp : 0 < n := by
    by_contra! hle
    have hz : c.num = 0 := by
      dsimp [n] at hle
      omega
    exact hc (by simpa [hz] using (Rat.num_div_den c).symm)
  obtain ⟨g,hg⟩ := hr (2*n.factorial * (3*2^(n+2))) (by positivity)
  rw [pow_mul g (2*n.factorial)] at hg
  refine ⟨g,a,n,2,c,?_,?_,?_,?_,hp,le_rfl⟩
  · rw [hg,ht,Rat.cast_ofNat]
  · rw [map_mul,hg,← map_mul,difference e u a hu,ha,mul_one]
  · exact Nat.succ_le_of_lt (show 0 < (2 : ℕ)^(n+2) by positivity)
  · linarith [Nat.cast_nonneg (α := ℚ) n]

theorem roots_of_quotient (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (hq : ∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) :
    HasAllRoots ρ := by
  obtain ⟨φ,e,hs⟩ := surjective_form_of_powers h hi (powers_of_quotient h hi hq)
  obtain ⟨u,hu⟩ := hs (U 1)
  refine ⟨u,?_,?_⟩
  · intro he
    have h1 := (eq_in_form e u 1).mp (by rw [map_one,he])
    rw [hu,map_one] at h1
    have hh := congrArg (fun y : S => y 0 1) h1
    norm_num [U] at hh
  · intro m hm
    obtain ⟨z,hz⟩ := hs (U (1/m))
    refine ⟨z, (eq_in_form e _ _).mpr ?_⟩
    have hn : (m : ℚ) ≠ 0 := by exact_mod_cast hm.ne'
    rw [map_pow,hz,hu,U_nat,mul_one_div,div_self hn]

end RootTest
open RootTest

variable {G : Type*} [Group G]

theorem quotient_iff_all_roots (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔ HasAllRoots ρ :=
  ⟨roots_of_quotient h hi,fun hw => (quotient_iff_unit_pair h hi).mpr
    (pair_of_small_power h hi (small_power_of_roots h hi hw))⟩

theorem quotient_iff_small_power (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔ SmallPower ρ :=
  ⟨fun hq => small_power_of_roots h hi (roots_of_quotient h hi hq),
   fun hw => (quotient_iff_unit_pair h hi).mpr (pair_of_small_power h hi hw)⟩

#print axioms quotient_iff_all_roots
#print axioms quotient_iff_small_power
end
end Springer

namespace Springer.Powers
open Matrix
noncomputable section
variable {G : Type*} [Group G]

/-!
## Symmetric powers without an assumption about unipotents

Use the element with infinitely many distinct traces of successive squares.
In an eigenbasis the ratios of the diagonal entries are pairwise distinct,
so Vandermonde interpolation separates the weight spaces.
-/

lemma conjugate_irred {ρ τ : G →* CM 2} (hi : Irred ρ) (e : Equivalent ρ τ) :
    Irred τ := by
  obtain ⟨P,Q,hp,hq,eq⟩ := e
  intro v b hv hb
  have hv' : Q *ᵥ v ≠ 0 := by
    intro ez
    have he := congrArg (P *ᵥ ·) ez
    rw [Matrix.mulVec_mulVec, hp, Matrix.one_mulVec, Matrix.mulVec_zero] at he
    exact hv he
  have hb' : b ᵥ* P ≠ 0 := by
    intro ez
    have he := congrArg (· ᵥ* Q) ez
    rw [Matrix.vecMul_vecMul, hp, Matrix.vecMul_one, Matrix.zero_vecMul] at he
    exact hb he
  obtain ⟨g,hg⟩ := hi _ _ hv' hb'
  refine ⟨g, ?_⟩
  change b ⬝ᵥ (τ g *ᵥ v) ≠ 0
  rw [eq, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec]
  exact hg

def diag2 (a b : ℂ) : CM 2 := !![a,0;0,b]

lemma diagonalize (X : CM 2) (hd : X.det = 1) (ht : X.trace ^ 2 ≠ 4) :
    ∃ (P : CM 2) (a b : ℂ), IsUnit P.det ∧ a*b = 1 ∧ X*P = P*diag2 a b := by
  obtain ⟨d,hd'⟩ := IsAlgClosed.exists_pow_nat_eq (X.trace^2 - 4) zero_lt_two
  have dd : d ≠ 0 := by
    intro ez
    apply ht
    rw [ez, zero_pow (by decide : 2 ≠ 0)] at hd'
    exact sub_eq_zero.mp hd'.symm
  let a := (X.trace+d)/2
  let b := (X.trace-d)/2
  have ab : a*b = 1 := by dsimp [a,b]; linear_combination -hd'/4
  have dif : b-a ≠ 0 := by
    intro e
    apply dd
    dsimp only [a,b] at e
    linear_combination -e
  have tr : X 0 0 + X 1 1 = a+b := by
    simp [a,b,Matrix.trace,Matrix.diag,Fin.sum_univ_two]; ring
  rw [Matrix.det_fin_two] at hd
  have cyc : ∃ r s : ℂ,
      (X 0 0*r + X 0 1*s)*s - (X 1 0*r + X 1 1*s)*r ≠ 0 := by
    by_contra! bad
    have e₁ := bad 1 0
    have e₂ := bad 0 1
    have e₃ := bad 1 1
    simp at e₁ e₂
    simp [e₁,e₂] at e₃
    have he : X 0 0 = X 1 1 := sub_eq_zero.mp e₃
    apply ht
    simp [Matrix.trace, Matrix.diag, Fin.sum_univ_two, he]
    rw [e₁, e₂, he] at hd
    linear_combination 4*hd
  obtain ⟨r,s,hrs⟩ := cyc
  let u := X 0 0*r + X 0 1*s
  let v := X 1 0*r + X 1 1*s
  let P : CM 2 := !![u-b*r,u-a*r; v-b*s,v-a*s]
  have hp : P.det = (b-a)*(u*s-v*r) := by simp [P,Matrix.det_fin_two]; ring
  refine ⟨P,a,b,isUnit_iff_ne_zero.mpr (by rw [hp]; exact mul_ne_zero dif hrs), ab, ?_⟩
  have hu : X 0 0*u + X 0 1*v = (a+b)*u - r := by
    rw [← tr]
    dsimp only [u,v]
    linear_combination -r*hd
  have hv : X 1 0*u + X 1 1*v = (a+b)*v - s := by
    rw [← tr]
    dsimp only [u,v]
    linear_combination -s*hd
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [P,diag2,Matrix.mul_apply,Fin.sum_univ_two]
  · dsimp only [u,v] at hu ⊢
    linear_combination hu + r*ab
  · dsimp only [u,v] at hu ⊢
    linear_combination hu + r*ab
  · dsimp only [u,v] at hv ⊢
    linear_combination hv + s*ab
  · dsimp only [u,v] at hv ⊢
    linear_combination hv + s*ab

lemma diag_pow (a b : ℂ) (m : ℕ) : diag2 a b ^ m = diag2 (a^m) (b^m) := by
  induction m with
  | zero =>
    ext i j
    fin_cases i <;> fin_cases j <;> simp [diag2]
  | succ m ih =>
    rw [pow_succ, ih]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [diag2, Matrix.mul_apply, Fin.sum_univ_two, pow_succ]

structure Samples (τ : G →* CM 2) where
  g : ℕ → G
  r : ℕ → ℂ
  b : ℕ → ℂ
  nz : ∀ i, b i ≠ 0
  inj : Function.Injective r
  diag : ∀ i, τ (g i) = diag2 (r i * b i) (b i)

theorem samples (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    ∃ τ : G →* CM 2, Equivalent ρ τ ∧ Irred τ ∧ Nonempty (Samples τ) := by
  obtain ⟨x, hinj⟩ := infinite_traces h hi
  have disc : (ρ x).trace ^ 2 ≠ 4 := by
    intro he
    have e : (ρ (x ^ 2)).trace = 2 := by
      rw [map_pow, pow_trace_two _ (det_one h ρ _), he]; norm_num
    have e' : (ρ (x ^ 2 ^ 2)).trace = 2 := by
      rw [show (2:ℕ)^2 = 2*2 from rfl, pow_mul, map_pow ρ _ 2,
        pow_trace_two _ (det_one h ρ _), e]; norm_num
    exact (by decide : (1 : ℕ) ≠ 2) (hinj (e.trans e'.symm))
  obtain ⟨P,a,b,hp,hab,hX⟩ := diagonalize _ (det_one h ρ x) disc
  let τ := conjugated ρ P hp
  have he : Equivalent ρ τ :=
    ⟨P⁻¹,P, Matrix.nonsing_inv_mul _ hp, Matrix.mul_nonsing_inv _ hp, fun _ => rfl⟩
  have ex : τ x = diag2 a b := by
    change P⁻¹ * ρ x * P = _
    rw [mul_assoc, hX, ← mul_assoc, Matrix.nonsing_inv_mul _ hp, one_mul]
  let g (i : ℕ) := x ^ (2^i)
  let r (i : ℕ) := (a^(2^i))^2
  have hj (i : ℕ) : a^(2^i) * b^(2^i) = 1 := by rw [← mul_pow, hab, one_pow]
  have tr (i : ℕ) : (ρ (x ^ (2 ^ (i+1)))).trace = r i + (r i)⁻¹ := by
    have eb : b^(2^i) = (a^(2^i))⁻¹ := (inv_eq_of_mul_eq_one_right (hj i)).symm
    rw [← he.trace_eq, map_pow, ex, diag_pow, pow_succ, pow_mul, pow_mul, eb]
    simp [Matrix.trace, Matrix.diag, Fin.sum_univ_two, diag2, r, inv_pow]
  refine ⟨τ, he, conjugate_irred hi he,
    ⟨⟨g,r,fun i => b^(2^i), fun i => by intro hez; simpa [hez] using hj i, ?_, ?_⟩⟩⟩
  · intro i j hij
    apply Nat.succ.inj
    apply hinj
    change (ρ (x ^ (2 ^ (i+1)))).trace = (ρ (x ^ (2 ^ (j+1)))).trace
    rw [tr, tr, hij]
  · intro i
    have E : r i * b^(2^i) = a^(2^i) := by
      dsimp only [r]
      rw [pow_two, mul_assoc, hj, mul_one]
    rw [E]
    dsimp only [g]
    rw [map_pow, ex, diag_pow]

#print axioms samples
end
end Springer.Powers

namespace Springer.Powers
open Matrix
noncomputable section
variable {G : Type*} [Group G] {τ : G →* CM 2}

lemma mixed_column (h : SpringerProperty G) (hi : Irred τ) :
    ∃ g : G, τ g 0 1 ≠ 0 ∧ τ g 1 1 ≠ 0 := by
  let _ := perfect h
  obtain ⟨a,ha⟩ := hi ![0,1] ![1,0] (by intro e; simpa using congrFun e 1)
    (by intro e; simpa using congrFun e 0)
  have ha' : τ a 0 1 ≠ 0 := by simpa [Fin.sum_univ_two] using ha
  by_contra! bad
  have zero := bad a ha'
  have other (x : G) (hx : τ x 0 1 ≠ 0) : τ x 0 0 = 0 := by
    have e := det_one h τ x
    rw [Matrix.det_fin_two, bad x hx] at e
    have hx' : τ x 1 0 ≠ 0 := by intro hn; simp [hn] at e
    by_contra ne
    have hz : τ (x*a) 0 1 ≠ 0 := by
      simpa [Matrix.mul_apply, Fin.sum_univ_two, zero] using mul_ne_zero ne ha'
    have hz' := bad (x*a) hz
    simp [Matrix.mul_apply, Fin.sum_univ_two, zero, hx', ha'] at hz'
  let C : Subgroup G :=
    { carrier := {x | τ x 0 1 = 0}
      one_mem' := by simp
      mul_mem' := by
        intro x y hx hy
        change τ x 0 1 = 0 at hx
        change τ y 0 1 = 0 at hy
        simp [Matrix.mul_apply, Fin.sum_univ_two, hx, hy]
      inv_mem' := by
        intro x hx
        change τ x 0 1 = 0 at hx
        have hd := det_one h τ x
        rw [Matrix.det_fin_two, hx] at hd
        have ne : τ x 0 0 ≠ 0 := by intro hz; simp [hz] at hd
        have he := congrArg (fun A : CM 2 => A 0 1)
          (show τ x * τ x⁻¹ = 1 by rw [← map_mul, mul_inv_cancel, map_one])
        simpa [Matrix.mul_apply, Fin.sum_univ_two, hx, ne] using he }
  have sq (x : G) : x^2 ∈ C := by
    change τ (x^2) 0 1 = 0
    rw [pow_two, map_mul, Matrix.mul_apply, Fin.sum_univ_two]
    by_cases hx : τ x 0 1 = 0
    · simp [hx]
    · simp [other x hx, bad x hx]
  apply ha'
  refine whole_of_commutators C ?_ a
  intro x y
  rw [show x*y*x⁻¹*y⁻¹ = x^2 * (x⁻¹*y)^2 * (y⁻¹)^2 by
    simp only [pow_two, mul_assoc, mul_inv_cancel_left]]
  exact C.mul_mem (C.mul_mem (sq x) (sq _)) (sq _)

lemma mixed_row (h : SpringerProperty G) (hi : Irred τ) :
    ∃ g : G, τ g 1 0 ≠ 0 ∧ τ g 1 1 ≠ 0 := by
  obtain ⟨a,h₁,h₂⟩ := mixed_column h hi
  by_cases ne : τ a 1 0 ≠ 0
  · exact ⟨a,ne,h₂⟩
  have ha : τ a 0 0 ≠ 0 := by
    intro hz
    have e := det_one h τ a
    simp [Matrix.det_fin_two, not_ne_iff.mp ne, hz] at e
  obtain ⟨b,hb⟩ := hi ![1,0] ![0,1] (by intro e; simpa using congrFun e 0)
    (by intro e; simpa using congrFun e 1)
  have hb' : τ b 1 0 ≠ 0 := by simpa [Fin.sum_univ_two] using hb
  by_cases h₃ : τ b 1 1 = 0
  · exact ⟨b*a, by simp [Matrix.mul_apply, Fin.sum_univ_two, h₃, hb', ha, h₁]⟩
  · exact ⟨b,hb',h₃⟩

lemma sample_action (s : Samples τ) (n k : ℕ) (v : I n → ℂ) (i : I n) :
    (sym n τ (s.g k) *ᵥ v) i = s.b k ^ n * s.r k ^ i.val * v i := by
  have eq : mat n (τ (s.g k)) i = Pi.single i (s.b k ^ n * s.r k ^ i.val) := by
    apply test
    intro x y
    change (mat n (τ (s.g k)) *ᵥ V n x y) i = _
    rw [act, s.diag]
    simp [diag2,V,Pi.single_apply,ite_mul,mul_pow]
    rw [show s.b k ^ n = s.b k ^ i.val * s.b k ^ (n-i.val) by
      rw [← pow_add, Nat.add_sub_of_le (by omega)]]
    ring
  change ∑ j, mat n (τ (s.g k)) i j * v j = _
  rw [eq]
  simp [Pi.single_apply, ite_mul]

lemma sample_separate (s : Samples τ) (n : ℕ) (v b : I n → ℂ)
    (hz : ∀ k, b ⬝ᵥ (sym n τ (s.g k) *ᵥ v) = 0) (i : I n) :
    b i * v i = 0 := by
  have vanish : (fun j : I n => b j * v j) = 0 := by
    refine Matrix.eq_zero_of_forall_index_sum_mul_pow_eq_zero
      (f := fun j : I n => s.r j.val) (fun _ _ e => Fin.ext (s.inj e)) ?_
    intro k
    refine (mul_eq_zero.mp (show s.b k.val ^ n *
      (∑ j : I n, b j * v j * s.r k.val ^ j.val) = 0 from ?_)).resolve_left
      (pow_ne_zero _ (s.nz _))
    rw [← hz k.val, Finset.mul_sum]
    unfold dotProduct
    apply Finset.sum_congr rfl
    intro j _
    rw [sample_action]
    ring
  exact congrFun vanish i

lemma sample_bottom (h : SpringerProperty G) (hi : Irred τ) (s : Samples τ)
    (n : ℕ) (v : I n → ℂ) (hv : v ≠ 0) : ∃ g, (sym n τ g *ᵥ v) 0 ≠ 0 := by
  obtain ⟨a,ha,hb⟩ := mixed_row h hi
  by_contra! he
  have row : (sym n τ a) 0 = term n (τ a 1 0) (τ a 1 1) := by
    apply test
    intro x y
    rw [← bin]
    change (mat n (τ a) *ᵥ V n x y) 0 = _
    rw [act]
    simp [V]
  have hz (k : ℕ) : (sym n τ a) 0 ⬝ᵥ (sym n τ (s.g k) *ᵥ v) = 0 := by
    change (sym n τ a *ᵥ (sym n τ (s.g k) *ᵥ v)) 0 = _
    rw [Matrix.mulVec_mulVec, ← map_mul, he]
  apply hv
  funext i
  have heq := sample_separate s n v _ hz i
  rw [row] at heq
  have nc : (n.choose i.val : ℂ) ≠ 0 := by
    exact_mod_cast (Nat.choose_pos (show i.val ≤ n by omega)).ne'
  exact (mul_eq_zero.mp heq).resolve_left
    (mul_ne_zero (mul_ne_zero (pow_ne_zero _ ha) (pow_ne_zero _ hb)) nc)

#print axioms sample_bottom
end
end Springer.Powers

namespace Springer.Powers
open Matrix
noncomputable section
variable {G : Type*} [Group G] {τ : G →* CM 2}

theorem irred_of_samples (h : SpringerProperty G) (hi : Irred τ)
    (s : Samples τ) (n : ℕ) : Irred (sym n τ) := by
  intro v b hv hb
  by_contra! bad
  obtain ⟨a,ha⟩ := sample_bottom h hi s n v hv
  let A := sym n τ
  have zero (g : G) : b ⬝ᵥ (A g *ᵥ v) = 0 := bad g
  have col (g : G) : (b ᵥ* A g) 0 = 0 := by
    have eq (k : ℕ) : (b ᵥ* A g) ⬝ᵥ (A (s.g k) *ᵥ (A a *ᵥ v)) = 0 := by
      rw [← Matrix.dotProduct_mulVec, Matrix.mulVec_mulVec, Matrix.mulVec_mulVec,
        ← map_mul, ← map_mul, zero]
    exact (mul_eq_zero.mp (sample_separate s n (A a *ᵥ v) _ eq 0)).resolve_right ha
  have base : V n 0 1 = Pi.single 0 1 := by
    funext i
    by_cases ei : i = 0
    · subst i; simp [V]
    · have ne : i.val ≠ 0 := fun e => ei (Fin.ext e)
      simp [V, ne, ei]
  obtain ⟨c,hc,hd⟩ := mixed_column h hi
  have hz (k : ℕ) : b ⬝ᵥ (A (s.g k) *ᵥ (A c *ᵥ V n 0 1)) = 0 := by
    rw [Matrix.mulVec_mulVec, ← map_mul, Matrix.dotProduct_mulVec, base]
    simpa [dotProduct, Pi.single_apply] using col (s.g k * c)
  apply hb
  funext i
  have e := sample_separate s n (A c *ᵥ V n 0 1) b hz i
  apply (mul_eq_zero.mp e).resolve_right
  change (mat n (τ c) *ᵥ V n 0 1) i ≠ 0
  rw [act]
  simpa [V] using mul_ne_zero (pow_ne_zero i.val hc) (pow_ne_zero (n-i.val) hd)

lemma distinct_samples (s : Samples τ) {n : ℕ} (hn : n ≠ 0) :
    Function.Injective (fun k => sym n τ (s.g k)) := by
  intro k l he
  have val (i : I n) : s.b k ^ n * s.r k ^ i.val = s.b l ^ n * s.r l ^ i.val := by
    have e := congrArg (fun A : CM (n+1) => (A *ᵥ (fun _ => (1 : ℂ))) i) he
    change (sym n τ (s.g k) *ᵥ (fun _ => (1 : ℂ))) i =
      (sym n τ (s.g l) *ᵥ (fun _ => (1 : ℂ))) i at e
    simpa only [sample_action, mul_one] using e
  have h₀ : s.b k ^ n = s.b l ^ n := by simpa using val 0
  have h₁ := val ⟨1,by omega⟩
  change s.b k ^ n * s.r k ^ 1 = s.b l ^ n * s.r l ^ 1 at h₁
  rw [h₀, pow_one, pow_one] at h₁
  exact s.inj (mul_left_cancel₀ (pow_ne_zero n (s.nz l)) h₁)

theorem finite_irred (h : SpringerProperty G)
    {n : ℕ} (hn : 0 < n) (σ : G →* CM n) (hi : Irred σ)
    {M : Type*} [Monoid M] [Finite M] (f : G →* M)
    (hf : ∀ x y, f x = f y → σ x = σ y) (g : G) : σ g = 1 := by
  cases n with
  | zero => omega
  | succ n =>
    by_cases e : n = 0
    · subst n
      have d := det_one h σ g
      rw [Matrix.det_fin_one] at d
      ext i j
      fin_cases i
      fin_cases j
      simpa using d
    obtain ⟨ρ,hr⟩ := (h 2 (by decide)).1
    obtain ⟨τ,_,ht,⟨s⟩⟩ := samples h hr
    obtain ⟨P,Q,_,_,eq⟩ := (h (n+1) hn).2 σ (sym n τ) hi (irred_of_samples h ht s n)
    have hinj : Function.Injective (fun k => f (s.g k)) := by
      intro k l he
      apply distinct_samples s e
      change sym n τ (s.g k) = sym n τ (s.g l)
      rw [eq, eq, hf _ _ he]
    let _ : Finite ℕ := Finite.of_injective _ hinj
    exact False.elim (not_finite ℕ)

#print axioms irred_of_samples
#print axioms finite_irred
end
end Springer.Powers

namespace Springer
variable {G : Type*} [Group G] {R : Type*} [Monoid R] [Finite R]

/-- Triviality of all finite images, derived before any choice of an
    arithmetic form, integral generators, or a nonidentity unipotent. -/
theorem no_finite_images (h : SpringerProperty G) (f : G →* R) (g : G) : f g = 1 := by
  exact congrArg Subtype.val (FiniteAction.no_surjection_of_triviality h f.mrangeRestrict
    (fun hn σ hi => Powers.finite_irred h hn σ hi f.mrangeRestrict)
    f.mrangeRestrict_surjective (f.mrangeRestrict g))

#print axioms no_finite_images
end Springer

namespace Springer.Local
open Matrix
noncomputable section
variable {G : Type*} [Group G]

/-- A function whose left translates take only finitely many distinct
    values as functions is constant. Its codomain can be arbitrary. -/
lemma translate_constant (h : SpringerProperty G) {Y : Type*} (t : G → Y)
    (ht : (Set.range (fun x : G => fun y : G => t (x*y))).Finite)
    (x : G) : t x = t 1 := by
  let S := Set.range (fun x : G => fun y : G => t (x*y))
  let _ : Finite S := ht.to_subtype
  let _ : Finite (Function.End S) := inferInstanceAs (Finite (S → S))
  let f : G →* Function.End S :=
    { toFun := fun g u => ⟨fun y => u.val (g⁻¹*y), by
        obtain ⟨a,ha⟩ := u.property
        refine ⟨a*g⁻¹, ?_⟩
        funext y
        simp [← ha, mul_assoc]⟩
      map_one' := by
        funext u
        apply Subtype.ext
        change (fun y => u.val ((1:G)⁻¹*y)) = u.val
        simp
      map_mul' := by
        intro g k
        funext u
        apply Subtype.ext
        change (fun y => u.val ((g*k)⁻¹*y)) = (fun y => u.val (k⁻¹*(g⁻¹*y)))
        simp [_root_.mul_inv_rev, mul_assoc] }
  let u : S := ⟨t, ⟨1,by simp⟩⟩
  have e := congrArg (fun a : Function.End S => (a u).val 1) (no_finite_images h f x⁻¹)
  change t ((x⁻¹)⁻¹*1) = t 1 at e
  simpa using e

end
end Springer.Local

namespace Springer.Local
noncomputable section
variable {p : ℕ} [Fact p.Prime] {Y : Type*}

/-- Reduce rational-valued rows in a finite-dimensional complex vector
    space, assuming integrality of every entry. A nonzero residue gives a
    pivot, and subtracting cross products drops the dimension. -/
def reductions (p : ℕ) [Fact p.Prime] (W : Submodule ℂ (Y → ℂ)) : Set (Y → ZMod p) :=
  {v | ∃ (r : Y → ℚ) (s : Y → ℤ_[p]), (fun y => (r y : ℂ)) ∈ W ∧
    (∀ y, (s y : ℚ_[p]) = r y) ∧ ∀ y, PadicInt.toZMod (s y) = v y}

theorem finite_reductions (p : ℕ) [Fact p.Prime] (W : Submodule ℂ (Y → ℂ))
    [FiniteDimensional ℂ W] : (reductions p W).Finite := by
  classical
  suffices aux : ∀ n : ℕ, ∀ V : Submodule ℂ (Y → ℂ), ∀ [FiniteDimensional ℂ V],
      Module.finrank ℂ V < n → (reductions p V).Finite from aux _ W (Nat.lt_succ_self _)
  intro n
  induction n with
  | zero => intro V _ hn; omega
  | succ n ih =>
    intro V _ hn
    by_cases h : ∃ v ∈ reductions p V, ∃ y, v y ≠ 0
    · obtain ⟨v,⟨r,s,hm,he,hv⟩,a,ha⟩ := h
      have nz : (r a : ℂ) ≠ 0 := by
        intro e
        have er : r a = 0 := by exact_mod_cast e
        have es : s a = 0 := by apply PadicInt.coe_inj.mp; simp [he,er]
        exact ha (by rw [← hv, es, map_zero])
      let K := V ⊓ LinearMap.ker (LinearMap.proj a : (Y → ℂ) →ₗ[ℂ] ℂ)
      have lt : K < V := by
        refine lt_of_le_not_ge inf_le_left (fun hle => ?_)
        exact nz (hle hm).2
      let _ : FiniteDimensional ℂ K := Submodule.finiteDimensional_of_le lt.le
      have hk := ih K (by have := Submodule.finrank_lt_finrank_of_lt lt; omega)
      let D (q : ZMod p × (Y → ZMod p)) (y : Y) := (q.2 y + q.1 * v y) / v a
      refine ((Set.finite_univ.prod hk).image D).subset ?_
      rintro u ⟨r',s',hm',he',hu⟩
      let w (y : Y) := v a * u y - u a * v y
      refine ⟨(u a,w), ⟨Set.mem_univ _, ?_⟩, ?_⟩
      · refine ⟨fun y => r a * r' y - r' a * r y,
          fun y => s a * s' y - s' a * s y, ?_, ?_, ?_⟩
        · constructor
          · simp only [Rat.cast_sub, Rat.cast_mul]
            exact V.sub_mem (V.smul_mem (r a : ℂ) hm') (V.smul_mem (r' a : ℂ) hm)
          · change ((r a * r' a - r' a * r a : ℚ) : ℂ) = 0
            rw [mul_comm, sub_self, Rat.cast_zero]
        · intro y
          simp only [PadicInt.coe_sub, PadicInt.coe_mul, he, he', Rat.cast_sub, Rat.cast_mul]
        · intro y
          simp only [map_sub,map_mul,hv,hu,w]
      · funext y
        simp only [D,w,sub_add_cancel]
        exact mul_div_cancel_left₀ _ ha
    · push Not at h
      apply (Set.finite_singleton (0 : Y → ZMod p)).subset
      exact fun v hv => Set.mem_singleton_iff.mpr (funext (h v hv))

end
end Springer.Local

namespace Springer.Local
open Matrix
noncomputable section
variable {G : Type*} [Group G] {p : ℕ} [Fact p.Prime]

/-- A rational function on the group with a finite-dimensional translate
    space cannot be both nonconstant and p-adically integral. -/
theorem integral_constant (h : SpringerProperty G)
    (r : G → ℚ) (e : r 1 = 0) (W : Submodule ℂ (G → ℂ))
    [FiniteDimensional ℂ W] (hw : ∀ x, (fun y => (r (x*y) : ℂ)) ∈ W)
    (bounded : ∀ x, ‖(r x : ℚ_[p])‖ ≤ 1) (g : G) : r g = 0 := by
  let s : G → ℤ_[p] := fun x => ⟨r x, bounded x⟩
  have coe_s (x : G) : (s x : ℚ_[p]) = r x := rfl
  have hs : s 1 = 0 := by apply PadicInt.coe_inj.mp; simp [coe_s,e]
  have dvd (n : ℕ) : ∀ x : G, (p : ℤ_[p]) ^ n ∣ s x := by
    induction n with
    | zero => simp
    | succ n ih =>
      choose t ht using ih
      have hp : (p : ℤ_[p]) ≠ 0 := by exact_mod_cast (Fact.out : Nat.Prime p).ne_zero
      have ht1 : t 1 = 0 := (mul_eq_zero.mp ((ht 1).symm.trans hs)).resolve_left
        (pow_ne_zero _ hp)
      let u (x : G) := PadicInt.toZMod (t x)
      have fin : (Set.range (fun x : G => fun y : G => u (x*y))).Finite := by
        apply (finite_reductions p W).subset
        rintro _ ⟨x,rfl⟩
        refine ⟨fun y => r (x*y) / (p:ℚ)^n, fun y => t (x*y), ?_, ?_, fun _ => rfl⟩
        · have hrow := W.smul_mem ((p:ℂ)^n)⁻¹ (hw x)
          convert hrow using 1
          funext y
          simp [div_eq_inv_mul]
        · intro y
          rw [Rat.cast_div, Rat.cast_pow, Rat.cast_natCast]
          have np : (p : ℚ_[p]) ≠ 0 := by exact_mod_cast (Fact.out : Nat.Prime p).ne_zero
          apply (eq_div_iff (pow_ne_zero n np)).mpr
          rw [mul_comm, ← coe_s, ht (x*y)]
          simp
      intro x
      have he := translate_constant h u fin x
      change PadicInt.toZMod (t x) = PadicInt.toZMod (t 1) at he
      rw [ht1, map_zero, ← RingHom.mem_ker, PadicInt.ker_toZMod,
        PadicInt.maximalIdeal_eq_span_p, Ideal.mem_span_singleton] at he
      rw [ht, pow_succ]
      exact mul_dvd_mul (dvd_refl _) he
  have ez : s g = 0 := by
    apply PadicInt.ext_of_toZModPow.mp
    intro n
    rw [map_zero, ← RingHom.mem_ker, PadicInt.ker_toZModPow, Ideal.mem_span_singleton]
    exact dvd n g
  apply Rat.cast_injective (α := ℚ_[p])
  rw [← coe_s, ez]
  simp

def rowMap (ρ : G →* CM 2) : (CM 2 × ℂ) →ₗ[ℂ] (G → ℂ) where
  toFun x g := (x.1 * ρ g).trace + x.2
  map_add' := by
    intro x y
    funext g
    change ((x.1 + y.1) * ρ g).trace + (x.2 + y.2) =
      ((x.1 * ρ g).trace + x.2) + ((y.1 * ρ g).trace + y.2)
    rw [add_mul, Matrix.trace_add]
    ring
  map_smul' := by
    intro a x
    funext g
    simp [mul_add]

set_option maxHeartbeats 500000 in
theorem unbounded (h : SpringerProperty G) (ρ : G →* CM 2) (M : CM 2)
    (r : G → ℚ) (hr : ∀ x, (r x : ℂ) = (M * ρ x).trace)
    (hn : ∃ x, (M * ρ x).trace ≠ M.trace)
    (p : ℕ) [Fact p.Prime] (m : ℕ) (hm : 0 < m) :
    ∃ x, 1 < ‖((m : ℚ_[p]) * (r x : ℚ_[p]))‖ := by
  by_contra! bound
  let t (x : G) := m * (r x - r 1)
  have hw (x : G) : (fun y => (t (x*y) : ℂ)) ∈ LinearMap.range (rowMap ρ) := by
    refine ⟨((m:ℂ) • (M * ρ x), -(m:ℂ) * M.trace), ?_⟩
    funext y
    change (((m:ℂ) • (M * ρ x)) * ρ y).trace + -(m:ℂ) * M.trace = _
    simp only [t, Rat.cast_mul, Rat.cast_natCast, Rat.cast_sub, hr, map_one, mul_one,
      map_mul, smul_mul_assoc, Matrix.trace_smul, smul_eq_mul, mul_assoc]
    ring
  have bd (x : G) : ‖(t x : ℚ_[p])‖ ≤ 1 := by
    dsimp only [t]
    rw [Rat.cast_mul, Rat.cast_natCast, Rat.cast_sub, mul_sub, sub_eq_add_neg]
    refine le_trans (Padic.nonarchimedean _ _) ?_
    rw [norm_neg]
    exact max_le (bound x) (bound 1)
  obtain ⟨x,hx⟩ := hn
  have he := integral_constant h t (by simp [t]) _ hw bd x
  have er := sub_eq_zero.mp ((mul_eq_zero.mp he).resolve_left
    (show (m:ℚ) ≠ 0 by exact_mod_cast hm.ne'))
  apply hx
  rw [← hr, er, hr, map_one, mul_one]

#print axioms unbounded
end
end Springer.Local

namespace Springer
open Matrix
noncomputable section
variable {G : Type*} [Group G]

/-- Denominators of the trace cannot be bounded at any prime. -/
theorem unbounded_traces (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (p : ℕ) [Fact p.Prime] (m : ℕ) (hm : 0 < m) :
    ∃ (g : G) (q : ℚ), (q : ℂ) = (ρ g).trace ∧
      1 < ‖((m : ℚ_[p]) * (q : ℚ_[p]))‖ := by
  choose t ht using rational_trace h hi (by decide)
  have hn : ∃ g, ((1 : CM 2) * ρ g).trace ≠ (1 : CM 2).trace := by
    by_contra! eq
    apply trace_not_constant h hi
    intro g
    simpa [Matrix.trace, Matrix.diag, Fin.sum_univ_two] using eq g
  obtain ⟨g,hg⟩ := Local.unbounded h ρ 1 t (fun x => by rw [one_mul, ht]) hn p m hm
  exact ⟨g, t g, ht g, hg⟩

/-- The same conclusion holds for the actual trace differences occurring
    in the finite pair test, with the first argument fixed arbitrarily. -/
theorem unbounded_differences (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (u : G) (hu : ρ u ≠ 1) (p : ℕ) [Fact p.Prime] (m : ℕ) (hm : 0 < m) :
    ∃ (a : G) (q : ℚ), (q : ℂ) = (ρ (u*a)).trace - (ρ a).trace ∧
      1 < ‖((m : ℚ_[p]) * (q : ℚ_[p]))‖ := by
  choose t ht using rational_trace h hi (by decide)
  let M := ρ u - 1
  let r (g : G) := t (u*g) - t g
  have val (g : G) : (M * ρ g).trace = (ρ (u*g)).trace - (ρ g).trace := by
    rw [map_mul]
    simp [M, sub_mul]
  have hr (g : G) : (r g : ℂ) = (M * ρ g).trace := by
    rw [val]
    simp [r,ht]
  have hn : ∃ x, (M * ρ x).trace ≠ M.trace := by
    by_contra! eq
    have e := eq u⁻¹
    have invt : (ρ u⁻¹).trace = (ρ u).trace := (complex_law h ρ).inv u
    rw [val, mul_inv_cancel, map_one, invt] at e
    have e₁ : (1 : CM 2).trace = 2 := by norm_num [Matrix.trace, Matrix.diag, Fin.sum_univ_two]
    change _ = (ρ u - 1).trace at e
    rw [Matrix.trace_sub, e₁] at e
    have hn₂ : (ρ u).trace = 2 := by linear_combination -e/2
    obtain ⟨τ,a,he,h₀,h₁,h₂,hc,_,ha⟩ := adapted_basis h hi u hu hn₂
    have ea : (τ (u*a)).trace - (τ a).trace = τ u 0 1 * τ a 1 0 := by
      simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two, h₀, h₁, h₂]
    rw [he.trace_eq, he.trace_eq, ← val, eq, ha, mul_one] at ea
    apply hc
    rw [← ea]
    simp [M, hn₂, e₁]
  obtain ⟨g,hg⟩ := Local.unbounded h ρ M r hr hn p m hm
  exact ⟨g, r g, (hr g).trans (val g), hg⟩

#print axioms unbounded_traces
#print axioms unbounded_differences
end
end Springer

namespace Springer.Local
noncomputable section

lemma bezout_div {A : AddSubgroup ℚ} {a b : ℚ} (ha : a ∈ A) (hb : b ∈ A)
    (ne : a ≠ 0) : a / ((b/a).den : ℚ) ∈ A := by
  let q := b/a
  have hg : Int.gcd q.num (q.den : ℤ) = 1 := by
    simpa [Int.gcd_def] using q.reduced.gcd_eq_one
  let r := Int.gcdA q.num (q.den : ℤ)
  let s := Int.gcdB q.num (q.den : ℤ)
  have e : (1 : ℤ) = q.num * r + (q.den : ℤ) * s := by
    simpa [hg, r, s] using Int.gcd_eq_gcd_ab q.num (q.den : ℤ)
  have eq : (1 : ℚ) = q.num * (r : ℚ) + q.den * (s : ℚ) := by exact_mod_cast e
  have hd : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_ne_zero
  have hx : 1 / (q.den : ℚ) = (r : ℚ) * q + s := by
    conv_rhs => rw [← Rat.num_div_den q]
    field_simp
    linear_combination eq
  have hq : q * a = b := div_mul_cancel₀ _ ne
  change a / (q.den : ℚ) ∈ A
  rw [← mul_one_div a, hx, mul_add, mul_comm a, mul_assoc, hq, mul_comm a,
      ← zsmul_eq_mul, ← zsmul_eq_mul]
  exact A.add_mem (A.zsmul_mem hb r) (A.zsmul_mem ha s)

lemma full_additive (A : AddSubgroup ℚ)
    (h : ∀ (p : ℕ) [Fact p.Prime] (m : ℕ), 0 < m →
      ∃ b ∈ A, 1 < ‖(m : ℚ_[p]) * (b : ℚ_[p])‖) : A = ⊤ := by
  have down (a : ℚ) (ha : a ∈ A) (p : ℕ) (hp : p.Prime) : a / p ∈ A := by
    by_cases hz : a = 0
    · simp [hz]
    let _ : Fact p.Prime := ⟨hp⟩
    obtain ⟨b,hb,hb'⟩ := h p a.den a.den_pos
    have dv : p ∣ (b/a).den := by
      by_contra bad
      have bound := Padic.norm_rat_le_one (p := p) (q := b/a) bad
      have hn : (a.den : ℚ) * b = a.num * (b/a) := by
        have ed : a.num = (a.den : ℚ) * a := by
          rw [mul_comm]
          exact (div_eq_iff (show (a.den : ℚ) ≠ 0 by exact_mod_cast a.den_ne_zero)).mp
            (Rat.num_div_den a)
        rw [ed, mul_assoc, mul_div_cancel₀ _ hz]
      have ec := congrArg (fun z : ℚ => (z : ℚ_[p])) hn
      simp only [Rat.cast_mul, Rat.cast_natCast, Rat.cast_intCast] at ec
      apply (not_le.mpr hb')
      rw [ec, norm_mul]
      exact le_trans (mul_le_mul_of_nonneg_right (Padic.norm_int_le_one _) (norm_nonneg _))
        (by simpa using bound)
    obtain ⟨k,hk⟩ := dv
    have hm := A.nsmul_mem (bezout_div ha hb hz) k
    rw [nsmul_eq_mul, hk, Nat.cast_mul] at hm
    have nk : (k : ℚ) ≠ 0 := by
      have hn := (b/a).den_ne_zero
      rw [hk] at hn
      exact_mod_cast right_ne_zero_of_mul hn
    have np : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne_zero
    rwa [show (k : ℚ) * (a / (p*k)) = a / p by field_simp] at hm
  obtain ⟨a,ha,ha'⟩ := h 2 1 (by decide)
  have ne : a ≠ 0 := by
    intro he
    simp [he] at ha'
    exact (not_lt.mpr zero_le_one) ha'
  have nat (n : ℕ) (hn : 0 < n) : a / n ∈ A := by
    induction n using Nat.strong_induction_on with
    | ind n ih =>
      by_cases e : n = 1
      · simpa [e] using ha
      obtain ⟨p, hp, hpn⟩ := Nat.exists_prime_and_dvd e
      obtain ⟨m, rfl⟩ := hpn
      have hm : 0 < m := by by_contra! hz; simp [show m = 0 by omega] at hn
      have lt : m < p * m := by simpa using Nat.mul_lt_mul_of_pos_right hp.one_lt hm
      have e' : a / ((p*m : ℕ) : ℚ) = a / m / p := by
        simp only [Nat.cast_mul, div_eq_mul_inv, _root_.mul_inv_rev]; ring
      rw [e']
      exact down _ (ih m lt hm) p hp
  apply top_unique
  intro x _
  let q := x/a
  have hh := A.zsmul_mem (nat q.den q.den_pos) q.num
  rw [zsmul_eq_mul, ← mul_div_assoc, mul_comm (q.num : ℚ), mul_div_assoc,
    Rat.num_div_den, show a * q = x from mul_div_cancel₀ _ ne] at hh
  exact hh

end
end Springer.Local

namespace Springer
open Matrix
variable {G : Type*} [Group G]

/-- Integer linear combinations of the differences give all of ℚ for each
    fixed nonidentity image element. This is additive generation only. -/
theorem difference_span (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    (u : G) (hu : ρ u ≠ 1) :
    AddSubgroup.closure {q : ℚ | ∃ a, (q : ℂ) = (ρ (u*a)).trace - (ρ a).trace} = ⊤ := by
  apply Local.full_additive
  intro p _ m hm
  obtain ⟨a,q,hq,he⟩ := unbounded_differences h hi u hu p m hm
  exact ⟨q, AddSubgroup.subset_closure ⟨a, hq⟩, he⟩

#print axioms difference_span
end Springer

namespace Springer.TraceLaw
noncomputable section
variable {G : Type*} [Group G] {R : Type*} [CommRing R] {t : G → R}

/-! ## Trace-two elements

Along the powers of an element `u` of trace two, the trace of `u ^ n * a` is
an affine function of `n`. Its slope `t (u * a) - t a` determines the trace of
the commutator of `u` and `a`, and of the product of `u` with a conjugate of
itself. Only the three trace identities are used. -/

lemma shear_step (ht : TraceLaw t) {u : G} (hu : t u = 2) (b : G) :
    t (u * (u * b)) - t (u * b) = t (u * b) - t b := by
  have e := ht.skein u (u * b)
  rw [inv_mul_cancel_left, hu] at e
  linear_combination e

lemma shear_progression (ht : TraceLaw t) {u : G} (hu : t u = 2) (a : G) (n : ℕ) :
    t (u ^ n * a) = t a + n * (t (u * a) - t a) := by
  have d (k : ℕ) : t (u ^ (k+1) * a) - t (u ^ k * a) = t (u * a) - t a := by
    induction k with
    | zero => simp
    | succ k ih =>
      have e := shear_step ht hu (u ^ k * a)
      have h₁ : u * (u ^ k * a) = u ^ (k+1) * a := by rw [← mul_assoc, ← pow_succ']
      have h₂ : u * (u ^ (k+1) * a) = u ^ (k+1+1) * a := by rw [← mul_assoc, ← pow_succ']
      rw [h₁, h₂] at e
      rw [e, ih]
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.cast_succ]
    linear_combination d n + ih

lemma shear_power (ht : TraceLaw t) {u : G} (hu : t u = 2) (n : ℕ) : t (u ^ n) = 2 := by
  simpa [ht.one, hu] using shear_progression ht hu 1 n

lemma shear_inverse (ht : TraceLaw t) {u : G} (hu : t u = 2) (a : G) :
    t (u⁻¹ * a) - t a = -(t (u * a) - t a) := by
  have e := ht.skein u a
  rw [hu] at e
  linear_combination e

lemma shear_commutator (ht : TraceLaw t) {u : G} (hu : t u = 2) (a : G) :
    t (u * a * u⁻¹ * a⁻¹) = 2 + (t (u * a) - t a) ^ 2 := by
  rw [ht.fricke, hu]
  ring

lemma shear_conjugate (ht : TraceLaw t) {u : G} (hu : t u = 2) (a : G) :
    t (u * (a * u * a⁻¹)) = 2 - (t (u * a) - t a) ^ 2 := by
  have e := ht.skein u (a * u * a⁻¹)
  rw [ht.conj, hu] at e
  have hc := shear_commutator ht (u := u⁻¹) (by rw [ht.inv, hu]) a
  rw [inv_inv, shear_inverse ht hu a] at hc
  have eq : u⁻¹ * (a * u * a⁻¹) = u⁻¹ * a * u * a⁻¹ := by simp only [mul_assoc]
  rw [eq, hc] at e
  linear_combination e

end
end Springer.TraceLaw

namespace Springer
open Matrix hiding J
noncomputable section
variable {G : Type*} [Group G]

/-! ## The criterion as a single commutator

For `χ u = 2` put `s = χ (u * a) - χ a`. Then `χ [u, a] = 2 + s ^ 2` and
`χ (u * a u a⁻¹) = 2 - s ^ 2`, where the second element has order six when
`s = ± 1`. The unit pair asks for `s = 1`, so the quotient exists exactly
when some commutator with a trace-two element has trace three. A nonidentity
trace-two element only gives `s ≠ 0`. -/

lemma shear_traces (h : SpringerProperty G) (ρ : G →* CM 2) {u : G}
    (hu : (ρ u).trace = 2) (a : G) :
    (ρ (u * a * u⁻¹ * a⁻¹)).trace = 2 + ((ρ (u * a)).trace - (ρ a).trace) ^ 2 ∧
    (ρ (u * (a * u * a⁻¹))).trace = 2 - ((ρ (u * a)).trace - (ρ a).trace) ^ 2 :=
  ⟨(complex_law h ρ).shear_commutator (u := u) hu a,
   (complex_law h ρ).shear_conjugate (u := u) hu a⟩

theorem unit_pair_iff_commutator (h : SpringerProperty G) (ρ : G →* CM 2) :
    UnitPair ρ ↔ ∃ u a : G, (ρ u).trace = 2 ∧ (ρ (u * a * u⁻¹ * a⁻¹)).trace = 3 := by
  have ht := complex_law h ρ
  constructor
  · rintro ⟨u, a, hu, hd⟩
    refine ⟨u, a, hu, ?_⟩
    rw [(shear_traces h ρ hu a).1, hd]
    norm_num
  · rintro ⟨u, a, hu, hc⟩
    rw [(shear_traces h ρ hu a).1] at hc
    have hs : ((ρ (u * a)).trace - (ρ a).trace - 1) *
        ((ρ (u * a)).trace - (ρ a).trace + 1) = 0 := by
      linear_combination hc
    rcases mul_eq_zero.mp hs with h₁ | h₁
    · exact ⟨u, a, hu, by linear_combination h₁⟩
    · have hv : (ρ u⁻¹).trace = 2 := (ht.inv u).trans hu
      refine ⟨u⁻¹, a, hv, ?_⟩
      have e : (ρ (u⁻¹ * a)).trace - (ρ a).trace = -((ρ (u * a)).trace - (ρ a).trace) :=
        ht.shear_inverse (u := u) hu a
      linear_combination e - h₁

/-- Kourovka 19.79 for `G` is equivalent to finding one commutator of trace
    three with an element of trace two. -/
theorem quotient_iff_commutator (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔
      ∃ u a : G, (ρ u).trace = 2 ∧ (ρ (u * a * u⁻¹ * a⁻¹)).trace = 3 :=
  (quotient_iff_unit_pair h hi).trans (unit_pair_iff_commutator h ρ)

/-- Equivalently, a trace-two element times a conjugate of itself has
    trace one, so its image has order six. -/
theorem quotient_iff_order_six (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔
      ∃ u a : G, (ρ u).trace = 2 ∧ (ρ (u * (a * u * a⁻¹))).trace = 1 := by
  rw [quotient_iff_commutator h hi]
  constructor
  · rintro ⟨u, a, hu, hc⟩
    obtain ⟨h₁, h₂⟩ := shear_traces h ρ hu a
    exact ⟨u, a, hu, by linear_combination h₂ + h₁ - hc⟩
  · rintro ⟨u, a, hu, hc⟩
    obtain ⟨h₁, h₂⟩ := shear_traces h ρ hu a
    exact ⟨u, a, hu, by linear_combination h₁ + h₂ - hc⟩

/-- The excess of the commutator trace over two only has to be the
    reciprocal of a square: a power of the trace-two element rescales it. -/
theorem quotient_iff_reciprocal_square (h : SpringerProperty G) {ρ : G →* CM 2}
    (hi : Irred ρ) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔
      ∃ (u a : G) (m : ℕ), 0 < m ∧ (ρ u).trace = 2 ∧
        (ρ (u * a * u⁻¹ * a⁻¹)).trace = 2 + 1 / (m : ℂ) ^ 2 := by
  rw [quotient_iff_commutator h hi]
  have ht := complex_law h ρ
  constructor
  · rintro ⟨u, a, hu, hc⟩
    refine ⟨u, a, 1, one_pos, hu, ?_⟩
    rw [hc]
    norm_num
  · rintro ⟨u, a, m, hm, hu, hc⟩
    have hum : (ρ (u ^ m)).trace = 2 := ht.shear_power (u := u) hu m
    refine ⟨u ^ m, a, hum, ?_⟩
    have hp : (ρ (u ^ m * a)).trace =
        (ρ a).trace + m * ((ρ (u * a)).trace - (ρ a).trace) :=
      ht.shear_progression (u := u) hu a m
    rw [(shear_traces h ρ hum a).1, hp]
    rw [(shear_traces h ρ hu a).1] at hc
    have hm' : (m : ℂ) ≠ 0 := by exact_mod_cast hm.ne'
    have hs : ((ρ (u * a)).trace - (ρ a).trace) ^ 2 = 1 / (m : ℂ) ^ 2 := by
      linear_combination hc
    have hq : ((m : ℂ) * ((ρ (u * a)).trace - (ρ a).trace)) ^ 2 = 1 := by
      rw [mul_pow, hs, mul_one_div, div_self (pow_ne_zero 2 hm')]
    linear_combination hq

/-- A trace-two element acts nontrivially exactly when some commutator with
    it has trace different from two. -/
theorem nontrivial_iff_commutator (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    {u : G} (hu : (ρ u).trace = 2) :
    ρ u ≠ 1 ↔ ∃ a : G, (ρ (u * a * u⁻¹ * a⁻¹)).trace ≠ 2 := by
  constructor
  · intro hne
    obtain ⟨τ, a, he, h₀, h₁, h₂, hc, _, ha⟩ := adapted_basis h hi u hne hu
    refine ⟨a, ?_⟩
    have eq : (τ (u * a)).trace - (τ a).trace = τ u 0 1 * τ a 1 0 := by
      simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two, h₀, h₁, h₂]
    rw [he.trace_eq, he.trace_eq, ha, mul_one] at eq
    rw [(shear_traces h ρ hu a).1, eq]
    intro e
    apply hc
    have hz : τ u 0 1 * τ u 0 1 = 0 := by linear_combination e
    exact mul_self_eq_zero.mp hz
  · rintro ⟨a, ha⟩ hne
    apply ha
    have hinv : ρ u⁻¹ = 1 := by
      have e : ρ u⁻¹ * ρ u = 1 := by rw [← map_mul, inv_mul_cancel, map_one]
      rwa [hne, mul_one] at e
    have hone : ρ (u * a * u⁻¹ * a⁻¹) = 1 := by
      simp only [map_mul, hne, hinv, one_mul, mul_one]
      rw [← map_mul, mul_inv_cancel, map_one]
    rw [hone]
    norm_num [Matrix.trace, Matrix.diag, Fin.sum_univ_two]

/-- The open step in trace form: a nonidentity unipotent in the image is the
    same as a commutator with a trace-two element whose trace is not two. -/
theorem unipotent_iff_commutator (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    (∃ u : G, ρ u ≠ 1 ∧ (ρ u).trace = 2) ↔
      ∃ u a : G, (ρ u).trace = 2 ∧ (ρ (u * a * u⁻¹ * a⁻¹)).trace ≠ 2 := by
  constructor
  · rintro ⟨u, hne, hu⟩
    obtain ⟨a, ha⟩ := (nontrivial_iff_commutator h hi hu).mp hne
    exact ⟨u, a, hu, ha⟩
  · rintro ⟨u, a, hu, ha⟩
    exact ⟨u, (nontrivial_iff_commutator h hi hu).mpr ⟨a, ha⟩, hu⟩

/-- For a trace-two element the commutator trace exceeds two by the square
    of a rational number. The quotient needs that number to be `± 1 / m`. -/
theorem commutator_excess_square (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ)
    {u : G} (hu : (ρ u).trace = 2) (a : G) :
    ∃ s : ℚ, (ρ (u * a * u⁻¹ * a⁻¹)).trace = 2 + (s : ℂ) ^ 2 := by
  obtain ⟨x, hx⟩ := rational_trace h hi (by decide) (u * a)
  obtain ⟨y, hy⟩ := rational_trace h hi (by decide) a
  refine ⟨x - y, ?_⟩
  rw [(shear_traces h ρ hu a).1, Rat.cast_sub, hx, hy]

#print axioms quotient_iff_commutator
#print axioms quotient_iff_order_six
#print axioms quotient_iff_reciprocal_square
#print axioms unipotent_iff_commutator
#print axioms commutator_excess_square
end
end Springer
