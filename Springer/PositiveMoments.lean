import Mathlib

/-! Elementary positive moment obstruction for the Springer research track.
These lemmas constrain finite weighted interpolation witnesses; they do not
construct such witnesses in an NIU group or prove the Springer conjecture. -/

namespace Springer.PositiveMoments

open scoped BigOperators

/-- A sum of nonnegative weighted squares vanishes precisely when every
strictly positively weighted term vanishes. -/
theorem weighted_square_sum_eq_zero_iff
    {ι : Type*} (s : Finset ι) (w f : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) :
    (∑ i ∈ s, w i * (f i)^2) = 0 ↔
      ∀ i ∈ s, 0 < w i → f i = 0 := by
  classical
  constructor
  · intro hz i hi hwi
    have hle : w i * (f i)^2 ≤ ∑ j ∈ s, w j * (f j)^2 :=
      Finset.single_le_sum
        (fun j hj => mul_nonneg (hw j hj) (sq_nonneg (f j))) hi
    by_contra hn
    have hp : 0 < w i * (f i)^2 :=
      mul_pos hwi (sq_pos_of_ne_zero hn)
    linarith
  · intro h
    apply Finset.sum_eq_zero
    intro i hi
    by_cases hwi : w i = 0
    · simp [hwi]
    · have hp : 0 < w i := lt_of_le_of_ne (hw i hi) (Ne.symm hwi)
      simp [h i hi hp]

/-- Matching total mass, first moment, and second moment of a positive
weighted family to the point mass at a forces all positive support to a. -/
theorem support_eq_target_of_matching_moments
    {ι : Type*} (s : Finset ι) (w f : ι → ℝ) (a : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hmass : (∑ i ∈ s, w i) = 1)
    (hfirst : (∑ i ∈ s, w i * f i) = a)
    (hsecond : (∑ i ∈ s, w i * (f i)^2) = a^2) :
    ∀ i ∈ s, 0 < w i → f i = a := by
  have hz : (∑ i ∈ s, w i * (f i - a)^2) = 0 := by
    calc
      (∑ i ∈ s, w i * (f i - a)^2) =
          ∑ i ∈ s, (w i * (f i)^2 - 2*a*(w i * f i) + a^2*w i) := by
        apply Finset.sum_congr rfl
        intro i hi
        ring
      _ = (∑ i ∈ s, w i * (f i)^2) -
          2*a*(∑ i ∈ s, w i * f i) + a^2*(∑ i ∈ s, w i) := by
        rw [Finset.sum_add_distrib, Finset.sum_sub_distrib,
          ← Finset.mul_sum, ← Finset.mul_sum]
      _ = 0 := by rw [hsecond, hfirst, hmass]; ring
  intro i hi hwi
  have h := (weighted_square_sum_eq_zero_iff s w (fun j => f j - a) hw).1
    hz i hi hwi
  exact sub_eq_zero.mp h

/-- Equality of positive square moments implies equality of the sets of
test functions vanishing on the positive supports. -/
theorem vanishing_iff_of_matching_square_moments
    {ι κ V : Type*} (s : Finset ι) (t : Finset κ)
    (w : ι → ℝ) (v : κ → ℝ) (x : ι → V) (y : κ → V) (f : V → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hv : ∀ j ∈ t, 0 ≤ v j)
    (hmoment : (∑ i ∈ s, w i * (f (x i))^2) =
      (∑ j ∈ t, v j * (f (y j))^2)) :
    (∀ i ∈ s, 0 < w i → f (x i) = 0) ↔
      (∀ j ∈ t, 0 < v j → f (y j) = 0) := by
  rw [← weighted_square_sum_eq_zero_iff s w (fun i => f (x i)) hw,
      ← weighted_square_sum_eq_zero_iff t v (fun j => f (y j)) hv, hmoment]

/-- Signed interpolation case: the negative support, together with the
target, has exactly the same vanishing test functions as the positive
support, provided the positive square-moment identity holds. -/
theorem vanishing_iff_of_signed_square_moment
    {ι κ V : Type*} (s : Finset ι) (t : Finset κ)
    (w : ι → ℝ) (v : κ → ℝ) (x : ι → V) (y : κ → V)
    (z : V) (f : V → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hv : ∀ j ∈ t, 0 ≤ v j)
    (hmoment : (∑ i ∈ s, w i * (f (x i))^2) =
      (f z)^2 + ∑ j ∈ t, v j * (f (y j))^2) :
    (∀ i ∈ s, 0 < w i → f (x i) = 0) ↔
      f z = 0 ∧ (∀ j ∈ t, 0 < v j → f (y j) = 0) := by
  rw [← weighted_square_sum_eq_zero_iff s w (fun i => f (x i)) hw, hmoment]
  constructor
  · intro hz
    have hnonneg : 0 ≤ ∑ j ∈ t, v j * (f (y j))^2 :=
      Finset.sum_nonneg (fun j hj => mul_nonneg (hv j hj) (sq_nonneg (f (y j))))
    have hfz : f z = 0 := by
      by_contra hn
      have hp : 0 < (f z)^2 := sq_pos_of_ne_zero hn
      linarith
    have hsum : (∑ j ∈ t, v j * (f (y j))^2) = 0 := by
      simpa [hfz] using hz
    exact ⟨hfz, (weighted_square_sum_eq_zero_iff t v (fun j => f (y j)) hv).1 hsum⟩
  · rintro ⟨hfz, h⟩
    have hsum := (weighted_square_sum_eq_zero_iff t v (fun j => f (y j)) hv).2 h
    simp [hfz, hsum]

/-- Applying the signed lemma to every linear functional gives equality of
the linear annihilators of the two support families; the negative family
includes the target. No matrix representation or nondegeneracy hypothesis
is needed for this form of the positive-semidefinite range argument. -/
theorem same_linear_annihilator_of_signed_square_moments
    {ι κ V : Type*} [AddCommGroup V] [Module ℝ V]
    (s : Finset ι) (t : Finset κ)
    (w : ι → ℝ) (v : κ → ℝ) (x : ι → V) (y : κ → V) (z : V)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hv : ∀ j ∈ t, 0 ≤ v j)
    (hmoment : ∀ ℓ : V →ₗ[ℝ] ℝ,
      (∑ i ∈ s, w i * (ℓ (x i))^2) =
        (ℓ z)^2 + ∑ j ∈ t, v j * (ℓ (y j))^2) :
    ∀ ℓ : V →ₗ[ℝ] ℝ,
      (∀ i ∈ s, 0 < w i → ℓ (x i) = 0) ↔
      ℓ z = 0 ∧ (∀ j ∈ t, 0 < v j → ℓ (y j) = 0) := by
  intro ℓ
  exact vanishing_iff_of_signed_square_moment s t w v x y z ℓ hw hv (hmoment ℓ)

/-- The actual spans of the positive support and negative support plus
target coincide. This is the algebraic form of the PSD range identity. -/
theorem same_span_of_signed_square_moments
    {ι κ V : Type*} [AddCommGroup V] [Module ℝ V]
    (s : Finset ι) (t : Finset κ)
    (w : ι → ℝ) (v : κ → ℝ) (x : ι → V) (y : κ → V) (z : V)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hv : ∀ j ∈ t, 0 ≤ v j)
    (hmoment : ∀ ℓ : V →ₗ[ℝ] ℝ,
      (∑ i ∈ s, w i * (ℓ (x i))^2) =
        (ℓ z)^2 + ∑ j ∈ t, v j * (ℓ (y j))^2) :
    Submodule.span ℝ {a : V | ∃ i ∈ s, 0 < w i ∧ x i = a} =
      Submodule.span ℝ (insert z {a : V | ∃ j ∈ t, 0 < v j ∧ y j = a}) := by
  classical
  apply Subspace.dualAnnihilator_inj.mp
  apply SetLike.coe_injective
  rw [Submodule.coe_dualAnnihilator_span, Submodule.coe_dualAnnihilator_span]
  ext ℓ
  change ({a : V | ∃ i ∈ s, 0 < w i ∧ x i = a} ⊆ ↑(LinearMap.ker ℓ)) ↔
    (insert z {a : V | ∃ j ∈ t, 0 < v j ∧ y j = a} ⊆ ↑(LinearMap.ker ℓ))
  have hleft :
      ({a : V | ∃ i ∈ s, 0 < w i ∧ x i = a} ⊆ ↑(LinearMap.ker ℓ)) ↔
        (∀ i ∈ s, 0 < w i → ℓ (x i) = 0) := by
    constructor
    · intro h i hi hp
      exact LinearMap.mem_ker.mp (h ⟨i, hi, hp, rfl⟩)
    · intro h a ha
      rcases ha with ⟨i, hi, hp, rfl⟩
      exact LinearMap.mem_ker.mpr (h i hi hp)
  have hright :
      (insert z {a : V | ∃ j ∈ t, 0 < v j ∧ y j = a} ⊆ ↑(LinearMap.ker ℓ)) ↔
        (ℓ z = 0 ∧ ∀ j ∈ t, 0 < v j → ℓ (y j) = 0) := by
    constructor
    · intro h
      refine ⟨LinearMap.mem_ker.mp (h (by simp)), ?_⟩
      intro j hj hp
      exact LinearMap.mem_ker.mp (h (Set.mem_insert_of_mem z ⟨j, hj, hp, rfl⟩))
    · rintro ⟨hz, h⟩ a ha
      rcases Set.mem_insert_iff.mp ha with rfl | ha
      · exact LinearMap.mem_ker.mpr hz
      · rcases ha with ⟨j, hj, hp, rfl⟩
        exact LinearMap.mem_ker.mpr (h j hj hp)
  rw [hleft, hright]
  exact same_linear_annihilator_of_signed_square_moments s t w v x y z hw hv hmoment ℓ

#print axioms same_span_of_signed_square_moments
#print axioms weighted_square_sum_eq_zero_iff
#print axioms support_eq_target_of_matching_moments
#print axioms vanishing_iff_of_matching_square_moments
#print axioms vanishing_iff_of_signed_square_moment
#print axioms same_linear_annihilator_of_signed_square_moments

end Springer.PositiveMoments
