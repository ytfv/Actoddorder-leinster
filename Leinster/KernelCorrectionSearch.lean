import Mathlib

namespace Leinster.KernelCorrectionSearch

set_option maxRecDepth 100000
set_option maxHeartbeats 2000000

/-- Executable divisor sum via the prime-power factorisation formula. -/
def sigma (n : ℕ) : ℕ :=
  if n = 0 then 0 else
    (n.primeFactorsList.eraseDups).foldl
      (fun acc p =>
        acc * ((List.range (n.primeFactorsList.count p + 1)).foldl
          (fun s i => s + p ^ i) 0)) 1

/-- Nontrivial kernel whose prime divisors are all 1 modulo 3.
    Prime powers are allowed: the second exact search hit has 31^2 | m. -/
def eligible (m : ℕ) : Bool :=
  m > 1 && m.primeFactorsList.all (fun p => p % 3 == 1)

/-- Reduced numerator and denominator of the required abundancy of n. -/
def target (m t : ℕ) : ℕ × ℕ :=
  let a := 4 * 3^t * m
  let b := 2 * 3^t * m + sigma m * (3^t - 1)
  let g := Nat.gcd a b
  (a / g, b / g)

/-- Search corrections using the necessary divisibility of the reduced
    denominator into n. Bounds are inclusive. -/
def corrections (m t nMax : ℕ) : List ℕ := Id.run do
  let (a,b) := target m t
  if b == 0 || b > nMax || b % 2 == 0 || b % 3 == 0 || a ≤ b then
    return []
  if sigma b * b > a * b then
    return []
  return ((List.range (nMax / b)).map (fun i => b * (i+1))).filter
    (fun n => n % 2 == 1 && n % 3 != 0 && sigma n * b == a * n)

/-- Enumerate all eligible kernels and complement exponents.
    This is a finite search, not an infinitude theorem. -/
def search (mMax tMax nMax : ℕ) : List (ℕ × ℕ × ℕ) := Id.run do
  let mut out := []
  for m in [2:mMax+1] do
    if eligible m then
      for t in [1:tMax+1] do
        for n in corrections m t nMax do
          out := (m,t,n) :: out
  return out.reverse

/-- A small numerical check for the known candidate. -/
example : target 1729 3 = (1026, 833) := by native_decide

-- The prime-power kernel from the second independently found candidate.
example : eligible 87451 = true := by native_decide
example : target 87451 3 = (17298, 13945) := by native_decide
example : sigma 69725 = 86490 := by native_decide
example : 69725 ∈ corrections 87451 3 100000 := by native_decide

-- Exact bounded scan, including prime-power kernels:
#eval search 100000 8 100000

end Leinster.KernelCorrectionSearch
