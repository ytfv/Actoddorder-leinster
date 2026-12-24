import Leinster.CyclicSquarePell
import Leinster.CyclicSquarePrimeSquareObstruction

namespace Leinster

/-- Every Pell candidate with second coordinate at least seven is excluded
from the four proposed normal-sum cases. Classification of groups into
these cases remains a separate obligation. -/
theorem pell_excluded_of_four_cases (n d : ℕ)
    (hs : 7 ≤ cyclicSquarePellS n)
    (hd : d = 1 + cyclicSquarePellS n + 4 * (cyclicSquarePellS n)^2 ∨
          d = 1 + cyclicSquarePellS n + 5 * (cyclicSquarePellS n)^2 ∨
          d = 1 + 2 * cyclicSquarePellS n + 4 * (cyclicSquarePellS n)^2 ∨
          d = 1 + 5 * cyclicSquarePellS n + 4 * (cyclicSquarePellS n)^2) :
    d ≠ cyclicSquareCoreNormalSum (cyclicSquarePellR n) :=
  cyclicSquare_excluded_of_four_cases _ _ _ hs (cyclicSquarePell_identity n) hd

end Leinster
