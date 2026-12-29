import Leinster.KernelTower
import Mathlib

namespace Leinster

set_option maxRecDepth 100000
set_option maxHeartbeats 2000000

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

/-- The known correction has the stated divisor sum. -/
theorem correctionSigma_833 : correctionSigma 833 = 1026 := by
  have hdiv : Nat.divisors 833 =
      ({1, 7, 17, 49, 119, 833} : Finset ℕ) := by decide
  rw [correctionSigma, hdiv]
  norm_num

/-- The known correction is recovered by the integer equation. -/
theorem correctionMatches_three : correctionMatches 3 833 := by
  have hs : correctionSigma 833 = 1026 := correctionSigma_833
  have hnum : fixedCoreCorrectionNumerator 3 = 93366 := by
    norm_num [fixedCoreCorrectionNumerator]
  have hden : fixedCoreCorrectionDenominator 3 = 75803 := by
    norm_num [fixedCoreCorrectionDenominator]
  unfold correctionMatches
  refine ⟨by norm_num, by norm_num, by norm_num, ?_⟩
  rw [hs, hden, hnum]
  norm_num

/-- The known correction occurs in the bounded search. -/
theorem correctionCandidates_three_mem :
    833 ∈ correctionCandidates 3 1000 := by
  simp [correctionCandidates, correctionMatches_three]

/-- If a reduced rational abundancy target a/b is attained by sigma(n)/n,
then its reduced denominator divides n. This is the key finite-search
reduction: only multiples of the reduced denominator need be enumerated. -/
theorem reduced_denominator_dvd_of_sigma_equation
    (a b s n : ℕ) (ha : 0 < a) (h : s * b = a * n) :
    b / Nat.gcd a b ∣ n := by
  let g := Nat.gcd a b
  have hga : g ∣ a := Nat.gcd_dvd_left a b
  have hgb : g ∣ b := Nat.gcd_dvd_right a b
  have hg : 0 < g := Nat.gcd_pos_of_pos_left b ha
  have hared : a = g * (a / g) := (Nat.mul_div_cancel' hga).symm
  have hbred : b = g * (b / g) := (Nat.mul_div_cancel' hgb).symm
  have hcancel : s * (b / g) = n * (a / g) := by
    apply Nat.eq_of_mul_eq_mul_left hg
    calc
      g * (s * (b / g)) = s * (g * (b / g)) := by ac_rfl
      _ = s * b := by rw [← hbred]
      _ = a * n := h
      _ = (g * (a / g)) * n := by
        exact congrArg (fun x => x * n) hared
      _ = g * (n * (a / g)) := by ac_rfl
  have hcop' : Nat.Coprime (a / g) (b / g) := by
    simpa [g] using
      (Nat.coprime_div_gcd_div_gcd (by simpa [g] using hg : 0 < Nat.gcd a b))
  have hcop : Nat.Coprime (b / g) (a / g) := hcop'.symm
  have hd : b / g ∣ n * (a / g) := by
    refine ⟨s, ?_⟩
    simpa [Nat.mul_comm] using hcancel.symm
  exact hcop.dvd_of_dvd_mul_right hd

/-- Every exact fixed-core correction has its reduced target denominator
as a divisor. -/
theorem correctionMatches_reduced_denominator_dvd (t n : ℕ)
    (h : correctionMatches t n) :
    fixedCoreCorrectionDenominator t /
      Nat.gcd (fixedCoreCorrectionNumerator t)
        (fixedCoreCorrectionDenominator t) ∣ n := by
  apply reduced_denominator_dvd_of_sigma_equation
    (fixedCoreCorrectionNumerator t)
    (fixedCoreCorrectionDenominator t)
    (correctionSigma n) n
  · unfold fixedCoreCorrectionNumerator
    positivity
  · simpa [Nat.mul_comm] using h.2.2.2

/-- At the known level t=3, every exact correction is a multiple of 833.
This is a global divisibility theorem, not merely a bounded-search result. -/
theorem correctionMatches_three_dvd (n : ℕ)
    (h : correctionMatches 3 n) : 833 ∣ n := by
  have hd := correctionMatches_reduced_denominator_dvd 3 n h
  have hnum : fixedCoreCorrectionNumerator 3 = 93366 := by
    norm_num [fixedCoreCorrectionNumerator]
  have hden : fixedCoreCorrectionDenominator 3 = 75803 := by
    norm_num [fixedCoreCorrectionDenominator]
  have hgcd : Nat.gcd 93366 75803 = 91 := by norm_num
  rw [hnum, hden, hgcd] at hd
  norm_num at hd
  exact hd

end Leinster
