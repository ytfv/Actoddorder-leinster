import Mathlib

/-!
# Auxiliary real inequalities for the three-block Casas–Alvero reduction

These lemmas formalise the discrete convexity / sine-sum step used in the
three-consecutive-witness-block argument recorded in
`research/casas-alvero/attack-05-three-block-exclusion.md`.

The module proves auxiliary inequalities only. It does not formalise the
polynomial integration argument or the full Casas–Alvero conjecture.

The argument was independently audited against the public research note
"Three consecutive witness blocks for Casas–Alvero polynomials"
(Magicalliuning, 12 December 2026).
-/

namespace Leinster.CasasAlvero.ThreeBlock

open Finset Real

/-- The second antiderivative of a sequence, with initial value zero. -/
def tri (f : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | 1 => f 1
  | n + 2 => f (n + 2) + 2 * tri f (n + 1) - tri f n

/-- The second forward difference. -/
def dd (a : ℕ → ℝ) (j : ℕ) : ℝ :=
  a j - 2 * a (j + 1) + a (j + 2)

/-- Discrete summation by parts for the second difference. -/
theorem summation (f a : ℕ → ℝ) (n : ℕ) :
    (∑ j ∈ range n, dd a (j + 1) * tri f (j + 1)) =
      (∑ j ∈ range n, a (j + 1) * f (j + 1)) +
        a (n + 1) * (f (n + 1) - tri f (n + 1)) +
        a (n + 2) * tri f n := by
  induction n with
  | zero => simp [tri]
  | succ n ih =>
      rw [sum_range_succ, sum_range_succ, ih]
      unfold dd
      change _ = _ + a (n + 2) * (f (n + 2) - tri f (n + 2)) + _
      rw [show tri f (n + 2) =
        f (n + 2) + 2 * tri f (n + 1) - tri f n by rw [tri]]
      ring

/-- Closed form for the triangular sine sum. -/
theorem triangleEq (θ : ℝ) (n : ℕ) :
    (2 - 2 * cos θ) * tri (fun j => sin (j * θ)) n =
      ((n : ℝ) + 1) * sin θ - sin (((n : ℝ) + 1) * θ) := by
  induction n using Nat.twoStepInduction with
  | zero => simp [tri]
  | one =>
      simp only [tri, Nat.cast_one, one_mul]
      rw [show (1 + 1 : ℝ) * θ = θ + θ by ring, sin_add]
      ring
  | more n h0 h1 =>
      rw [tri]
      push_cast
      let x := ((n : ℝ) + 1 + 1) * θ
      have h :
          sin (((n : ℝ) + 2 + 1) * θ) + sin (((n : ℝ) + 1) * θ) =
            2 * cos θ * sin (((n : ℝ) + 2) * θ) := by
        rw [show ((n : ℝ) + 2 + 1) * θ = x + θ by dsimp [x]; ring,
          show ((n : ℝ) + 1) * θ = x - θ by dsimp [x]; ring,
          show ((n : ℝ) + 2) * θ = x by dsimp [x]; ring,
          sin_add, sin_sub]
        ring
      rw [show (n : ℝ) + 1 + 1 = n + 2 by ring] at h1
      linear_combination 2 * h1 - h0 + h

/-- Strict linear bound for the sine at every positive multiple. -/
theorem sinBound {θ : ℝ} (hp : 0 < sin θ) (hc : |cos θ| < 1) (n : ℕ) :
    |sin (((n : ℝ) + 2) * θ)| < ((n : ℝ) + 2) * sin θ := by
  have aux : ∀ j : ℕ, |sin ((j : ℝ) * θ)| ≤ (j : ℝ) * sin θ := by
    intro j
    induction j with
    | zero => simp
    | succ j hj =>
        push_cast
        rw [add_mul, one_mul, sin_add]
        apply (abs_add_le _ _).trans
        rw [abs_mul, abs_mul, abs_of_pos hp]
        nlinarith [mul_le_mul_of_nonneg_left hc.le
            (abs_nonneg (sin ((j : ℝ) * θ))),
          mul_le_mul_of_nonneg_right
            (abs_cos_le_one ((j : ℝ) * θ)) hp.le]
  push_cast
  rw [show ((n : ℝ) + 2) * θ =
      (((n + 1 : ℕ) : ℝ) * θ) + θ by push_cast; ring,
    sin_add]
  apply lt_of_le_of_lt (abs_add_le _ _)
  rw [abs_mul, abs_mul, abs_of_pos hp]
  have h := mul_le_mul_of_nonneg_right (aux (n + 1)) (abs_nonneg (cos θ))
  have h' := mul_lt_mul_of_pos_left hc
    (show 0 < ((n + 1 : ℕ) : ℝ) * sin θ by positivity)
  have h'' := mul_le_mul_of_nonneg_right
    (abs_cos_le_one (((n + 1 : ℕ) : ℝ) * θ)) hp.le
  push_cast at *
  linarith

/-- The triangularly weighted sine sum is strictly positive. -/
theorem trianglePos {θ : ℝ} (hp : 0 < sin θ) (hc : |cos θ| < 1) (n : ℕ) :
    0 < tri (fun j => sin (j * θ)) (n + 1) := by
  have eq := triangleEq θ (n + 1)
  rw [Nat.cast_add, Nat.cast_one, add_assoc,
    show (1 + 1 : ℝ) = 2 by ring] at eq
  have h := lt_of_le_of_lt (le_abs_self _) (sinBound hp hc n)
  by_contra! he
  have h' := mul_nonpos_of_nonneg_of_nonpos
    (show 0 ≤ 2 - 2 * cos θ by
      linarith [(le_abs_self (cos θ)).trans hc.le]) he
  linarith

/-- A convex nonnegative weight sequence gives a positive sine sum. -/
theorem positiveSum (a : ℕ → ℝ) (n : ℕ) (hn : 0 < n)
    (h1 : a (n + 1) = 0) (h2 : a (n + 2) = 0) (h3 : 0 < a n)
    (hd : ∀ j ∈ range n, 0 ≤ dd a (j + 1))
    {θ : ℝ} (hp : 0 < sin θ) (hc : |cos θ| < 1) :
    0 < ∑ j ∈ range n, a (j + 1) * sin (((j + 1 : ℕ) : ℝ) * θ) := by
  have e := summation (fun j => sin (j * θ)) a n
  rw [h1, h2, zero_mul, zero_mul, add_zero, add_zero] at e
  rw [← e]
  apply sum_pos'
  · exact fun i hi => mul_nonneg (hd i hi) (trianglePos hp hc i).le
  · use n - 1, mem_range.mpr (by omega)
    apply mul_pos _ (trianglePos hp hc _)
    rw [show n - 1 + 1 = n by omega]
    simp [dd, h1, h2, h3]

/-- Radial damping preserves convexity of a nonnegative decreasing convex sequence. -/
theorem radialConvex {x y z ρ : ℝ} (hr : 0 ≤ ρ) (hl : ρ ≤ 1)
    (hm : y ≤ x) (hc : 0 ≤ x - 2 * y + z) (hx : 0 ≤ x) :
    0 ≤ x - 2 * ρ * y + ρ ^ 2 * z := by
  have h := add_nonneg (mul_nonneg (sq_nonneg ρ) hc)
    (add_nonneg
      (mul_nonneg
        (mul_nonneg (mul_nonneg (by norm_num : (0 : ℝ) ≤ 2) hr)
          (sub_nonneg.mpr hl))
        (sub_nonneg.mpr hm))
      (mul_nonneg (sq_nonneg (1 - ρ)) hx))
  linarith

/-- The elementary parameter inequality used to prove convexity of the
sequence d_j in the two-middle-orders case. -/
theorem ratioBound {m n : ℝ} (hm : 4 ≤ m) (hn : 4 ≤ n) :
    (m - n + 1) * (m + n - 4) < m * n * (m - 3) := by
  have h := mul_pos (by linarith : 0 < n - 1)
    (show 0 < m * (m - 3) + n - 4 by nlinarith)
  nlinarith

/-- Algebraic elimination in the exceptional m=2 branch. -/
theorem quadratic {K : Type*} [Field K] [CharZero K] (n u : K)
    (hn : n ≠ 0) (h2 : n + 2 ≠ 0) (h1 : n - 1 ≠ 0)
    (e :
      (1 - (3 * (n - 1) / (2 * n)) * u) * (n - (n + 1) * u) +
        3 * u ^ 2 / (n * (n + 2)) =
          (n + 1) / 2 * (1 - u) ^ 2) :
    (n + 2) * (1 - 3 * u) + (2 * n + 5) * u ^ 2 = 0 := by
  field_simp at e
  apply mul_left_cancel₀ (mul_ne_zero hn h1)
  rw [mul_zero]
  linear_combination e

end Leinster.CasasAlvero.ThreeBlock
