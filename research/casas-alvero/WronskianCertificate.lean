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

/-- Leading coefficients cancel even when both degrees reach the bound. -/
theorem wronskian_degree_le (A B : K[X]) (u : ℕ) (hu : 0 < u)
    (hA : A.natDegree ≤ u) (hB : B.natDegree ≤ u) :
    (A*B.derivative-A.derivative*B).natDegree ≤ 2*u-2 := by
  have hAd : A.derivative.natDegree ≤ u-1 :=
    le_trans (natDegree_derivative_le (p := A)) (Nat.sub_le_sub_right hA 1)
  have hBd : B.derivative.natDegree ≤ u-1 :=
    le_trans (natDegree_derivative_le (p := B)) (Nat.sub_le_sub_right hB 1)
  have hAB : (A*B.derivative).natDegree ≤ u+(u-1) :=
    natDegree_mul_le.trans (Nat.add_le_add hA hBd)
  have hBA : (A.derivative*B).natDegree ≤ (u-1)+u :=
    natDegree_mul_le.trans (Nat.add_le_add hAd hB)
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro k hk
  rw [coeff_sub]
  by_cases he : k=u+(u-1)
  · rw [he, coeff_mul_add_eq_of_natDegree_le hA hBd]
    have he' : (A.derivative*B).coeff (u+(u-1)) =
        A.derivative.coeff (u-1)*B.coeff u := by
      rw [Nat.add_comm u (u-1), coeff_mul_add_eq_of_natDegree_le hAd hB]
    rw [he', coeff_derivative, coeff_derivative, Nat.sub_add_cancel (by omega : 1 ≤ u)]
    ring
  · rw [coeff_eq_zero_of_natDegree_lt (hAB.trans_lt (by omega)),
        coeff_eq_zero_of_natDegree_lt (hBA.trans_lt (by omega)), sub_zero]

/-- Frobenius factors disappear from the Wronskian combination. -/
theorem frobenius_wronskian (A B : K[X]) (p : ℕ) (hp : (p : K)=0) :
    A*(X^p*A+B).derivative-A.derivative*(X^p*A+B) =
      A*B.derivative-A.derivative*B := by
  rw [derivative_add, derivative_mul, derivative_X_pow, hp]
  simp
  ring

/-- Root excess of the reduced nonproportional near-prime polynomial. -/
theorem frobenius_root_excess_le [DecidableEq K] (A B : K[X]) (p u : ℕ)
    (hp : (p : K)=0) (hu : 0 < u)
    (hA : A.natDegree ≤ u) (hB : B.natDegree ≤ u)
    (hcop : IsCoprime A B) (hder : ¬ A ∣ A.derivative)
    (hs : (X^p*A+B).Splits) :
    (X^p*A+B).natDegree - (X^p*A+B).roots.dedup.card ≤ 2*u-2 := by
  have hw := wronskian_ne_zero A B hcop hder
  have hEq : A*(X^p*A+B).derivative+(-A.derivative)*(X^p*A+B) =
      A*B.derivative-A.derivative*B := by
    simpa [neg_mul, sub_eq_add_neg] using frobenius_wronskian A B p hp
  have hNZ : A*(X^p*A+B).derivative+(-A.derivative)*(X^p*A+B) ≠ 0 := by
    rw [hEq]
    exact hw
  have hh := root_excess_le_degree (X^p*A+B) A (-A.derivative) hNZ hs
  rw [hEq] at hh
  exact hh.trans (wronskian_degree_le A B u hu hA hB)

#print axioms wronskian_degree_le
#print axioms frobenius_wronskian
#print axioms frobenius_root_excess_le
#print axioms wronskian_ne_zero
#print axioms repeated_root_excess_divides
#print axioms root_excess_le_degree
end CasasAlvero.WronskianCertificate
