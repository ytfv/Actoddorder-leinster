import Mathlib

/-!
# Rootwise second-moment identity

For a finite list of real root differences, listE2 is the
second elementary-symmetric function. The moment identity below is the
arithmetic core of the centroid-root obstruction for the order-(n-2)
Hasse derivative.
-/

namespace CasasAlvero.RootMoment

/-- Sum of a finite list, written recursively for transparent induction. -/
def listSum : List ℝ → ℝ
  | [] => 0
  | x :: xs => x + listSum xs

/-- Sum of squares of a finite list. -/
def listSquareSum : List ℝ → ℝ
  | [] => 0
  | x :: xs => x ^ 2 + listSquareSum xs

/-- The second elementary-symmetric function, with each unordered pair
counted once: e₂(x₁,…,xₙ) = Σ_{i<j} xᵢxⱼ. -/
def listE2 : List ℝ → ℝ
  | [] => 0
  | x :: xs => x * listSum xs + listE2 xs

/-- Exact Newton/moment identity for the second elementary-symmetric sum. -/
theorem listE2_moment_identity (xs : List ℝ) :
    2 * listE2 xs = (listSum xs) ^ 2 - listSquareSum xs := by
  induction xs with
  | nil =>
      simp [listE2, listSum, listSquareSum]
  | cons x xs ih =>
      change 2 * (x * listSum xs + listE2 xs) =
        (x + listSum xs) ^ 2 - (x ^ 2 + listSquareSum xs)
      calc
        2 * (x * listSum xs + listE2 xs) =
            2 * (x * listSum xs) + 2 * listE2 xs := by ring
        _ = 2 * (x * listSum xs) +
              ((listSum xs) ^ 2 - listSquareSum xs) := by rw [ih]
        _ = (x + listSum xs) ^ 2 -
              (x ^ 2 + listSquareSum xs) := by ring

/-- The sum of squares is nonnegative. -/
theorem listSquareSum_nonneg (xs : List ℝ) :
    0 ≤ listSquareSum xs := by
  induction xs with
  | nil =>
      simp [listSquareSum]
  | cons x xs ih =>
      change 0 ≤ x ^ 2 + listSquareSum xs
      positivity

/-- A nonempty list of nonzero real numbers has strictly positive
sum of squares. -/
theorem listSquareSum_pos_of_nonzero (xs : List ℝ)
    (hne : xs ≠ [])
    (hnz : ∀ x ∈ xs, x ≠ 0) :
    0 < listSquareSum xs := by
  cases xs with
  | nil =>
      exact False.elim (hne rfl)
  | cons x xs =>
      have hx : x ≠ 0 := hnz x (by simp)
      have hx2 : 0 < x ^ 2 := by positivity
      have htail : 0 ≤ listSquareSum xs :=
        listSquareSum_nonneg xs
      change 0 < x ^ 2 + listSquareSum xs
      linarith

/-- If the differences are nonzero and have weighted sum zero, their
second elementary-symmetric sum is strictly negative. -/
theorem listE2_neg_of_zero_sum (xs : List ℝ)
    (hne : xs ≠ [])
    (hnz : ∀ x ∈ xs, x ≠ 0)
    (hzero : listSum xs = 0) :
    listE2 xs < 0 := by
  have hsq : 0 < listSquareSum xs :=
    listSquareSum_pos_of_nonzero xs hne hnz
  have hid := listE2_moment_identity xs
  rw [hzero] at hid
  have hfinal : 2 * listE2 xs = -listSquareSum xs := by
    nlinarith [hid]
  nlinarith [hfinal, hsq]

#print axioms listE2_moment_identity
#print axioms listE2_neg_of_zero_sum

end CasasAlvero.RootMoment
