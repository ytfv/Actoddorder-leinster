import Mathlib

/-! A spectral Vandermonde lemma independent of the integral-shear assumption.
It is intended for the symmetric power step of Springer's problem, not as a
proof of the remaining existence of an integral pair. -/

namespace Springer.SpectralInterpolation
open Matrix

abbrev CMat (n : ℕ) := Matrix (Fin n) (Fin n) ℂ

/-- A finite family of distinct spectral values separates coefficients. -/
lemma spectral_coefficients {n : ℕ} (eigen : Fin n → ℂ)
    (hinj : Function.Injective eigen) (c : Fin n → ℂ)
    (h : ∀ m : ℕ, ∑ i, c i * (eigen i)^m = 0) :
    c = 0 := by
  refine Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero (f := eigen) hinj ?_
  intro j
  exact h j.val

/-- Powers of a diagonal matrix act coordinatewise. -/
lemma diagonal_pow_mulVec {n : ℕ} (eigen : Fin n → ℂ) (m : ℕ)
    (v : Fin n → ℂ) (i : Fin n) :
    ((Matrix.diagonal eigen)^m *ᵥ v) i = (eigen i)^m * v i := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [pow_succ', ← Matrix.mulVec_mulVec, Matrix.mulVec_diagonal]
    rw [ih]
    rw [pow_succ']
    ring

variable {G : Type*} [Group G]

/-- A diagonal element of simple spectrum, together with nonzero matrix
    coefficients between every pair of spectral lines, separates any
    nonzero vector and covector by a group element. -/
theorem spectral_orbit {n : ℕ} (R : G →* CMat n) (d : G) (eigen : Fin n → ℂ)
    (heigen : Function.Injective eigen) (hd : R d = Matrix.diagonal eigen)
    (mix : ∀ i j : Fin n, ∃ a : G, R a j i ≠ 0)
    (v b : Fin n → ℂ) (hv : v ≠ 0) (hb : b ≠ 0) :
    ∃ g : G, b ⬝ᵥ (R g *ᵥ v) ≠ 0 := by
  by_contra! hz
  have sep (g : G) (j : Fin n) : b j * (R g *ᵥ v) j = 0 := by
    let c : Fin n → ℂ := fun i => b i * (R g *ᵥ v) i
    have h (m : ℕ) : ∑ i, c i * (eigen i)^m = 0 := by
      have z := hz (d^m * g)
      rw [map_mul, map_pow, hd, ← Matrix.mulVec_mulVec] at z
      rw [← z]
      unfold dotProduct
      apply Finset.sum_congr rfl
      intro i _
      rw [diagonal_pow_mulVec]
      dsimp [c]
      ring
    have hc := spectral_coefficients eigen heigen c h
    exact congrFun hc j
  obtain ⟨j, hj⟩ : ∃ j, b j ≠ 0 := by
    by_contra! h
    exact hb (funext h)
  obtain ⟨i, hi⟩ : ∃ i, v i ≠ 0 := by
    by_contra! h
    exact hv (funext h)
  obtain ⟨a, ha⟩ := mix i j
  let c : Fin n → ℂ := fun k => R a j k * v k
  have h (m : ℕ) : ∑ k, c k * (eigen k)^m = 0 := by
    have z := (mul_eq_zero.mp (sep (a * d^m) j)).resolve_left hj
    rw [map_mul, map_pow, hd, ← Matrix.mulVec_mulVec] at z
    rw [← z]
    change (∑ k, c k * (eigen k)^m) = ∑ k, R a j k * ((Matrix.diagonal eigen)^m *ᵥ v) k
    apply Finset.sum_congr rfl
    intro k _
    rw [diagonal_pow_mulVec]
    dsimp [c]
    ring
  have hc := spectral_coefficients eigen heigen c h
  exact hi ((mul_eq_zero.mp (congrFun hc i)).resolve_left ha)

#print axioms spectral_orbit

end Springer.SpectralInterpolation
