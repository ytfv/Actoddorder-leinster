import Mathlib

/-!
# Arithmetic for the odd Frobenius correction

The formulas in this file are the integer-linear algebra extracted from
research/odd-frobenius-p3-correction.md. They do not assert the underlying
normal-subgroup or center classification; those are separate group-theoretic
formalisation targets.
-/

namespace Leinster

/-- Proper-normal-subgroup order sum for the p^4 mixed-conductor core. -/
def p4CoreS (p U0 U2 U3 : ℤ) : ℤ :=
  (1 + p) * U0 + p ^ 2 * U2 + p ^ 3 * U3

/-- Sum weighted by the p-torsion in quotient centers. -/
def p4CoreT1 (p U0 U2 U3 U4 : ℤ) : ℤ :=
  2 * p * U0 + (2 * p ^ 2 - p) * U2 +
    (2 * p ^ 3 - p ^ 2) * U3 + (p ^ 4 - p ^ 3) * U4

/-- Sum weighted by the p^2-torsion in quotient centers. -/
def p4CoreT2 (p U0 U2 U3 U4 : ℤ) : ℤ :=
  2 * p * U0 + (3 * p ^ 2 - 2 * p) * U2 +
    (3 * p ^ 3 - 2 * p ^ 2) * U3 + (2 * p ^ 4 - 2 * p ^ 3) * U4

/-- Sum weighted by the p^3-torsion in quotient centers. -/
def p4CoreT3 (p U0 U2 U3 U4 : ℤ) : ℤ :=
  2 * p * U0 + (3 * p ^ 2 - 2 * p) * U2 +
    (4 * p ^ 3 - 3 * p ^ 2) * U3 + (3 * p ^ 4 - 3 * p ^ 3) * U4

/-- The combined invariant appearing with the prime Frobenius kernel. -/
def p4CoreL (p U0 U2 U3 U4 : ℤ) : ℤ :=
  p4CoreS p U0 U2 U3 +
    p * p4CoreT1 p U0 U2 U3 U4 +
    p ^ 2 * p4CoreT2 p U0 U2 U3 U4 +
    p ^ 3 * p4CoreT3 p U0 U2 U3 U4

/-- Exact expansion of the combined invariant. -/
theorem p4CoreL_expansion (p U0 U2 U3 U4 : ℤ) :
    p4CoreL p U0 U2 U3 U4 =
      (2 * p ^ 4 + 2 * p ^ 3 + 2 * p ^ 2 + p + 1) * U0 +
      (p ^ 4 * (3 * p + 1)) * U2 +
      (4 * p ^ 6) * U3 +
      (p ^ 4 * (p - 1) * (3 * p ^ 2 + 2 * p + 1)) * U4 := by
  simp [p4CoreL, p4CoreS, p4CoreT1, p4CoreT2, p4CoreT3]
  ring

/-- The two profile variables map to (S,L) with nonzero determinant. -/
theorem p4ProfileDeterminant (p : ℤ) :
    p ^ 2 * (4 * p ^ 6) - p ^ 3 * (p ^ 4 * (3 * p + 1)) =
      p ^ 7 * (p - 1) := by
  ring

/-- For p>1, the profile map has strictly positive determinant. -/
theorem p4ProfileDeterminant_pos {p : ℤ} (hp : 1 < p) :
    0 < p ^ 7 * (p - 1) := by
  have hp0 : 0 < p := by linarith
  have hpow : 0 < p ^ 7 := by positivity
  exact mul_pos hpow (by linarith)

/-- The odd Frobenius Leinster equation is equivalent to the compact
linear equation in S and L. -/
theorem oddFrobeniusEquation_iff
    (p u S T1 T2 T3 B : ℤ) :
    (u + 1) * S + u * (p * T1 + p ^ 2 * T2 + p ^ 3 * T3) =
        (u * (p ^ 3 - p ^ 2 - p - 1) - 1) * B
      ↔
    S + u * (S + p * T1 + p ^ 2 * T2 + p ^ 3 * T3) =
        u * (p ^ 3 - p ^ 2 - p - 1) * B - B := by
  constructor <;> intro h <;> linarith

/--
The compact odd-Frobenius Leinster equation forces the complement prime
(or, more generally, the complement parameter) to divide the total
normal-subgroup sum S+B of the core.  This is the reduction modulo u
that must be imposed when selecting the Frobenius kernel prime.
-/
theorem oddFrobeniusEquation_forces_dvd
    (p u S L B : ℤ)
    (h : S + u * L =
      (u * (p ^ 3 - p ^ 2 - p - 1) - 1) * B) :
    u ∣ S + B := by
  refine ⟨(p ^ 3 - p ^ 2 - p - 1) * B - L, ?_⟩
  nlinarith

/--
Equivalently, the total core normal-subgroup sum is zero modulo the
Frobenius complement parameter.
-/
theorem oddFrobeniusEquation_mod
    (p u S L B : ℤ)
    (h : S + u * L =
      (u * (p ^ 3 - p ^ 2 - p - 1) - 1) * B) :
    S + B = u * ((p ^ 3 - p ^ 2 - p - 1) * B - L) := by
  nlinarith


/--
After adjoining the coprime factors C_r and C_5, the proper-normal sum
acquires an extra contribution from N₀=B₀ with a proper cyclic-factor
subgroup. Here S₀ is the proper-normal sum of B₀.
-/
def p4AugmentedS (r B0 S0 : ℤ) : ℤ :=
  6 * (r + 1) * S0 + (r + 6) * B0

/-- The corresponding correction to each p-center-weighted sum. -/
def p4AugmentedT (r B0 T0 : ℤ) : ℤ :=
  6 * (r + 1) * T0 + (r + 6) * B0


/--
The full order term and the augmented center-weighted term share the
factor 6(r+1). This is the key factorization for the p-adic valuation
argument; considering T_s^B alone would miss the cancellation.
-/
theorem p4AugmentedOrderPlusT_factorization
    (r B0 T0 : ℤ) :
    5 * r * B0 + p4AugmentedT r B0 T0 =
      6 * (r + 1) * (B0 + T0) := by
  simp [p4AugmentedT]
  ring

/-- The proper-normal sum has the analogous full-sum factorization. -/
theorem p4AugmentedOrderPlusS_factorization
    (r B0 S0 : ℤ) :
    5 * r * B0 + p4AugmentedS r B0 S0 =
      6 * (r + 1) * (B0 + S0) := by
  simp [p4AugmentedS]
  ring

/-- Each core center-weighted sum is divisible by p. -/
theorem p_dvd_p4CoreT1 (p U0 U2 U3 U4 : ℤ) :
    p ∣ p4CoreT1 p U0 U2 U3 U4 := by
  refine ⟨2 * U0 + (2 * p - 1) * U2 +
    (2 * p ^ 2 - p) * U3 + (p ^ 3 - p ^ 2) * U4, ?_⟩
  unfold p4CoreT1
  ring

theorem p_dvd_p4CoreT2 (p U0 U2 U3 U4 : ℤ) :
    p ∣ p4CoreT2 p U0 U2 U3 U4 := by
  refine ⟨2 * U0 + (3 * p - 2) * U2 +
    (3 * p ^ 2 - 2 * p) * U3 + (2 * p ^ 3 - 2 * p ^ 2) * U4, ?_⟩
  unfold p4CoreT2
  ring

theorem p_dvd_p4CoreT3 (p U0 U2 U3 U4 : ℤ) :
    p ∣ p4CoreT3 p U0 U2 U3 U4 := by
  refine ⟨2 * U0 + (3 * p - 2) * U2 +
    (4 * p ^ 2 - 3 * p) * U3 + (3 * p ^ 3 - 3 * p ^ 2) * U4, ?_⟩
  unfold p4CoreT3
  ring

/-- The combined center-weighted invariant for B₀ × C_r × C₅. -/
def p4AugmentedL (p r B0 S0 T1 T2 T3 : ℤ) : ℤ :=
  p4AugmentedS r B0 S0 +
    p * p4AugmentedT r B0 T1 +
    p ^ 2 * p4AugmentedT r B0 T2 +
    p ^ 3 * p4AugmentedT r B0 T3

/--
Exact relation between the augmented invariant and the B₀ invariant.
The added term is profile-independent because |B₀|=p⁴U₄.
-/
theorem p4AugmentedL_expansion (p r U0 U2 U3 U4 : ℤ) :
    p4AugmentedL p r (p ^ 4 * U4)
        (p4CoreS p U0 U2 U3)
        (p4CoreT1 p U0 U2 U3 U4)
        (p4CoreT2 p U0 U2 U3 U4)
        (p4CoreT3 p U0 U2 U3 U4)
      =
    6 * (r + 1) * p4CoreL p U0 U2 U3 U4 +
      (r + 6) * p ^ 4 * U4 * (1 + p + p ^ 2 + p ^ 3) := by
  simp [p4AugmentedL, p4AugmentedS, p4AugmentedT, p4CoreL]
  ring

/--
The profile coefficient matrix is scaled by 6(r+1) after adjoining
C_r × C_5. Its determinant remains nonzero for p>1 and r≥0.
-/
theorem p4AugmentedProfileDeterminant (p r : ℤ) :
    (6 * (r + 1) * p ^ 2) * (6 * (r + 1) * (4 * p ^ 6)) -
      (6 * (r + 1) * p ^ 3) * (6 * (r + 1) * (p ^ 4 * (3 * p + 1))) =
        (6 * (r + 1)) ^ 2 * p ^ 7 * (p - 1) := by
  ring

/--
For the square correction parameter u = r^2, the necessary divisibility
u | 6(r+1)D₀ forces r^2 | D₀ whenever r^2 is coprime to 6(r+1).
For prime r > 3 this coprimality holds; the group-theoretic route must
therefore arrange an unexpectedly strong square divisibility in D₀.
-/
theorem square_correction_forces_dvd_core
    (r D₀ : ℕ)
    (hcop : Nat.Coprime (r ^ 2) (6 * (r + 1)))
    (hdiv : r ^ 2 ∣ 6 * (r + 1) * D₀) :
    r ^ 2 ∣ D₀ := by
  exact hcop.dvd_of_dvd_mul_left hdiv


/--
Subtracting the target coefficient from the augmented invariant leaves
a sum with four strictly positive coefficients.  This identity exposes
a global obstruction in the proposed p^4-core/Frobenius correction.
-/
theorem p4AugmentedL_minus_target_expansion
    (p r U0 U2 U3 U4 : ℤ) :
    p4AugmentedL p r (p ^ 4 * U4)
        (p4CoreS p U0 U2 U3)
        (p4CoreT1 p U0 U2 U3 U4)
        (p4CoreT2 p U0 U2 U3 U4)
        (p4CoreT3 p U0 U2 U3 U4)
      - (p ^ 3 - p ^ 2 - p - 1) * (5 * r * p ^ 4 * U4)
      =
        6 * (r + 1) * (2 * p ^ 4 + 2 * p ^ 3 + 2 * p ^ 2 + p + 1) * U0
        + 6 * (r + 1) * (p ^ 4 * (3 * p + 1)) * U2
        + 6 * (r + 1) * (4 * p ^ 6) * U3
        + 2 * p ^ 7 * (7 * r + 12) * U4 := by
  rw [p4AugmentedL_expansion, p4CoreL_expansion]
  ring

/--
The proposed p^4-core odd-Frobenius equation has no positive-parameter
solutions.  Its compact form would force a sum of positive quantities
to be zero.  Thus this entire one-block or multi-block profile family
cannot be repaired merely by solving its profile lattice equation.
-/
theorem p4AugmentedFrobeniusEquation_impossible
    (p r u U0 U2 U3 U4 : ℤ)
    (hp : 1 < p) (hr : 0 < r) (hu : 0 < u)
    (hU0 : 0 < U0) (hU2 : 0 < U2)
    (hU3 : 0 < U3) (hU4 : 0 < U4) :
    p4AugmentedS r (p ^ 4 * U4) (p4CoreS p U0 U2 U3)
      + u * p4AugmentedL p r (p ^ 4 * U4)
          (p4CoreS p U0 U2 U3)
          (p4CoreT1 p U0 U2 U3 U4)
          (p4CoreT2 p U0 U2 U3 U4)
          (p4CoreT3 p U0 U2 U3 U4)
      ≠ (u * (p ^ 3 - p ^ 2 - p - 1) - 1) *
          (5 * r * p ^ 4 * U4) := by
  intro heq
  let B : ℤ := 5 * r * p ^ 4 * U4
  let S : ℤ := p4AugmentedS r (p ^ 4 * U4) (p4CoreS p U0 U2 U3)
  let L : ℤ := p4AugmentedL p r (p ^ 4 * U4)
    (p4CoreS p U0 U2 U3)
    (p4CoreT1 p U0 U2 U3 U4)
    (p4CoreT2 p U0 U2 U3 U4)
    (p4CoreT3 p U0 U2 U3 U4)
  have hB : 0 < B := by
    dsimp [B]
    positivity
  have hS : 0 < S := by
    dsimp [S, p4AugmentedS, p4CoreS]
    positivity
  have hdiff : 0 < L - (p ^ 3 - p ^ 2 - p - 1) * B := by
    dsimp [L, B]
    rw [p4AugmentedL_minus_target_expansion]
    positivity
  have hUL : 0 < u * (L - (p ^ 3 - p ^ 2 - p - 1) * B) :=
    mul_pos hu hdiff
  have hzero : S + u * (L - (p ^ 3 - p ^ 2 - p - 1) * B) + B = 0 := by
    dsimp [S, L, B] at *
    calc
      p4AugmentedS r (p ^ 4 * U4) (p4CoreS p U0 U2 U3)
          + u * (p4AugmentedL p r (p ^ 4 * U4)
              (p4CoreS p U0 U2 U3)
              (p4CoreT1 p U0 U2 U3 U4)
              (p4CoreT2 p U0 U2 U3 U4)
              (p4CoreT3 p U0 U2 U3 U4)
              - (p ^ 3 - p ^ 2 - p - 1) *
                  (5 * r * p ^ 4 * U4))
          + 5 * r * p ^ 4 * U4
          =
        p4AugmentedS r (p ^ 4 * U4) (p4CoreS p U0 U2 U3)
          + u * p4AugmentedL p r (p ^ 4 * U4)
              (p4CoreS p U0 U2 U3)
              (p4CoreT1 p U0 U2 U3 U4)
              (p4CoreT2 p U0 U2 U3 U4)
              (p4CoreT3 p U0 U2 U3 U4)
          - u * (p ^ 3 - p ^ 2 - p - 1) *
              (5 * r * p ^ 4 * U4)
          + 5 * r * p ^ 4 * U4 := by ring
      _ = 0 := by rw [heq]; ring
  nlinarith [hS, hB, hUL, hzero]

end Leinster

/-- If the auxiliary prime r is chosen with u | r+1, then u divides
the full normal-subgroup sum 6(r+1)D₀ of B₀ × C_r × C₅. -/
theorem oddFrobenius_auxiliary_prime_dvd_core_sum
    (u r D₀ : ℤ) (h : u ∣ r + 1) :
    u ∣ 6 * (r + 1) * D₀ := by
  rcases h with ⟨k, hk⟩
  refine ⟨6 * k * D₀, ?_⟩
  rw [hk]
  ring
