import Mathlib

/-!
# Correct odd Frobenius correction arithmetic

For F = C_u ⋊ C_(p^r), the normal-subgroup sum is not obtained by simply
adding u p^s (|B|+T_s) for every s.  The Goursat graph subgroups must be
counted by *isomorphisms* of cyclic common quotients.  Their total is
u p^r (T_r-S), where S is the proper-normal-subgroup order sum and
T_r weights each proper N by |Z(B/N)[p^r]|.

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

/-- The center-threshold sums scale without an extra whole-group term
when adjoining coprime cyclic factors C_r and C_5. -/
def p4AugmentedTheta (r theta0 : ℤ) : ℤ :=
  6 * (r + 1) * theta0

theorem p4AugmentedTheta_factorization (r theta0 : ℤ) :
    p4AugmentedTheta r theta0 = 6 * (r + 1) * theta0 := rfl

/-- Correct Goursat normal-subgroup sum for F=C_u ⋊ C_(p^r).

Here sigma is 1+p+...+p^r, S is the proper-normal-subgroup order sum,
and T is the sum weighted by |Z(B/N)[p^r]|. -/
def oddFrobeniusNormalSum
    (pPow sigma u D S T : ℤ) : ℤ :=
  (1 + u * sigma) * D + u * pPow * (T - S)

/-- Rewriting the correct product equation in terms of S and T. -/
theorem oddFrobeniusEquation_rearranged
    (pPow sigma sigmaPrev u S T B : ℤ)
    (hsigma : sigma = sigmaPrev + pPow) :
    (1 + u * sigma) * (B + S) + u * pPow * (T - S) =
        2 * u * pPow * B
      ↔
    (1 + u * sigmaPrev) * S + u * pPow * T =
        (2 * u * pPow - (1 + u * sigma)) * B := by
  rw [hsigma]
  constructor <;> intro h <;> nlinarith

/-- The corrected Frobenius equation forces u to divide D(B)=B+S. -/
theorem oddFrobeniusEquation_forces_dvd
    (pPow sigma u B S T : ℤ)
    (h : (1 + u * sigma) * (B + S) +
      u * pPow * (T - S) = 2 * u * pPow * B) :
    u ∣ B + S := by
  refine ⟨2 * pPow * B - pPow * (T - S) - sigma * (B + S), ?_⟩
  nlinarith

/-- The geometric coefficient A_r is strictly smaller than p^r.
The prime-power complement equation therefore has no solution whenever
the center-weighted sum T_r exceeds the core order B. -/
theorem oddFrobeniusCenterChain_no_solution
    (pPow sigmaPrev A u B S T : ℕ)
    (hu : 0 < u) (hB : 0 < B)
    (hA : A < pPow) (hT : B < T)
    (hEq :
      (1 + u * sigmaPrev) * S + u * pPow * T + B =
        u * A * B) :
    False := by
  have hmul : u * pPow * B < u * pPow * T :=
    Nat.mul_lt_mul_of_pos_left hT (by positivity)
  have hleft :
      u * pPow * B <
        (1 + u * sigmaPrev) * S + u * pPow * T + B := by
    omega
  have hmul' : A * (u * B) < pPow * (u * B) :=
    Nat.mul_lt_mul_of_pos_right hA (by positivity)
  have hright : u * A * B < u * pPow * B := by
    simpa [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] using hmul'
  rw [hEq] at hleft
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
      p4AugmentedTheta r (p ^ 4 * U4)
        (p4CoreT3 p U0 U2 U3 U4) := by
  have hcore := p4CoreT3_gt_order hp h0 h2 h3 hU4
  have hscaled := mul_lt_mul_of_pos_left hcore
    (show 0 < 6 * (r + 1) by positivity)
  unfold p4AugmentedTheta
  nlinarith

/--
The top p^3-weighted Goursat contribution alone exceeds twice the
order of B × (C_u ⋊ C_(p^3)) whenever T_3^B > |B|.
-/
theorem frobenius_top_term_gt_twice_order
    (B T3 u p : ℤ)
    (hB : 0 < B) (hT : B < T3)
    (hu : 0 < u) (hp : 0 < p) :
    2 * B * u * p ^ 3 < u * p ^ 3 * (B + T3) := by
  have hsum : 2 * B < B + T3 := by linarith
  have hscale : 0 < u * p ^ 3 := mul_pos hu (pow_pos hp 3)
  exact mul_lt_mul_of_pos_right hsum hscale

end Leinster
