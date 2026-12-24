import Leinster.FiniteCorrectionSearch

namespace Leinster

/-- Bounded executable scan for fixed-core correction orders. -/
def towerScan (t bound : ℕ) : List ℕ :=
  (correctionCandidates t bound).toList

/-- The first tower levels, scanned through correction order 10,000. -/
#eval (List.range 9).map fun t => (t, towerScan t 10000)

end Leinster
