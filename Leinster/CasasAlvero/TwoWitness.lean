import Mathlib

/-!
# Casas–Alvero: the equal-two-witness algebraic reduction

For the assignment (theta_a, theta_b, theta_c) = (1, lambda, lambda),
the second witness equation has the binomial form
  K * lambda^a + L = 0.
The coefficient identities below are the ones obtained from the
three-step Hasse-derivative recurrence.  This file formalises the
sign calculation showing K > 0 and L < 0 in every degree.
-/

namespace Leinster.CasasAlvero

/-- Multiplicativity of binomial coefficients:
\(\binom d b\binom b a=\binom d a\binom{d-a}{b-a}\). -/
theorem choose_mul_choose_identity (d a b : ℕ)
    (hab : a ≤ b) (hbd : b ≤ d) :
    (Nat.choose d b : ℚ) * Nat.choose b a =
      (Nat.choose d a : ℚ) * Nat.choose (d - a) (b - a) := by
  have hda : b - a ≤ d - a := by omega
  have hsub : d - a - (b - a) = d - b := by omega
  rw [Nat.cast_choose ℚ hbd, Nat.cast_choose ℚ hab,
    Nat.cast_choose ℚ hda]
  rw [hsub]
  field_simp [Nat.factorial_ne_zero]
  ring

/-- The four binomial product identities used in the equal-witness sign
reduction. -/
theorem choose_quadruple_identities (d a b c : ℕ)
    (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d) :
    (Nat.choose d b : ℚ) * Nat.choose b a =
        (Nat.choose d a : ℚ) * Nat.choose (d - a) (b - a) ∧
      (Nat.choose d c : ℚ) * Nat.choose c a =
        (Nat.choose d a : ℚ) * Nat.choose (d - a) (c - a) ∧
      (Nat.choose d c : ℚ) * Nat.choose c b =
        (Nat.choose d b : ℚ) * Nat.choose (d - b) (c - b) ∧
      (Nat.choose (d - a) (c - a) : ℚ) * Nat.choose (c - a) (b - a) =
        (Nat.choose (d - a) (b - a) : ℚ) * Nat.choose (d - b) (c - b) := by
  have hbd : b ≤ d := hab.trans (hbc.trans hcd)
  have hca : c - a ≤ d - a := by omega
  have hba : b - a ≤ c - a := by omega
  have hsub₁ : d - a - (b - a) = d - b := by omega
  have hsub₂ : c - a - (b - a) = c - b := by omega
  refine ⟨choose_mul_choose_identity d a b hab hbd, ?_, ?_, ?_⟩
  · exact choose_mul_choose_identity d a c (hab.trans hbc) hcd
  · exact choose_mul_choose_identity d b c hbc hcd
  · simpa [hsub₁, hsub₂] using
      (choose_mul_choose_identity (d - a) (b - a) (c - a) hba hca)

/-- In the equal-two-witness assignment, the binomial coefficients in the
second witness equation have opposite signs.  The hypotheses record the
standard binomial identities
  B*p = A*U, C*q = A*V, C*r = B*W, V*S = U*W,
together with the elementary bounds W >= 2, r >= 4, S >= 2. -/
theorem equalWitnessCoefficientSigns
    (A B C p q r U V W S : ℚ)
    (hA : 0 < A) (hB : 0 < B) (hU : 0 < U)
    (hW : 2 ≤ W) (hr : 4 ≤ r) (hS : 2 ≤ S)
    (hBp : B * p = A * U)
    (hCq : C * q = A * V)
    (hCr : C * r = B * W)
    (hVS : V * S = U * W) :
    0 < 1 - B + C * (r - 1) ∧
      -A + B * p + C * (q - r * p) < 0 := by
  have hrpos : 0 < r := by linarith
  have hKfactor : 0 < W * (r - 1) - r := by
    have hnonneg : 0 ≤ (W - 2) * (r - 4) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith [hnonneg]
  have hKmul :
      (1 - B + C * (r - 1)) * r =
        r + B * (W * (r - 1) - r) := by
    calc
      (1 - B + C * (r - 1)) * r
          = r - B * r + (C * r) * (r - 1) := by ring
      _ = r - B * r + (B * W) * (r - 1) := by rw [hCr]
      _ = r + B * (W * (r - 1) - r) := by ring
  have hKmulpos :
      0 < (1 - B + C * (r - 1)) * r := by
    rw [hKmul]
    exact add_pos hrpos (mul_pos hB hKfactor)
  have hKpos : 0 < 1 - B + C * (r - 1) := by
    nlinarith

  have hSpos : 0 < S := by linarith
  have hWS : S ≤ W * (S - 1) := by
    have hnonneg : 0 ≤ (W - 2) * (S - 1) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith [hnonneg]
  have hmul :
      U * S ≤ (U * W - V) * S := by
    have hmul' : U * S ≤ U * (W * (S - 1)) :=
      mul_le_mul_of_nonneg_left hWS (le_of_lt hU)
    nlinarith [hmul', hVS]
  have hbound : U ≤ U * W - V := by
    by_contra h
    have hlt : U * W - V < U := lt_of_not_ge h
    have hlt' : (U * W - V) * S < U * S :=
      mul_lt_mul_of_pos_right hlt hSpos
    linarith

  have hLidentity :
      -A + B * p + C * (q - r * p) =
        A * (U - 1 - (U * W - V)) := by
    calc
      -A + B * p + C * (q - r * p)
          = -A + B * p + C * q - C * r * p := by ring
      _ = -A + B * p + A * V - (B * W) * p := by
        rw [hCq, hCr]
      _ = -A + B * p + A * V - (B * p) * W := by ring
      _ = -A + A * U + A * V - A * U * W := by rw [hBp]
      _ = A * (U - 1 - (U * W - V)) := by ring
  have hLfactor : U - 1 - (U * W - V) < 0 := by linarith
  have hLneg : -A + B * p + C * (q - r * p) < 0 := by
    rw [hLidentity]
    exact mul_neg_of_pos_of_neg hA hLfactor
  exact ⟨hKpos, hLneg⟩

/-- A nonzero common witness ratio in the equal-two-witness assignment
must have positive rational a-th power. -/
theorem equalWitnessRatio_power_positive
    (K L lambdaPower : ℚ)
    (hK : 0 < K) (hL : L < 0)
    (hEquation : K * lambdaPower + L = 0) :
    0 < lambdaPower := by
  have hEq : lambdaPower = -L / K := by
    field_simp [ne_of_gt hK]
    linarith
  rw [hEq]
  exact div_pos (neg_pos.mpr hL) hK


/-- Interior binomial coefficients are at least their upper index:
n.choose k ≥ n whenever 0 < k < n.

The proof is the elementary Pascal-induction: the endpoint values are n,
and an interior coefficient is the sum of two coefficients at the previous
level. -/
private theorem choose_ge_self_of_pos_lt (n k : ℕ)
    (hk : 0 < k) (hkn : k < n) : n ≤ Nat.choose n k := by
  induction n using Nat.strong_induction_on generalizing k with
  | h n ih =>
      cases n with
      | zero => omega
      | succ n =>
          by_cases hk1 : k = 1
          · subst k
            simp
          by_cases hkn' : k = n
          · subst k
            have hchoose : Nat.choose (n + 1) n = n + 1 := by
              simpa using Nat.choose_succ_self_right n
            omega
          have hk2 : 1 < k := by omega
          have hkn2 : k < n := by omega
          have hleft : n ≤ Nat.choose n (k - 1) :=
            ih n (by omega) (k - 1) (by omega) (by omega)
          have hright : n ≤ Nat.choose n k :=
            ih n (by omega) k (by omega) hkn2
          have hrec : Nat.choose (n + 1) k =
              Nat.choose n (k - 1) + Nat.choose n k := by
            simpa using
              (Nat.choose_eq_choose_pred_add (by omega : 0 < n + 1)
                (by omega : 0 < k))
          rw [hrec]
          omega

/-- The abstract equal-two-witness sign calculation applies to genuine
binomial coefficients in every degree.  The four multiplicative identities
are derived from Nat.choose_mul; the three size bounds follow from the
elementary lower bound for interior binomial coefficients. -/
theorem equalWitnessCoefficientSigns_binomial
    (n i j k : ℕ)
    (hi : 1 ≤ i) (hij : i < j) (hjk : j < k)
    (hkn : k < n) (hk : 4 ≤ k) :
    0 < 1 - (Nat.choose n j : ℚ) +
        (Nat.choose n k : ℚ) * ((Nat.choose k j : ℚ) - 1) ∧
      -(Nat.choose n i : ℚ) +
        (Nat.choose n j : ℚ) * (Nat.choose j i : ℚ) +
        (Nat.choose n k : ℚ) *
          ((Nat.choose k i : ℚ) -
            (Nat.choose k j : ℚ) * (Nat.choose j i : ℚ)) < 0 := by
  let A : ℚ := Nat.choose n i
  let B : ℚ := Nat.choose n j
  let C : ℚ := Nat.choose n k
  let p : ℚ := Nat.choose j i
  let q : ℚ := Nat.choose k i
  let r : ℚ := Nat.choose k j
  let U : ℚ := Nat.choose (n - i) (j - i)
  let V : ℚ := Nat.choose (n - i) (k - i)
  let W : ℚ := Nat.choose (n - j) (k - j)
  let S : ℚ := Nat.choose (k - i) (j - i)

  have hA : 0 < A := by
    dsimp [A]
    exact_mod_cast (Nat.choose_pos (by omega : i ≤ n))
  have hB : 0 < B := by
    dsimp [B]
    exact_mod_cast (Nat.choose_pos (by omega : j ≤ n))
  have hU : 0 < U := by
    dsimp [U]
    exact_mod_cast (Nat.choose_pos (by omega : j - i ≤ n - i))

  have hrNat : 4 ≤ Nat.choose k j := by
    have hchoose := choose_ge_self_of_pos_lt k j (by omega) hjk
    omega
  have hr : (4 : ℚ) ≤ r := by
    dsimp [r]
    exact_mod_cast hrNat

  have hWNat : 2 ≤ Nat.choose (n - j) (k - j) := by
    have hchoose :=
      choose_ge_self_of_pos_lt (n - j) (k - j) (by omega) (by omega)
    omega
  have hW : (2 : ℚ) ≤ W := by
    dsimp [W]
    exact_mod_cast hWNat

  have hSNat : 2 ≤ Nat.choose (k - i) (j - i) := by
    have hchoose :=
      choose_ge_self_of_pos_lt (k - i) (j - i) (by omega) (by omega)
    omega
  have hS : (2 : ℚ) ≤ S := by
    dsimp [S]
    exact_mod_cast hSNat

  have hBpNat :
      Nat.choose n j * Nat.choose j i =
        Nat.choose n i * Nat.choose (n - i) (j - i) :=
    Nat.choose_mul (by omega)
  have hCqNat :
      Nat.choose n k * Nat.choose k i =
        Nat.choose n i * Nat.choose (n - i) (k - i) :=
    Nat.choose_mul (by omega)
  have hCrNat :
      Nat.choose n k * Nat.choose k j =
        Nat.choose n j * Nat.choose (n - j) (k - j) :=
    Nat.choose_mul (by omega)
  have hVSNat :
      Nat.choose (n - i) (k - i) * Nat.choose (k - i) (j - i) =
        Nat.choose (n - i) (j - i) *
          Nat.choose (n - j) (k - j) := by
    have h := Nat.choose_mul (n := n - i) (k := k - i)
      (s := j - i) (by omega)
    have hleft : n - i - (j - i) = n - j := by omega
    have hright : k - i - (j - i) = k - j := by omega
    rw [hleft, hright] at h
    exact h

  have hBp : B * p = A * U := by
    dsimp [A, B, p, U]
    exact_mod_cast hBpNat
  have hCq : C * q = A * V := by
    dsimp [A, C, q, V]
    exact_mod_cast hCqNat
  have hCr : C * r = B * W := by
    dsimp [B, C, r, W]
    exact_mod_cast hCrNat
  have hVS : V * S = U * W := by
    dsimp [U, V, W, S]
    exact_mod_cast hVSNat

  simpa [A, B, C, p, q, r, U, V, W, S] using
    equalWitnessCoefficientSigns A B C p q r U V W S
      hA hB hU hW hr hS hBp hCq hCr hVS

end Leinster.CasasAlvero
