import Mathlib

namespace CasasAlvero.WronskianCertificate
open Polynomial
variable {K : Type*} [Field K]

/-- A coprime pair has nonzero Wronskian if the first member cannot divide
its own derivative. -/
theorem wronskian_ne_zero (A B : K[X]) (hcoprime : IsCoprime A B)
    (hdegree : ¬ A ∣ A.derivative) : A*B.derivative-A.derivative*B ≠ 0 := by
  intro h
  apply hdegree
  apply hcoprime.dvd_of_dvd_mul_right
  rw [← sub_eq_zero.mp h]
  exact dvd_mul_right A B.derivative

/-- A Bézout linear combination of a polynomial and its derivative
contains all repeated-root excess. -/
theorem repeated_root_excess_divides (G A B : K[X]) (x : K) :
    (X-C x)^(G.rootMultiplicity x - 1) ∣ A*G.derivative+B*G := by
  have hg := G.pow_rootMultiplicity_dvd x
  have hd := pow_sub_one_dvd_derivative_of_pow_dvd hg
  have hg' : (X-C x)^(G.rootMultiplicity x - 1) ∣ G :=
    (pow_dvd_pow _ (Nat.sub_le _ _)).trans hg
  exact dvd_add (dvd_mul_of_dvd_right hd _) (dvd_mul_of_dvd_right hg' _)

/-- Distinct-root count controlled by the degree of any nonzero combination
of G and its derivative; valid in arbitrary characteristic. -/
theorem root_excess_le_degree [DecidableEq K] (G A B : K[X])
    (hw : A*G.derivative+B*G ≠ 0) (hs : G.Splits) :
    G.natDegree - G.roots.dedup.card ≤ (A*G.derivative+B*G).natDegree := by
  classical
  let W := A*G.derivative+B*G
  have hcounts : G.roots - G.roots.dedup ≤ W.roots := by
    apply Multiset.le_iff_count.mpr
    intro x
    rw [Multiset.count_sub, Multiset.count_dedup]
    by_cases hx : x ∈ G.roots
    · rw [if_pos hx, Polynomial.count_roots, Polynomial.count_roots]
      exact (le_rootMultiplicity_iff hw).mpr (repeated_root_excess_divides G A B x)
    · rw [if_neg hx, Multiset.count_eq_zero.mpr hx]
      exact Nat.zero_le _
  have hcard := Multiset.card_le_card hcounts
  rw [Multiset.card_sub (Multiset.dedup_le _), ← hs.natDegree_eq_card_roots] at hcard
  exact hcard.trans (Polynomial.card_roots' W)

#print axioms wronskian_ne_zero
#print axioms repeated_root_excess_divides
#print axioms root_excess_le_degree
end CasasAlvero.WronskianCertificate
