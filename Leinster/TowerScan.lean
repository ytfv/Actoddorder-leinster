import Leinster.FiniteCorrectionSearch

namespace Leinster

/-- Bounded executable scan for fixed-core correction orders. -/
def towerScan (t bound : ℕ) : List ℕ :=
  (correctionCandidates t bound).toList

/-- Run interactively with a chosen bound; kept out of module elaboration so
imports do not trigger an expensive unbounded-looking computation. -/

end Leinster
