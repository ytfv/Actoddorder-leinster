import Mathlib

namespace Leinster

/-! A bounded search over squarefree Frobenius cores and cyclic corrections.
This tests a necessary numerical equation, not the group-theoretic splitting
hypotheses. Each output is a candidate, not a certified group. -/

def scanSigma (n : ℕ) : ℕ := n.divisors.sum id

/-- For a squarefree core m with nontrivial order-three action on each
prime factor, the predicted ratio is
1 + sigma(m)/m * (3^t-1)/(2*3^t).
The correction n must be coprime to 3 for the splitting argument. -/
def towerEquation (m t n : ℕ) : Prop :=
  scanSigma n * (2 * m * 3^t + scanSigma m * (3^t - 1)) =
    4 * n * m * 3^t

instance (m t n : ℕ) : Decidable (towerEquation m t n) :=
  inferInstanceAs (Decidable (scanSigma n * (2 * m * 3^t + scanSigma m * (3^t - 1)) = 4 * n * m * 3^t))

def scanCores : List ℕ :=
  ([7, 13, 19, 31, 37, 43] : List ℕ).sublists.map (fun l => l.prod)

/-- Search a finite box, retaining only odd correction orders coprime to 3. -/
def scanTower (bound : ℕ) : List (ℕ × ℕ × ℕ) := Id.run do
  let ns := ((List.range (bound + 1)).filter
    (fun n => n > 0 && n % 2 == 1 && n % 3 != 0)).map
    (fun n => (n, scanSigma n))
  let mut out := []
  for m in scanCores do
    if m > 1 then
      let sm := scanSigma m
      for t in List.range 8 do
        let u := 3 ^ (t + 1)
        let a := 2 * m * u + sm * (u - 1)
        for (n, sn) in ns do
          if sn * a == 4 * n * m * u then
            out := (m, t + 1, n) :: out
  return out

example : towerEquation 1729 3 833 := by
  decide

#eval scanTower 1000

end Leinster
