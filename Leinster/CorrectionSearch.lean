import Mathlib

/-!
# Bounded search for cyclic corrections

For a squarefree core m with all prime divisors 1 mod 3, the proposed
order-three action gives the ratio
  1 + sigma(m)/(2*m) * (1 - 1/3^t).
The arithmetic search below tests whether a cyclic correction C_n
would make the product ratio 2. The group-theoretic hypotheses and
the formula for the normal-subgroup sum must be proved separately.
A hit is not by itself a certified group.
-/

namespace Leinster.CorrectionSearch

def sigma (n : ℕ) : ℕ := n.divisors.sum id

/-- Cross-multiplied equation for the proposed correction. -/
def correctionMatches (m t n : ℕ) : Bool :=
  sigma n * (2 * m * 3^t + sigma m * (3^t - 1)) ==
    4 * m * 3^t * n

/-- Arithmetic candidates only; the action and splitting require proofs. -/
def search (m tBound nBound : ℕ) : List (ℕ × ℕ) :=
  ((List.range tBound).flatMap fun i =>
    (List.range nBound).filterMap fun j =>
      let t := i + 1
      let n := j + 1
      if n % 2 == 1 && n % 3 != 0 && correctionMatches m t n then
        some (t, n)
      else none)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
example : sigma 1729 = 2240 := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
example : sigma 833 = 1026 := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
example : correctionMatches 1729 3 833 = true := by decide

-- To run a larger bounded search in Lean:
-- #eval search 1729 10 100000

end Leinster.CorrectionSearch
