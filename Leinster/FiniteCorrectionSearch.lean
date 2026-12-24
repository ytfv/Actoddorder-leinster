import Leinster.KernelTower
import Mathlib

namespace Leinster

/-- Sum of the positive divisors, including the number itself. -/
def correctionSigma (n : ℕ) : ℕ :=
  (n.divisors).sum id

/-- Integer equation for the fixed-core tower with a cyclic correction. -/
def correctionMatches (t n : ℕ) : Prop :=
  0 < n ∧ n % 2 = 1 ∧ n % 3 ≠ 0 ∧
    correctionSigma n * fixedCoreCorrectionDenominator t =
      n * fixedCoreCorrectionNumerator t

instance (t n : ℕ) : Decidable (correctionMatches t n) :=
  inferInstanceAs (Decidable (_ ∧ _ ∧ _ ∧ _))

/-- Finite brute-force search for correction factors. -/
def correctionCandidates (t bound : ℕ) : Finset ℕ :=
  (Finset.Icc 1 bound).filter (correctionMatches t)

theorem mem_correctionCandidates (t bound n : ℕ) :
    n ∈ correctionCandidates t bound ↔
      1 ≤ n ∧ n ≤ bound ∧ correctionMatches t n := by
  simp [correctionCandidates, and_assoc]

/-- The known correction is recovered by the integer search predicate. -/
set_option maxRecDepth 100000 in
theorem correctionMatches_three : correctionMatches 3 833 := by
  decide

/-- The known correction occurs in the bounded search. -/
theorem correctionCandidates_three_mem :
    833 ∈ correctionCandidates 3 1000 := by
  simp [correctionCandidates, correctionMatches_three]

end Leinster
