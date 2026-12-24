import Leinster.CyclicSquarePell

namespace Leinster

/-- Necessary prime-parameter screen only; a hit is not a group. -/
def pellPrimeIndices (bound : ℕ) : List ℕ :=
  (List.range bound).filter (fun i => decide (Nat.Prime (cyclicSquarePellR i)))

#eval pellPrimeIndices 5

example : cyclicSquarePellR 1 = 313 := by decide
example : Nat.Prime (cyclicSquarePellR 1) := by decide

/-- A prime parameter supplies a candidate order, not a core group. -/
theorem pellPrime_coreOrder (i : ℕ) :
    cyclicSquareCoreOrder (cyclicSquarePellR i) =
      3 * (cyclicSquarePellS i)^2 :=
  cyclicSquarePell_core_order_eq i

end Leinster
