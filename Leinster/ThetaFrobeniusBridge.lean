import Mathlib

/-!
# The rank-one theta/Frobenius bridge

The Frobenius group C_q ⋊ C_p with a faithful one-dimensional action is
the rank-one, single-isotypic-block boundary case of the theta-module
normal-subgroup count.

For a one-dimensional module over F_q, the only invariant subspaces are
0 and V.  Their weighted subspace sum is the first theta polynomial
Phi_1(q)=1+q.  The nontrivial complement contributes p*q, so the
Frobenius normal-subgroup sum is Phi_1(q)+p*q = 1+q+p*q.

This file formalises the exact arithmetic identification.  It does NOT
claim that the module-lattice classification or the semidirect-product
normal-subgroup classification has been formalised here; those are the
group-theoretic bridge still to prove.
-/

namespace Leinster

/-- The first theta polynomial: the weighted sum over the two
subspaces of a one-dimensional vector space. -/
def thetaPhiOne (q : ℕ) : ℕ := 1 + q

/-- The rank-one theta count with a nontrivial complement of order p. -/
def thetaRankOneNormalSum (p q : ℕ) : ℕ :=
  thetaPhiOne q + p * q

/-- The normal-subgroup order sum of the Frobenius group
C_q ⋊ C_p, in its standard three-term classification. -/
def frobeniusNormalSum (p q : ℕ) : ℕ :=
  1 + q + p * q

/-- Exact bridge: the Frobenius formula is precisely the rank-one
theta formula, not merely an analogous expression. -/
theorem frobenius_eq_theta_rank_one (p q : ℕ) :
    frobeniusNormalSum p q = thetaRankOneNormalSum p q := by
  simp [frobeniusNormalSum, thetaRankOneNormalSum, thetaPhiOne]
  ring

/-- The order of the Frobenius group C_q ⋊ C_p. -/
def frobeniusOrder (p q : ℕ) : ℕ := p * q

/-- The rank-one theta/Frobenius Leinster condition. -/
theorem frobenius_leinster_iff_theta_rank_one
    (p q : ℕ) :
    frobeniusNormalSum p q = 2 * frobeniusOrder p q ↔
      thetaPhiOne q + p * q = 2 * (p * q) := by
  simp [frobeniusNormalSum, frobeniusOrder, thetaPhiOne]
  omega

/-- The rank-one theta term is strictly smaller than the complement
weighted term for p,q >= 2; hence the uncorrected rank-one group
cannot itself satisfy the Leinster identity. -/
theorem rank_one_theta_gap
    (p q : ℕ) (hp : 2 ≤ p) (hq : 2 ≤ q) :
    thetaPhiOne q < p * q := by
  unfold thetaPhiOne
  nlinarith

/-- Consequently the bare rank-one Frobenius construction is never
Leinster for p,q >= 2.  A further block/extension contribution is
unavoidable. -/
theorem frobenius_not_leinster
    (p q : ℕ) (hp : 2 ≤ p) (hq : 2 ≤ q) :
    frobeniusNormalSum p q ≠ 2 * frobeniusOrder p q := by
  intro h
  have h' := (frobenius_leinster_iff_theta_rank_one p q).mp h
  have hg := rank_one_theta_gap p q hp hq
  unfold thetaPhiOne at h'
  unfold frobeniusOrder at h'
  omega

end Leinster
