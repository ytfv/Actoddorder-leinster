import Mathlib

/-!
# Correct odd Frobenius correction arithmetic

For F = C_u ⋊ C_(p^r), the graph subgroups must be counted by
*isomorphisms* of cyclic common quotients and by their second projections.
The graphs with full second projection alone contribute
u p^r (T_r-S); proper normal second projections contribute additional
nonnegative terms. The full-projection contribution is enough for the
center-chain obstruction formalised below.

The center-chain inequality below then rules out this entire correction
for the p^4 mixed-conductor core.
-/

namespace Leinster

/-- Full normal-subgroup order sum of the p^4 mixed-conductor core. -/
def p4CoreD (p U0 U2 U3 U4 : ℤ) : ℤ :=
  (1 + p) * U0 + p ^ 2 * U2 + p ^ 3 * U3 + p ^ 4 * U4

/-- Sum of |N| over proper normal N with |Z(B/N)[p]| = p. -/
def p4CoreTheta1 (p U0 U2 U3 U4 : ℤ) : ℤ :=
  U0 + p * U2 + p ^ 2 * U3 + p ^ 3 * U4

/-- Sum of |N| over proper normal N with |Z(B/N)[p^2]| = p^2. -/
def p4CoreTheta2 (p U2 U3 U4 : ℤ) : ℤ :=
  U2 + p * U3 + p ^ 2 * U4

/-- Sum of |N| over proper normal N with |Z(B/N)[p^3]| = p^3. -/
def p4CoreTheta3 (p U3 U4 : ℤ) : ℤ :=
  U3 + p * U4

/-- The graph-subgroup invariant for a complement of order p^3. -/
def p4CoreM (p U0 U2 U3 U4 : ℤ) : ℤ :=
  p ^ 3 * p4CoreTheta1 p U0 U2 U3 U4 +
    p ^ 4 * p4CoreTheta2 p U2 U3 U4 +
    p ^ 5 * p4CoreTheta3 p U3 U4

/-- The profile-dependent coefficient paired with p4CoreD. -/
def p4CoreH (p U0 U2 U3 U4 : ℤ) : ℤ :=
  (1 + p + p ^ 2 + p ^ 3) * p4CoreD p U0 U2 U3 U4 +
    (p - 1) * p4CoreM p U0 U2 U3 U4

/-- Exact expansion of the graph-subgroup invariant. -/
theorem p4CoreM_expansion (p U0 U2 U3 U4 : ℤ) :
    p4CoreM p U0 U2 U3 U4 =
      p ^ 3 * U0 + 2 * p ^ 4 * U2 +
        3 * p ^ 5 * U3 + 3 * p ^ 6 * U4 := by
  simp [p4CoreM, p4CoreTheta1, p4CoreTheta2, p4CoreTheta3]
  ring

/-- Exact expansion of the second invariant. -/
theorem p4CoreH_expansion (p U0 U2 U3 U4 : ℤ) :
    p4CoreH p U0 U2 U3 U4 =
      (2 * p ^ 4 + p ^ 3 + 2 * p ^ 2 + 2 * p + 1) * U0 +
      (p ^ 2 * (3 * p ^ 3 - p ^ 2 + p + 1)) * U2 +
      (p ^ 3 * (4 * p ^ 3 - 2 * p ^ 2 + p + 1)) * U3 +
      (p ^ 4 * (4 * p ^ 3 - 2 * p ^ 2 + p + 1)) * U4 := by
  simp [p4CoreH, p4CoreD, p4CoreM, p4CoreTheta1,
    p4CoreTheta2, p4CoreTheta3]
  ring

/-- The two profile variables map to (D,H) with determinant p^7(p-1). -/
theorem p4ProfileDeterminant (p : ℤ) :
    p ^ 2 * (p ^ 3 * (4 * p ^ 3 - 2 * p ^ 2 + p + 1)) -
      p ^ 3 * (p ^ 2 * (3 * p ^ 3 - p ^ 2 + p + 1)) =
        p ^ 7 * (p - 1) := by
  ring

theorem p4ProfileDeterminant_pos {p : ℤ} (hp : 1 < p) :
    0 < p ^ 7 * (p - 1) := by
  have hp0 : 0 < p := by linarith
  have hpow : 0 < p ^ 7 := by positivity
  exact mul_pos hpow (by linarith)

/-- Center-threshold sums scale without an extra whole-group term
when adjoining coprime cyclic factors C_r and C_5. -/
def p4AugmentedTheta (r theta0 : ℤ) : ℤ :=
  6 * (r + 1) * theta0

theorem p4AugmentedTheta_factorization (r theta0 : ℤ) :
    p4AugmentedTheta r theta0 = 6 * (r + 1) * theta0 := rfl

/--
The full weighted sum T_s=Σ|N|·|Z(B/N)[p^s]| has an extra contribution
from N₀=B₀ with a proper subgroup in C_r×C_5. The graph excess T_s-S,
unlike T_s alone, scales by 6(r+1).
-/
def p4AugmentedWeightedT (r B0 T0 : ℤ) : ℤ :=
  6 * (r + 1) * T0 + (r + 6) * B0

theorem p4AugmentedWeightedT_factorization (r B0 T0 : ℤ) :
    p4AugmentedWeightedT r B0 T0 =
      6 * (r + 1) * T0 + (r + 6) * B0 := rfl

/-- Lower bound from all direct-product normal subgroups and the Goursat
graphs whose second projection is the full Frobenius group.  Graphs with
proper normal second projection give additional nonnegative terms.

Here sigma is 1+p+...+p^r, S is the proper-normal-subgroup order sum,
and T is weighted by |Z(B/N)[p^r]|. -/
def oddFrobeniusNormalSum
    (pPow sigma u D S T : ℤ) : ℤ :=
  (1 + u * sigma) * D + u * pPow * (T - S)

/-- If the direct-product terms and full-projection graphs fit below the
Leinster target, their rearranged inequality must hold. -/
theorem oddFrobeniusLowerBound_rearranged
    (pPow sigma sigmaPrev u S T B : ℤ)
    (hsigma : sigma = sigmaPrev + pPow) :
    (1 + u * sigma) * (B + S) + u * pPow * (T - S) ≤
        2 * u * pPow * B
      ↔
    (1 + u * sigmaPrev) * S + u * pPow * T + B ≤
        u * (pPow - sigmaPrev) * B := by
  rw [hsigma]
  constructor <;> intro h <;> nlinarith

/-- In the exact Goursat count, all graph terms are multiples of u.
Consequently the Leinster equation forces u to divide D(B). -/
theorem oddFrobeniusEquation_forces_dvd
    (u sigma D graphSum pPow B : ℤ)
    (h : (1 + u * sigma) * D + u * graphSum =
      2 * u * pPow * B) :
    u ∣ D := by
  refine ⟨2 * pPow * B - graphSum - sigma * D, ?_⟩
  nlinarith

/-- The top-projection Goursat lower bound already rules out the
Leinster equation when the p^r-center sum exceeds |B|. -/
theorem oddFrobeniusCenterChain_no_solution
    (pPow sigmaPrev A u B S T : ℕ)
    (hu : 0 < u) (hB : 0 < B)
    (hA : A < pPow) (hT : B < T)
    (hLe :
      (1 + u * sigmaPrev) * S + u * pPow * T + B ≤
        u * A * B) :
    False := by
  have hpPow : 0 < pPow := by omega
  have hmul : u * pPow * B < u * pPow * T :=
    Nat.mul_lt_mul_of_pos_left hT (Nat.mul_pos hu hpPow)
  have hleft :
      u * pPow * B <
        (1 + u * sigmaPrev) * S + u * pPow * T + B := by
    omega
  have hmul' : A * (u * B) < pPow * (u * B) :=
    Nat.mul_lt_mul_of_pos_right hA (Nat.mul_pos hu hB)
  have hright : u * A * B < u * pPow * B := by
    simpa [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] using hmul'
  omega

/-- The two unavoidable normal subgroups P and P⋊C_(p^3) already
contribute more than |B₀| to T_r for every r≥1. -/
theorem p4CoreCenterSum_lower_bound
    (p q r : ℕ) (hp : 0 < p) (hq : 0 < q) (hr : 1 ≤ r) :
    p ^ 4 * q ^ (p + 1) <
      (p ^ 4 + p ^ (min r 4)) * q ^ (p + 1) := by
  have hpow : 0 < p ^ (min r 4) := by positivity
  have hbase : p ^ 4 < p ^ 4 + p ^ (min r 4) := by omega
  exact Nat.mul_lt_mul_of_pos_right hbase (by positivity)

/-- Adjoining C_r × C_5 preserves the strict excess of the
center-weighted sum over the group order. -/
theorem p4AugmentedCenterSum_excess
    (r B0 T0 : ℕ) (hr : 0 < r) (hT : B0 < T0) :
    5 * r * B0 < 6 * (r + 1) * T0 := by
  nlinarith



/-- The third center-weighted sum for the p^4 core. -/
def p4CoreT3 (p U0 U2 U3 U4 : ℤ) : ℤ :=
  2 * p * U0 + (3 * p ^ 2 - 2 * p) * U2 +
    (4 * p ^ 3 - 3 * p ^ 2) * U3 +
    (3 * p ^ 4 - 3 * p ^ 3) * U4

/--
For every admissible mixed-conductor profile, the third center-weighted
sum of the p^4 core exceeds its order.  The hypotheses U0,U2,U3 ≥ U4
are satisfied by the profile products because each has at least one
factor (1+q) in place of q.
-/
theorem p4CoreT3_gt_order
    {p U0 U2 U3 U4 : ℤ}
    (hp : 1 ≤ p) (h0 : U4 ≤ U0) (h2 : U4 ≤ U2)
    (h3 : U4 ≤ U3) (hU4 : 0 < U4) :
    p ^ 4 * U4 < p4CoreT3 p U0 U2 U3 U4 := by
  have hdecomp :
      p4CoreT3 p U0 U2 U3 U4 =
        p ^ 4 * U4 +
          2 * p * (U0 - U4) +
          (3 * p ^ 2 - 2 * p) * (U2 - U4) +
          (4 * p ^ 3 - 3 * p ^ 2) * (U3 - U4) +
          (2 * p ^ 4 + p ^ 3) * U4 := by
    simp [p4CoreT3]
    ring
  have hp0 : 0 < p := by linarith
  have hc2 : 0 ≤ 3 * p ^ 2 - 2 * p := by nlinarith
  have hc3 : 0 ≤ 4 * p ^ 3 - 3 * p ^ 2 := by nlinarith
  have hterm0 : 0 ≤ 2 * p * (U0 - U4) :=
    mul_nonneg (by positivity) (by linarith)
  have hterm2 : 0 ≤ (3 * p ^ 2 - 2 * p) * (U2 - U4) :=
    mul_nonneg hc2 (by linarith)
  have hterm3 : 0 ≤ (4 * p ^ 3 - 3 * p ^ 2) * (U3 - U4) :=
    mul_nonneg hc3 (by linarith)
  have hterm4 : 0 < (2 * p ^ 4 + p ^ 3) * U4 :=
    mul_pos (by positivity) hU4
  rw [← sub_pos]
  rw [hdecomp]
  linarith

/--
After adjoining C_r × C_5, the third center-weighted sum still exceeds
the augmented core order.  This makes the p^3 Frobenius correction
overshoot the Leinster target before any other normal subgroups are counted.
-/
theorem p4AugmentedT3_gt_order
    {p r U0 U2 U3 U4 : ℤ}
    (hp : 1 ≤ p) (hr : 0 ≤ r)
    (h0 : U4 ≤ U0) (h2 : U4 ≤ U2) (h3 : U4 ≤ U3)
    (hU4 : 0 < U4) :
    5 * r * (p ^ 4 * U4) <
      p4AugmentedWeightedT r (p ^ 4 * U4)
        (p4CoreT3 p U0 U2 U3 U4) := by
  have hcore := p4CoreT3_gt_order hp h0 h2 h3 hU4
  have hscale :
      6 * (r + 1) * (p ^ 4 * U4) <
        6 * (r + 1) * p4CoreT3 p U0 U2 U3 U4 := by
    exact mul_lt_mul_of_pos_left hcore (by positivity)
  have hbase : 5 * r * (p ^ 4 * U4) <
      6 * (r + 1) * (p ^ 4 * U4) := by
    have hB : 0 < p ^ 4 * U4 := by positivity
    nlinarith
  have hextra : 0 ≤ (r + 6) * (p ^ 4 * U4) := by
    positivity
  unfold p4AugmentedWeightedT
  nlinarith [hscale, hbase, hextra]


end Leinster
