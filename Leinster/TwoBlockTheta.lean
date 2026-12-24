import Mathlib
import Leinster.ThetaFrobeniusBridge

/-!
# Two-block theta/Frobenius construction

The complement is C_(p^2).  It acts on V_q through a character of
order p (kernel the subgroup C_p), and on V_r through a faithful
character of order p^2.  The two action kernels are deliberately different.

For V_q = F_q^m and V_r = F_r^n, write Phi_m(q) and Phi_n(r) for
the weighted invariant-subspace sums.  The normal-subgroup classification
predicts three layers, according as the complement image is 1, C_p, or
C_(p^2):

  Phi_m(q) Phi_n(r)
  + p Phi_m(q) r^n
  + p^2 q^m r^n.

The file formalises the resulting arithmetic expression and the
rank-one obstruction.  It does not yet formalise the group construction
or the general invariant-subspace classification.
-/

namespace Leinster

/-- Rank-one theta sum: the weighted orders of 0 and the whole line. -/
def thetaPhiOneZ (q : ℤ) : ℤ := 1 + q

/-- The predicted normal-subgroup sum for two rank-one blocks with
different action kernels in a cyclic complement of order p squared. -/
def twoBlockThetaSum (p q r : ℤ) : ℤ :=
  thetaPhiOneZ q * thetaPhiOneZ r +
    p * thetaPhiOneZ q * r + p ^ 2 * q * r

/-- The group order in the two-block rank-one model. -/
def twoBlockOrder (p q r : ℤ) : ℤ := p ^ 2 * q * r

/-- Exact reduction of the two-block Leinster identity. -/
theorem twoBlock_leinster_iff
    (p q r : ℤ) :
    twoBlockThetaSum p q r = 2 * twoBlockOrder p q r ↔
      (1 + q) * (1 + (p + 1) * r) = p ^ 2 * q * r := by
  unfold twoBlockThetaSum twoBlockOrder thetaPhiOneZ
  constructor <;> intro h <;> nlinarith

/--
The rank-one two-block construction is impossible for p >= 3.
This rules out the smallest version of the different-kernel idea,
but not higher-dimensional theta blocks.
-/
theorem twoBlock_rank_one_no_solution
    (p q r : ℤ) (hp : 3 ≤ p) (hq : 2 ≤ q) (hr : 1 ≤ r) :
    twoBlockThetaSum p q r ≠ 2 * twoBlockOrder p q r := by
  intro h
  have heq :=
    (twoBlock_leinster_iff p q r).mp h
  have hcoeff : 6 ≤ 2 * p ^ 2 - 3 * p - 3 := by
    nlinarith [sq_nonneg (p - 3)]
  have hgap :
      0 < (2 * p ^ 2 - 3 * p - 3) * r - 3 := by
    nlinarith
  have hfactor :
      q * ((p ^ 2 - p - 1) * r - 1) =
        (p + 1) * r + 1 := by
    nlinarith [heq]
  have hpositive : 0 < (p ^ 2 - p - 1) * r - 1 := by
    nlinarith
  have hlarge :
      2 * ((p ^ 2 - p - 1) * r - 1) >
        (p + 1) * r + 1 := by
    nlinarith [hgap]
  have hqmul :
      2 * ((p ^ 2 - p - 1) * r - 1) ≤
        q * ((p ^ 2 - p - 1) * r - 1) := by
    nlinarith
  linarith

end Leinster
