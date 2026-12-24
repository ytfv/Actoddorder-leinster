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
