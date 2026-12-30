import Springer.Quotient

/-!
# Kourovka 19.79 assuming the two-parabolic theorem

`Hypothesis` is a consequence of Theorem 1.1 of Z. Wang, *Arithmeticity of
rational two-parabolic groups* (hexagon:2612.02352v1, unrefereed). It says
that for rational `0 < q < 4` with denominator `t`, the shears `U 1` and
`Lq q` generate `U (1 / t ^ k)` for every `k`. Here it is an explicit
hypothesis, and nothing below proves it.

Under it, `quotient_iff_elliptic` shows that the quotient exists exactly
when some `u` of trace two has slope `s = χ (u * a) - χ a` with
`0 < s ^ 2 < 4` for some `a`. Equivalently `χ (u * (a * u * a⁻¹)) = 2 - s ^ 2`
lies in `(-2, 2)` and is not `2`. The unconditional criterion
`quotient_iff_reciprocal_square` asks instead for `s ^ 2 = 1 / m ^ 2`.

The proof rescales one such slope with `Hypothesis` and then uses
`unbounded_differences` and `Local.full_additive` to reach every root of
`U c`.
-/

namespace Springer.TwoParabolic
open Matrix
noncomputable section

/-- The lower shear with parameter `q`. -/
def Lq (q : ℚ) : S := ⟨!![1, 0; q, 1], by simp [Matrix.det_fin_two]⟩

/-- Consequence of Wang's Theorem 1.1, taken as a hypothesis. -/
def Hypothesis : Prop :=
  ∀ q : ℚ, 0 < q → q < 4 → ∀ k : ℕ,
    U (1 / (q.den : ℚ) ^ k) ∈ Subgroup.closure ({U 1, Lq q} : Set S)

/-- Conjugation by an invertible rational matrix, as a map of `S`. -/
def conj (P Pinv : Matrix (Fin 2) (Fin 2) ℚ) (h₁ : P * Pinv = 1) (h₂ : Pinv * P = 1) :
    S →* S where
  toFun X := ⟨Pinv * X.val * P, by
    rw [Matrix.det_mul, Matrix.det_mul, X.2, mul_one, ← Matrix.det_mul, h₂, Matrix.det_one]⟩
  map_one' := by
    apply Subtype.ext
    change Pinv * (1 : Matrix (Fin 2) (Fin 2) ℚ) * P = 1
    rw [Matrix.mul_one, h₂]
  map_mul' X Y := by
    apply Subtype.ext
    change Pinv * (X.val * Y.val) * P = (Pinv * X.val * P) * (Pinv * Y.val * P)
    have e : ∀ Z : Matrix (Fin 2) (Fin 2) ℚ, P * (Pinv * Z) = Z := by
      intro Z
      rw [← Matrix.mul_assoc, h₁, Matrix.one_mul]
    simp only [Matrix.mul_assoc, e]

/-- One application of the hypothesis. If `U c` and `g` lie in `H` and the
    slope `s = c * g₂₁` satisfies `0 < s ^ 2 < 4`, then `H` contains
    `U (c / t ^ k)` for every `k`, where `t` is the denominator of `s ^ 2`.
    Conjugation sends `U 1` to `U c` and `Lq (s ^ 2)` to `g * U (-c) * g⁻¹`. -/
lemma step (W : Hypothesis) {H : Subgroup S} {c : ℚ} (hc : c ≠ 0) (hu : U c ∈ H)
    (g : S) (hg : g ∈ H) (hs : c * g 1 0 ≠ 0) (h4 : (c * g 1 0) ^ 2 < 4) (k : ℕ) :
    U (c * (1 / (((c * g 1 0) ^ 2).den : ℚ) ^ k)) ∈ H := by
  have hγ : g 1 0 ≠ 0 := right_ne_zero_of_mul hs
  have hd := determinant g
  let P : Matrix (Fin 2) (Fin 2) ℚ := !![g 1 0, -g 0 0; 0, c * g 1 0]
  let Pinv : Matrix (Fin 2) (Fin 2) ℚ :=
    !![1 / g 1 0, g 0 0 / (c * g 1 0 ^ 2); 0, 1 / (c * g 1 0)]
  have h₁ : P * Pinv = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [P, Pinv, Matrix.mul_apply, Fin.sum_univ_two] <;>
      first | ring1 | (field_simp; done) | (field_simp; ring1)
  have h₂ : Pinv * P = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [P, Pinv, Matrix.mul_apply, Fin.sum_univ_two] <;>
      first | ring1 | (field_simp; done) | (field_simp; ring1)
  let ψ := conj P Pinv h₁ h₂
  have key (X Y : S) (hXY : X.val * P = P * Y.val) : ψ X = Y := by
    apply Subtype.ext
    change Pinv * X.val * P = Y.val
    rw [Matrix.mul_assoc, hXY, ← Matrix.mul_assoc, h₂, Matrix.one_mul]
  have ψU (x : ℚ) : ψ (U x) = U (c * x) := by
    apply key
    ext i j
    fin_cases i <;> fin_cases j <;> simp [P, U, Matrix.mul_apply, Fin.sum_univ_two] <;> ring1
  have hM : (g * U (-c) * g⁻¹).val =
      !![1 + c * g 0 0 * g 1 0, -(c * g 0 0 ^ 2); c * g 1 0 ^ 2, 1 - c * g 0 0 * g 1 0] := by
    rw [Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul,
      Matrix.SpecialLinearGroup.coe_inv, Matrix.adjugate_fin_two]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [U, Matrix.mul_apply, Fin.sum_univ_two] <;>
      first | ring1 | linear_combination hd | linear_combination (-1 : ℚ) * hd
  have ψL : ψ (Lq ((c * g 1 0) ^ 2)) = g * U (-c) * g⁻¹ := by
    apply key
    rw [hM]
    ext i j
    fin_cases i <;> fin_cases j <;> simp [P, Lq, Matrix.mul_apply, Fin.sum_univ_two] <;> ring1
  have hneg : U (-c) ∈ H := by simpa using U_int_mem hu (-1)
  have hle : Subgroup.closure ({U 1, Lq ((c * g 1 0) ^ 2)} : Set S) ≤ H.comap ψ := by
    rw [Subgroup.closure_le]
    rintro x (rfl | rfl)
    · show ψ (U 1) ∈ H
      rw [ψU, mul_one]
      exact hu
    · show ψ (Lq ((c * g 1 0) ^ 2)) ∈ H
      rw [ψL]
      exact H.mul_mem (H.mul_mem hg hneg) (H.inv_mem hg)
  have hq0 : 0 < (c * g 1 0) ^ 2 :=
    lt_of_le_of_ne (sq_nonneg _) (Ne.symm (pow_ne_zero 2 hs))
  have hm := hle (W _ hq0 h4 k)
  rw [Subgroup.mem_comap, ψU] at hm
  exact hm

/-- Rational bookkeeping for the norm estimate below. -/
lemma rat_identity (q σ T : ℚ) (N : ℤ) (D : ℕ) (hT : T ≠ 0) (hD : (D : ℚ) ≠ 0)
    (hσ : σ = q * (1 / T)) (hnd : (N : ℚ) / D = σ) :
    q = 1 / T * (1 / (D : ℚ) ^ 2) * ((N : ℚ) * T ^ 2 * D) := by
  have hq : q = σ * T := by
    rw [hσ, mul_assoc, one_div, inv_mul_cancel₀ hT, mul_one]
  rw [hq, ← hnd]
  field_simp

/-- An integral factor cannot increase a `p`-adic norm. -/
lemma norm_bound (p : ℕ) [Fact p.Prime] (m : ℕ) (q b : ℚ) (w : ℤ) (hq : q = b * w)
    (hn : 1 < ‖(m : ℚ_[p]) * (q : ℚ_[p])‖) : 1 < ‖(m : ℚ_[p]) * (b : ℚ_[p])‖ := by
  have hc : (q : ℚ_[p]) = (b : ℚ_[p]) * (w : ℚ_[p]) := by
    rw [hq, Rat.cast_mul, Rat.cast_intCast]
  calc (1 : ℝ) < ‖(m : ℚ_[p]) * (q : ℚ_[p])‖ := hn
    _ = ‖(m : ℚ_[p]) * (b : ℚ_[p])‖ * ‖(w : ℚ_[p])‖ := by
        rw [hc, ← mul_assoc, norm_mul ((m : ℚ_[p]) * (b : ℚ_[p]))]
    _ ≤ ‖(m : ℚ_[p]) * (b : ℚ_[p])‖ * 1 :=
        mul_le_mul_of_nonneg_left (Padic.norm_int_le_one w) (norm_nonneg _)
    _ = ‖(m : ℚ_[p]) * (b : ℚ_[p])‖ := mul_one _

lemma sq_lt_four (x : ℚ) (hx : |x| < 1) : x ^ 2 < 4 := by
  nlinarith [abs_nonneg x, sq_abs x]

variable {G : Type*} [Group G]

/-- Under `Hypothesis`, one trace-two element `u` with a slope `s` satisfying
    `0 < s ^ 2 < 4` gives the quotient. -/
theorem quotient_of_elliptic (W : Hypothesis) (h : SpringerProperty G) {ρ : G →* CM 2}
    (hi : Irred ρ) (u a : G) (s : ℚ) (hu : (ρ u).trace = 2)
    (hs : (s : ℂ) = (ρ (u * a)).trace - (ρ a).trace) (h0 : s ≠ 0) (h4 : s ^ 2 < 4) :
    ∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S) := by
  have hne : ρ u ≠ 1 := by
    intro e
    apply h0
    have hz : (s : ℂ) = 0 := by rw [hs, map_mul, e, one_mul, sub_self]
    exact_mod_cast hz
  by_cases hden : s.den = 1
  · -- An integral slope is `± 1`, which is the unit pair.
    have hsn : (s.num : ℚ) = s := by simpa [hden] using Rat.num_div_den s
    have hlt : s.num ^ 2 < 4 := by
      have hq : (s.num : ℚ) ^ 2 < 4 := by rw [hsn]; exact h4
      exact_mod_cast hq
    have hnz : s.num ≠ 0 := by
      intro hz
      apply h0
      rw [← hsn, hz, Int.cast_zero]
    have h1 : s ^ 2 = 1 := by
      have hb : s.num = 1 ∨ s.num = -1 := by
        have hle : s.num ≤ 1 := by nlinarith
        have hge : -1 ≤ s.num := by nlinarith
        omega
      rw [← hsn]
      rcases hb with hb | hb <;> rw [hb] <;> norm_num
    apply (quotient_iff_commutator h hi).mpr
    refine ⟨u, a, hu, ?_⟩
    rw [(shear_traces h ρ hu a).1, ← hs]
    have hc : (s : ℂ) ^ 2 = 1 := by exact_mod_cast h1
    rw [hc]
    norm_num
  · obtain ⟨φ, _, c, e, hc, hφu, _⟩ := rational_form_of_unipotent h hi u hne hu
    have slope (b : G) : (ρ (u * b)).trace - (ρ b).trace = ((c * φ b 1 0 : ℚ) : ℂ) :=
      RootTest.difference e u b hφu
    have hsa : c * φ a 1 0 = s := by
      apply Rat.cast_injective (α := ℂ)
      rw [← slope a, hs]
    have huH : U c ∈ φ.range := ⟨u, hφu⟩
    have hd0 : (0 : ℚ) < ((s ^ 2).den : ℚ) := Nat.cast_pos.mpr (s ^ (2 : ℕ)).den_pos
    have ht2 : (1 : ℚ) < ((s ^ 2).den : ℚ) := by
      have h2 : 2 ≤ s.den := by
        have := s.den_pos
        omega
      have h4' : 4 ≤ (s ^ 2).den := by
        rw [Rat.den_pow]
        nlinarith
      exact_mod_cast (show 1 < (s ^ 2).den by omega)
    -- Every `U (c / t ^ k)` with `t` the denominator of `s ^ 2`.
    have shrink (k : ℕ) : U (c * (1 / ((s ^ 2).den : ℚ) ^ k)) ∈ φ.range := by
      have hst := step W hc huH (φ a) ⟨a, rfl⟩ (by rw [hsa]; exact h0)
        (by rw [hsa]; exact h4) k
      rwa [hsa] at hst
    let A : AddSubgroup ℚ :=
      { carrier := {x | U (c * x) ∈ φ.range}
        zero_mem' := by
          show U (c * 0) ∈ φ.range
          rw [mul_zero, U_zero]
          exact φ.range.one_mem
        add_mem' := by
          intro x y hx hy
          have hx' : U (c * x) ∈ φ.range := hx
          have hy' : U (c * y) ∈ φ.range := hy
          show U (c * (x + y)) ∈ φ.range
          rw [mul_add, U_add]
          exact φ.range.mul_mem hx' hy'
        neg_mem' := by
          intro x hx
          have hx' : U (c * x) ∈ φ.range := hx
          show U (c * -x) ∈ φ.range
          have hm := U_int_mem hx' (-1)
          simpa [mul_neg] using hm }
    have hA : A = ⊤ := by
      apply Local.full_additive
      intro p _ m hm
      obtain ⟨a', q', hq', hn⟩ := unbounded_differences h hi u hne p m hm
      have hq'c : c * φ a' 1 0 = q' := by
        apply Rat.cast_injective (α := ℂ)
        rw [← slope a', hq']
      have hq0 : q' ≠ 0 := by
        intro hz
        rw [hz] at hn
        norm_num at hn
      obtain ⟨K, hK⟩ := pow_unbounded_of_one_lt |q'| ht2
      have hT0 : (0 : ℚ) < ((s ^ 2).den : ℚ) ^ K := pow_pos hd0 K
      have hT : ((s ^ 2).den : ℚ) ^ K ≠ 0 := hT0.ne'
      have hc' : c * (1 / ((s ^ 2).den : ℚ) ^ K) ≠ 0 :=
        mul_ne_zero hc (one_div_ne_zero hT)
      have hs'eq : c * (1 / ((s ^ 2).den : ℚ) ^ K) * φ a' 1 0 =
          q' * (1 / ((s ^ 2).den : ℚ) ^ K) := by
        rw [← hq'c]
        ring
      have hs'0 : c * (1 / ((s ^ 2).den : ℚ) ^ K) * φ a' 1 0 ≠ 0 := by
        rw [hs'eq]
        exact mul_ne_zero hq0 (one_div_ne_zero hT)
      have hs'4 : (c * (1 / ((s ^ 2).den : ℚ) ^ K) * φ a' 1 0) ^ 2 < 4 := by
        rw [hs'eq]
        apply sq_lt_four
        rw [abs_mul, abs_of_pos (one_div_pos.mpr hT0), mul_one_div, div_lt_one hT0]
        exact hK
      have hstep := step W hc' (shrink K) (φ a') ⟨a', rfl⟩ hs'0 hs'4 1
      generalize hσ : c * (1 / ((s ^ 2).den : ℚ) ^ K) * φ a' 1 0 = σ at hstep hs'eq
      have hD : (σ.den : ℚ) ≠ 0 := by exact_mod_cast σ.den_ne_zero
      refine ⟨1 / ((s ^ 2).den : ℚ) ^ K * (1 / (σ.den : ℚ) ^ 2), ?_, ?_⟩
      · show U (c * (1 / ((s ^ 2).den : ℚ) ^ K * (1 / (σ.den : ℚ) ^ 2))) ∈ φ.range
        have eq : c * (1 / ((s ^ 2).den : ℚ) ^ K * (1 / (σ.den : ℚ) ^ 2)) =
            c * (1 / ((s ^ 2).den : ℚ) ^ K) * (1 / ((σ ^ 2).den : ℚ) ^ 1) := by
          rw [Rat.den_pow σ 2, Nat.cast_pow, pow_one]
          ring
        rw [eq]
        exact hstep
      · have hw : ((σ.num * (((s ^ 2).den ^ K : ℕ) : ℤ) ^ 2 * (σ.den : ℤ) : ℤ) : ℚ) =
            (σ.num : ℚ) * (((s ^ 2).den : ℚ) ^ K) ^ 2 * (σ.den : ℚ) := by
          push_cast
          ring
        have hqw : q' = 1 / ((s ^ 2).den : ℚ) ^ K * (1 / (σ.den : ℚ) ^ 2) *
            ((σ.num * (((s ^ 2).den ^ K : ℕ) : ℤ) ^ 2 * (σ.den : ℤ) : ℤ) : ℚ) := by
          rw [hw]
          exact rat_identity q' σ (((s ^ 2).den : ℚ) ^ K) σ.num σ.den hT hD hs'eq
            (Rat.num_div_den σ)
        exact norm_bound p m q' _ _ hqw hn
    apply (quotient_iff_all_roots h hi).mpr
    refine ⟨u, hne, fun m hm => ?_⟩
    have hmem : (1 / (m : ℚ)) ∈ A := by
      rw [hA]
      exact AddSubgroup.mem_top _
    obtain ⟨z, hz⟩ : U (c * (1 / (m : ℚ))) ∈ φ.range := hmem
    refine ⟨z, (eq_in_form e _ _).mpr ?_⟩
    have hm' : (m : ℚ) ≠ 0 := by exact_mod_cast hm.ne'
    rw [map_pow, hz, hφu, U_nat]
    congr 1
    rw [mul_comm (m : ℚ), mul_assoc, one_div, inv_mul_cancel₀ hm', mul_one]

/-- **Conditional criterion.** Under `Hypothesis`, the quotient exists if and
    only if some element of trace two has a slope `s` with `0 < s ^ 2 < 4`.
    Equivalently, `u` times some conjugate of itself has trace in `(-2, 2)`. -/
theorem quotient_iff_elliptic (W : Hypothesis) (h : SpringerProperty G) {ρ : G →* CM 2}
    (hi : Irred ρ) :
    (∃ N : Subgroup G, ∃ _ : N.Normal, Nonempty (G ⧸ N ≃* S)) ↔
      ∃ (u a : G) (s : ℚ), (ρ u).trace = 2 ∧
        (s : ℂ) = (ρ (u * a)).trace - (ρ a).trace ∧ s ≠ 0 ∧ s ^ 2 < 4 := by
  constructor
  · intro hq
    obtain ⟨u, a, hu, hd⟩ := pair_of_quotient h hi hq
    refine ⟨u, a, 1, hu, ?_, one_ne_zero, by norm_num⟩
    rw [hd]
    norm_num
  · rintro ⟨u, a, s, hu, hs, h0, h4⟩
    exact quotient_of_elliptic W h hi u a s hu hs h0 h4

#print axioms quotient_of_elliptic
#print axioms quotient_iff_elliptic

end
end Springer.TwoParabolic
