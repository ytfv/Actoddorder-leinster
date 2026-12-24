import Mathlib

/-!
# An odd-order absolutely irreducible module candidate

Over F_29, let z=7, an element of order 7. The matrices
  A = diag(z, z^2, z^4)
and B the 3-cycle on the coordinate axes satisfy
  A^7 = B^3 = 1,  B A = A^2 B.

Thus they give a 3-dimensional representation of C7 ⋊ C3. The eigenvalues
of A are distinct, and B permutes their eigenspaces transitively. Hence
the module is absolutely irreducible. Its dual has A-eigenvalues
z^-1,z^-2,z^-4, disjoint from z,z^2,z^4, so it is not isomorphic to
the original module.

This is a proposed odd-order replacement for the GL_d(F2) module used in
Gu's infinitude construction. The matrix identities are checked here;
the representation-theoretic consequences and the full lattice construction
are not yet formalised.
-/

namespace Leinster.OddModule

abbrev F := ZMod 29
abbrev I := Fin 3

/-- The diagonal element with eigenvalues z, z^2, z^4. -/
def A : Matrix I I F :=
  fun i j =>
    if i = j then
      if i = 0 then 7 else if i = 1 then 20 else 23
    else 0

/-- The coordinate 3-cycle e₀ ↦ e₂ ↦ e₁ ↦ e₀. -/
def B : Matrix I I F :=
  fun i j =>
    if (i = 2 ∧ j = 0) ∨ (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 2)
    then 1 else 0

/-- The diagonal generator has order dividing seven. -/
theorem A_pow_seven : A ^ 7 = 1 := by
  decide

/-- The permutation generator has order dividing three. -/
theorem B_pow_three : B ^ 3 = 1 := by
  decide

/-- A is nontrivial, so its order is exactly seven. -/
theorem A_ne_one : A ≠ 1 := by
  decide

/-- B is nontrivial, so its order is exactly three. -/
theorem B_ne_one : B ≠ 1 := by
  decide

/-- The square of B is not the identity (a second exact-order certificate). -/
theorem B_sq_ne_one : B ^ 2 ≠ 1 := by
  decide

/-- The defining semidirect-product relation. -/
theorem B_A_relation : B * A = A ^ 2 * B := by
  decide

/-- The three eigenvalues of A are pairwise distinct. -/
theorem eigenvalues_distinct :
    (7 : F) ≠ 20 ∧ (7 : F) ≠ 23 ∧ (20 : F) ≠ 23 := by
  decide

/-- The eigenvalues of the dual action are disjoint from those of A. -/
theorem dual_eigenvalues_disjoint :
    ({(7 : F), 20, 23} : Finset F) ∩
      ({25, 16, 24} : Finset F) = ∅ := by
  decide

end Leinster.OddModule

/-!
## Concrete cube-core module over F_311

The prime 311 satisfies 311 ≡ 1 (mod 31).  The element 7 has order
31 in F_311, so the diagonal character orbit
7, 7^5, 7^25 supports the three-dimensional module used in the
C_31 ⋊ C_3 cube-core construction.
-/

namespace CubeCoreModule

set_option maxRecDepth 100000

abbrev F := ZMod 311
abbrev I := Fin 3

/-- The diagonal action of the order-31 generator. -/
def A : Matrix I I F :=
  fun i j =>
    if i = j then
      if i = 0 then 7 else if i = 1 then 13 else 270
    else 0

/-- The coordinate cycle implementing exponentiation by five. -/
def B : Matrix I I F :=
  fun i j =>
    if (i = 2 ∧ j = 0) ∨ (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 2)
    then 1 else 0

/-- The diagonal generator has order dividing 31. -/
theorem A_pow_31 : A ^ 31 = 1 := by
  decide

/-- The coordinate cycle has order dividing three. -/
theorem B_pow_three : B ^ 3 = 1 := by
  decide

/-- The semidirect-product relation for C_31 ⋊ C_3. -/
theorem B_A_relation : B * A = A ^ 5 * B := by
  decide

/-- The three eigenvalues are pairwise distinct. -/
theorem eigenvalues_distinct :
    (7 : F) ≠ 13 ∧ (7 : F) ≠ 270 ∧ (13 : F) ≠ 270 := by
  decide

end CubeCoreModule


namespace Leinster

/-!
## Exact correction ratio for the odd-characteristic module family

Conditional on the representation and normal-subgroup classification
recorded in the research dossier, the proposed core has ratio
(29 q^3 + 1)/(21 q^3).  The following arithmetic lemmas isolate the
correction ratio and show that a fixed correction cannot serve two
different field-size parameters.
-/

/-- Predicted normal-subgroup-order ratio of the F_q^3 extension. -/
def oddModuleExtensionRatio (q : ℕ) : ℚ :=
  (29 * (q : ℚ) ^ 3 + 1) / (21 * (q : ℚ) ^ 3)

/-- The exact correction ratio required by the Leinster equation. -/
def oddModuleCorrectionRatio (q : ℕ) : ℚ :=
  2 / oddModuleExtensionRatio q

/-- The correction equation in denominator-cleared form. -/
theorem oddModuleCorrectionRatio_eq (q : ℕ) (hq : 0 < q) :
    oddModuleCorrectionRatio q =
      42 * (q : ℚ) ^ 3 / (29 * (q : ℚ) ^ 3 + 1) := by
  have hqQ : (q : ℚ) ≠ 0 := by
    exact_mod_cast (Nat.ne_of_gt hq)
  have hden : 29 * (q : ℚ) ^ 3 + 1 ≠ 0 := by positivity
  unfold oddModuleCorrectionRatio oddModuleExtensionRatio
  field_simp
  <;> ring

/-- The q=29 correction target is an explicit reduced rational. -/
theorem oddModuleCorrectionRatio_29 :
    oddModuleCorrectionRatio 29 = (512169 : ℚ) / 353641 := by
  norm_num [oddModuleCorrectionRatio, oddModuleExtensionRatio]

/-- The correction target strictly increases with the field-size parameter. -/
theorem oddModuleCorrectionRatio_strictMono :
    StrictMono (fun q : ℕ => oddModuleCorrectionRatio q) := by
  intro q r hqr
  change oddModuleCorrectionRatio q < oddModuleCorrectionRatio r
  by_cases hq : q = 0
  · subst q
    have hr : 0 < r := by omega
    rw [oddModuleCorrectionRatio_eq r hr]
    norm_num [oddModuleCorrectionRatio, oddModuleExtensionRatio]
    positivity
  · have hqpos : 0 < q := Nat.pos_of_ne_zero hq
    have hrpos : 0 < r := by omega
    rw [oddModuleCorrectionRatio_eq q hqpos,
      oddModuleCorrectionRatio_eq r hrpos]
    have hxy : (q : ℚ) < (r : ℚ) := by exact_mod_cast hqr
    have hcube : (q : ℚ) ^ 3 < (r : ℚ) ^ 3 := by
      have hfactor : 0 <
          (r : ℚ) ^ 2 + (r : ℚ) * (q : ℚ) + (q : ℚ) ^ 2 := by
        positivity
      have hdiff : (0 : ℚ) < (r : ℚ) - (q : ℚ) := sub_pos.mpr hxy
      nlinarith [mul_pos hdiff hfactor]
    have hqden : (0 : ℚ) < 29 * (q : ℚ) ^ 3 + 1 := by positivity
    have hrden : (0 : ℚ) < 29 * (r : ℚ) ^ 3 + 1 := by positivity
    apply (div_lt_div_iff₀ hqden hrden).2
    nlinarith [hcube]

/-- A fixed correction ratio can match at most one field-size parameter. -/
theorem oddModuleCorrectionRatio_eq_iff (q r : ℕ) :
    oddModuleCorrectionRatio q = oddModuleCorrectionRatio r ↔ q = r := by
  constructor
  · intro h
    exact oddModuleCorrectionRatio_strictMono.injective h
  · rintro rfl
    rfl


/-- The residual correction ratio after removing a cyclic C₉ factor. -/
def oddModuleResidualCorrectionRatio (q : ℕ) : ℚ :=
  378 * (q : ℚ) ^ 3 / (13 * (29 * (q : ℚ) ^ 3 + 1))

/--
For q ≥ 29, the residual correction ratio lies strictly between the
possible abundancy ranges of three-normal-subgroup Frobenius groups with
odd cyclic complement order R and kernel order m > R.
-/
theorem oddModule_residual_ratio_not_frobenius
    (q R m : ℕ) (hq : 29 ≤ q) (hRodd : Odd R) (hRm : R < m)
    (hEq :
      (1 : ℚ) + 1 / (R : ℚ) +
          1 / ((R : ℚ) * (m : ℚ)) =
        oddModuleResidualCorrectionRatio q) : False := by
  have hRpos : 0 < R := by
    rcases hRodd with ⟨k, hk⟩
    omega
  have hmpos : 0 < m := by omega
  have hRposQ : (0 : ℚ) < (R : ℚ) := by exact_mod_cast hRpos
  have hmposQ : (0 : ℚ) < (m : ℚ) := by exact_mod_cast hmpos
  by_cases hsmall : R ≤ 377
  · have hrecip : (1 : ℚ) / 377 ≤ 1 / (R : ℚ) := by
      apply (div_le_div_iff₀ (by norm_num) hRposQ).2
      have hsmallQ : (R : ℚ) ≤ 377 := by exact_mod_cast hsmall
      simpa using hsmallQ
    have hleft :
        1 + (1 : ℚ) / 377 ≤
          1 + 1 / (R : ℚ) + 1 / ((R : ℚ) * (m : ℚ)) := by
      have hpos : 0 < 1 / ((R : ℚ) * (m : ℚ)) := by positivity
      linarith
    have hright :
        oddModuleResidualCorrectionRatio q < 1 + (1 : ℚ) / 377 := by
      unfold oddModuleResidualCorrectionRatio
      have hden : 0 < 13 * (29 * (q : ℚ) ^ 3 + 1) := by positivity
      have hfrac :
          378 * (q : ℚ) ^ 3 /
              (13 * (29 * (q : ℚ) ^ 3 + 1)) < 378 / 377 := by
        apply (div_lt_div_iff₀ hden (by norm_num : (0 : ℚ) < 377)).2
        nlinarith
      norm_num at hfrac ⊢
      exact hfrac
    linarith
  · have hlarge : 379 ≤ R := by
      rcases hRodd with ⟨k, hk⟩
      omega
    have hmLarge : 380 ≤ m := by omega
    have hrecipR : 1 / (R : ℚ) ≤ (1 : ℚ) / 379 := by
      apply (div_le_div_iff₀ hRposQ (by norm_num)).2
      have hlargeQ : (379 : ℚ) ≤ (R : ℚ) := by exact_mod_cast hlarge
      simpa using hlargeQ
    have hrecipRM :
        1 / ((R : ℚ) * (m : ℚ)) ≤ (1 : ℚ) / (379 * 380) := by
      apply (div_le_div_iff₀ (mul_pos hRposQ hmposQ) (by norm_num)).2
      have hmul : 379 * 380 ≤ R * m := by nlinarith
      have hmulQ : (379 : ℚ) * 380 ≤ (R : ℚ) * (m : ℚ) := by
        simpa using (show (379 : ℚ) * 380 ≤ (R : ℚ) * (m : ℚ) by exact_mod_cast hmul)
      simpa using hmulQ
    have hleft :
        1 + 1 / (R : ℚ) + 1 / ((R : ℚ) * (m : ℚ)) ≤
          1 + (1 : ℚ) / 379 + 1 / (379 * 380) := by
      linarith
    have hqQ : (29 : ℚ) ≤ (q : ℚ) := by exact_mod_cast hq
    have hcube : (29 : ℚ) ^ 3 ≤ (q : ℚ) ^ 3 := by
      have hdiff : 0 ≤ (q : ℚ) - 29 := sub_nonneg.mpr hqQ
      have hfactor :
          0 ≤ (q : ℚ) ^ 2 + 29 * (q : ℚ) + 29 ^ 2 := by positivity
      nlinarith [mul_nonneg hdiff hfactor]
    have hmono :
        (378 : ℚ) * 29 ^ 3 / (13 * (29 * 29 ^ 3 + 1)) ≤
          oddModuleResidualCorrectionRatio q := by
      unfold oddModuleResidualCorrectionRatio
      apply (div_le_div_iff₀ (by positivity) (by positivity)).2
      nlinarith [hcube]
    have hnumeric :
        1 + (1 : ℚ) / 379 + 1 / (379 * 380) <
          (378 : ℚ) * 29 ^ 3 / (13 * (29 * 29 ^ 3 + 1)) := by
      norm_num
    have hright :
        1 + (1 : ℚ) / 379 + 1 / (379 * 380) <
          oddModuleResidualCorrectionRatio q := lt_of_lt_of_le hnumeric hmono
    linarith


end Leinster
