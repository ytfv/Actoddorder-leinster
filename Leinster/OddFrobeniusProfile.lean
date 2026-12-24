import Mathlib
import Leinster.OddFrobeniusCorrection

/-!
# p^4 Frobenius profile obstruction

The earlier two-coordinate profile-injectivity file depended on an
obsolete parametrisation. The current correction module gives a stronger
coordinate-free obstruction: the third center-weighted sum already exceeds
the core order for every admissible mixed-conductor profile.
-/

namespace Leinster

/-- Profile form of the strict third-center-sum obstruction. -/
theorem p4ProfileT3_gt_order
    {p U0 U2 U3 U4 : ℤ}
    (hp : 1 ≤ p) (h0 : U4 ≤ U0) (h2 : U4 ≤ U2)
    (h3 : U4 ≤ U3) (hU4 : 0 < U4) :
    p ^ 4 * U4 < p4CoreT3 p U0 U2 U3 U4 :=
  p4CoreT3_gt_order hp h0 h2 h3 hU4

end Leinster
