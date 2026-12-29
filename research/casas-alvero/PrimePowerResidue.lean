import Mathlib.Algebra.Polynomial.Expand
import Mathlib.Algebra.Polynomial.HasseDeriv
import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Tactic

open scoped BigOperators
open Polynomial
namespace CasasAlvero.PrimePowerResidue

variable {K : Type*} [Field K]
variable (p : ℕ) [Fact p.Prime] [CharP K p]

/-- Frobenius form of the small-index Lucas vanishing condition. -/
theorem choose_cast_zero (n k e : ℕ) (hdiv : p^e ∣ n)
    (hk0 : 0<k) (hk : k<p^e) : (n.choose k : K)=0 := by
  obtain ⟨N,rfl⟩ := hdiv
  have hp : 0<p := (Fact.out : p.Prime).pos
  have hpoly : (X+1:K[X])^(p^e*N) =
      Polynomial.expand K (p^e) ((X+1:K[X])^N) := by
    rw [pow_mul, add_pow_char_pow, one_pow, map_pow, map_add, expand_X, map_one]
  have h := congrArg (fun f : K[X] => f.coeff k) hpoly
  change ((X+1:K[X])^(p^e*N)).coeff k =
      (Polynomial.expand K (p^e) ((X+1:K[X])^N)).coeff k at h
  rw [coeff_X_add_one_pow, coeff_expand (pow_pos hp _),
      if_neg (Nat.not_dvd_of_pos_of_lt hk0 hk)] at h
  exact h

/-- The exact residue triangular witness identities kill every coefficient
up to the deficiency whenever the latter is strictly smaller than the
prime-power divisor of the total degree. This is the algebraic core of the
p-adic prime-power deficiency argument; reduction and normalization of an
actual characteristic-zero polynomial are separate hypotheses. -/
theorem triangular_residue_zero (n e δ : ℕ) (a w : ℕ → K)
    (hdiv : p^e ∣ n) (hδ : δ<p^e)
    (hw : ∀ j : ℕ, 0<j → j≤δ →
      ∑ i ∈ Finset.range (j+1), ((n-i).choose (j-i):K) * a i * (w j)^(j-i)=0) :
    ∀ j : ℕ, 0<j → j≤δ → a j=0 := by
  intro j
  induction j using Nat.strong_induction_on with
  | ind j ih =>
    intro hj hle
    have he := hw j hj hle
    rw [Finset.sum_range_succ] at he
    simp only [Nat.sub_self, Nat.choose_zero_right, Nat.cast_one, one_mul, pow_zero, mul_one] at he
    have hz : (∑ i ∈ Finset.range j, ((n-i).choose (j-i):K) * a i * (w j)^(j-i))=0 := by
      apply Finset.sum_eq_zero
      intro i hi
      by_cases hi0 : i=0
      · subst i
        simp only [Nat.sub_zero]
        rw [choose_cast_zero p n j e hdiv hj (hle.trans_lt hδ), zero_mul, zero_mul]
      · rw [ih i (Finset.mem_range.mp hi) (Nat.pos_of_ne_zero hi0) (by
              exact (Finset.mem_range.mp hi).le.trans hle), mul_zero, zero_mul]
    rwa [hz,zero_add] at he

theorem residue_nonzero_deficiency (n e δ : ℕ) (a w : ℕ → K)
    (hdiv : p^e ∣ n) (hδ0 : 0<δ) (haδ : a δ ≠ 0)
    (hw : ∀ j : ℕ, 0<j → j≤δ →
      ∑ i ∈ Finset.range (j+1), ((n-i).choose (j-i):K) * a i * (w j)^(j-i)=0) :
    p^e ≤ δ := by
  by_contra h
  exact haδ (triangular_residue_zero p n e δ a w hdiv (Nat.lt_of_not_ge h) hw δ hδ0 le_rfl)

#print axioms residue_nonzero_deficiency
end CasasAlvero.PrimePowerResidue

namespace CasasAlvero.PrimePowerResidue
open scoped BigOperators
open Polynomial
variable {K : Type*} [Field K] (p : ℕ) [Fact p.Prime] [CharP K p]

/-- All nonmultiples of a prime-power divisor of n have vanishing
binomial coefficient in the residue field, not just the small indices. -/
theorem choose_cast_zero_of_not_dvd (n k e : ℕ) (hdiv : p^e ∣ n)
    (hk : ¬ p^e ∣ k) : (n.choose k : K)=0 := by
  obtain ⟨N,rfl⟩ := hdiv
  have hp : 0<p := (Fact.out : p.Prime).pos
  have hpoly : (X+1:K[X])^(p^e*N) =
      Polynomial.expand K (p^e) ((X+1:K[X])^N) := by
    rw [pow_mul, add_pow_char_pow, one_pow, map_pow, map_add, expand_X, map_one]
  have h := congrArg (fun f : K[X] => f.coeff k) hpoly
  change ((X+1:K[X])^(p^e*N)).coeff k =
      (Polynomial.expand K (p^e) ((X+1:K[X])^N)).coeff k at h
  rw [coeff_X_add_one_pow, coeff_expand (pow_pos hp _), if_neg hk] at h
  exact h

/-- Lucas contraction of divisible indices, directly from Frobenius. -/
theorem choose_cast_mul (N j e : ℕ) :
    ((p^e*N).choose (p^e*j) : K) = (N.choose j : K) := by
  have hp : 0<p := (Fact.out : p.Prime).pos
  have hpoly : (X+1:K[X])^(p^e*N) =
      Polynomial.expand K (p^e) ((X+1:K[X])^N) := by
    rw [pow_mul, add_pow_char_pow, one_pow, map_pow, map_add, expand_X, map_one]
  have h := congrArg (fun f : K[X] => f.coeff (p^e*j)) hpoly
  change ((X+1:K[X])^(p^e*N)).coeff (p^e*j) =
      (Polynomial.expand K (p^e) ((X+1:K[X])^N)).coeff (p^e*j) at h
  rw [coeff_X_add_one_pow, coeff_expand_mul' (pow_pos hp _), coeff_X_add_one_pow] at h
  exact h

/-- Full Frobenius support conclusion from the triangular witness identities.
In a normalized residue root expansion, every coefficient whose index is
not divisible by the full prime-power divisor of n must vanish. -/
theorem triangular_frobenius_support (n e δ : ℕ) (a w : ℕ → K)
    (hdiv : p^e ∣ n)
    (hw : ∀ j : ℕ, 0<j → j≤δ →
      ∑ i ∈ Finset.range (j+1), ((n-i).choose (j-i):K) * a i * (w j)^(j-i)=0) :
    ∀ j : ℕ, j≤δ → ¬ p^e ∣ j → a j=0 := by
  intro j
  induction j using Nat.strong_induction_on with
  | ind j ih =>
    intro hle hnot
    have hj : 0<j := by
      by_contra hz
      have h0 : j=0 := by omega
      exact hnot (h0 ▸ dvd_zero _)
    have he := hw j hj hle
    rw [Finset.sum_range_succ] at he
    simp only [Nat.sub_self, Nat.choose_zero_right, Nat.cast_one, one_mul, pow_zero, mul_one] at he
    have hz : (∑ i ∈ Finset.range j, ((n-i).choose (j-i):K) * a i * (w j)^(j-i))=0 := by
      apply Finset.sum_eq_zero
      intro i hi
      have hij := Finset.mem_range.mp hi
      by_cases hd : p^e ∣ i
      · have hni : p^e ∣ n-i := Nat.dvd_sub hdiv hd
        have hji : ¬ p^e ∣ j-i := by
          intro hh
          exact hnot (by
            rw [← Nat.sub_add_cancel hij.le]
            exact dvd_add hh hd)
        rw [choose_cast_zero_of_not_dvd p _ _ e hni hji, zero_mul, zero_mul]
      · rw [ih i hij (hij.le.trans hle) hd, mul_zero, zero_mul]
    rwa [hz,zero_add] at he

#print axioms triangular_frobenius_support
#print axioms choose_cast_mul
end CasasAlvero.PrimePowerResidue

namespace CasasAlvero.PrimePowerResidue
open Polynomial
variable {K : Type*} [Field K] (p : ℕ) [Fact p.Prime] [CharP K p]

/-- Off-multiple vanishing is precisely expansion of a contracted polynomial. -/
theorem expand_contract_of_support (q : ℕ) (hq : 0<q) (P : K[X])
    (hs : ∀ k : ℕ, ¬ q ∣ k → P.coeff k=0) :
    expand K q (contract q P)=P := by
  apply Polynomial.ext
  intro k
  rw [coeff_expand hq]
  split_ifs with hd
  · rw [coeff_contract hq.ne', Nat.div_mul_cancel hd]
  · exact (hs k hd).symm

/-- Hasse derivatives at prime-power-multiple orders commute with
Frobenius expansion, the exact quotient-witness descent identity. -/
theorem hasseDeriv_expand_pow (e j : ℕ) (P : K[X]) :
    hasseDeriv (p^e*j) (expand K (p^e) P) =
      expand K (p^e) (hasseDeriv j P) := by
  have hp : 0<p^e := pow_pos (Fact.out : p.Prime).pos _
  apply Polynomial.ext
  intro k
  by_cases hk : p^e ∣ k
  · obtain ⟨i,rfl⟩ := hk
    rw [hasseDeriv_coeff, ← Nat.mul_add, choose_cast_mul,
      coeff_expand_mul' hp, coeff_expand_mul' hp, hasseDeriv_coeff]
  · have hsum : ¬ p^e ∣ k+p^e*j := by
      intro hd
      exact hk (by
        have he := Nat.dvd_sub hd (dvd_mul_right (p^e) j)
        rwa [Nat.add_sub_cancel] at he)
    rw [hasseDeriv_coeff, coeff_expand hp, if_neg hsum,
      coeff_expand hp, if_neg hk, mul_zero]

theorem witness_descends (e j : ℕ) (P : K[X]) (w : K)
    (hw : (hasseDeriv (p^e*j) (expand K (p^e) P)).eval w=0) :
    (hasseDeriv j P).eval (w^(p^e))=0 := by
  rw [hasseDeriv_expand_pow p, expand_eval] at hw
  exact hw

#print axioms expand_contract_of_support
#print axioms witness_descends
end CasasAlvero.PrimePowerResidue
