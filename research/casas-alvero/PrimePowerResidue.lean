import Mathlib.Algebra.Polynomial.Expand
import Mathlib.RingTheory.Valuation.LocalSubring
import Mathlib.RingTheory.LocalRing.ResidueField.Basic
import Mathlib.Algebra.Polynomial.Taylor
import Mathlib.Algebra.Polynomial.Reverse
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

namespace CasasAlvero.PrimePowerResidue
open scoped BigOperators
open Polynomial

variable {K : Type*} [Field K]

/-- The complementary Hasse derivative, expressed in descending coefficient
indices. -/
theorem hasse_eval_descending (P : K[X]) (j : ℕ) (hj : j≤P.natDegree) (w : K) :
    (hasseDeriv (P.natDegree-j) P).eval w =
      ∑ i ∈ Finset.range (j+1), ((P.natDegree-i).choose (j-i):K) *
        P.coeff (P.natDegree-i) * w^(j-i) := by
  let n := P.natDegree
  have hdeg : (hasseDeriv (n-j) P).natDegree<j+1 := by
    have ht := natDegree_hasseDeriv_le P (n-j)
    change (hasseDeriv (n-j) P).natDegree ≤ n-(n-j) at ht
    have hnj : j≤n := hj
    omega
  change (hasseDeriv (n-j) P).eval w = _
  rw [eval_eq_sum_range' hdeg]
  rw [← Finset.sum_range_reflect (fun k => (hasseDeriv (n-j) P).coeff k * w^k) (j+1)]
  apply Finset.sum_congr rfl
  intro i hi
  have hij : i≤j := by have := Finset.mem_range.mp hi; omega
  have hnj : j≤n := hj
  simp only [Nat.add_sub_cancel]
  rw [hasseDeriv_coeff, show j-i+(n-j)=n-i by omega,
      Nat.choose_symm_of_eq_add (show n-i=(n-j)+(j-i) by omega)]

variable (p : ℕ) [Fact p.Prime] [CharP K p]

/-- Positive-characteristic CA witness equations force the entire polynomial
to have support at exponents divisible by the prime-power divisor of its
degree. -/
theorem CA_polynomial_support (P : K[X]) (e : ℕ) (hn : p^e ∣ P.natDegree)
    (hCA : ∀ j : ℕ, 0<j → j<P.natDegree → ∃ w : K,
      P.eval w=0 ∧ (hasseDeriv j P).eval w=0) :
    ∀ k : ℕ, ¬ p^e ∣ k → P.coeff k=0 := by
  let n := P.natDegree
  have hwex (j : ℕ) : ∃ w : K, (0<j ∧ j<n) →
      (hasseDeriv (n-j) P).eval w=0 := by
    by_cases hj : 0<j ∧ j<n
    · obtain ⟨w,_,hw⟩ := hCA (n-j) (by omega) (by omega)
      exact ⟨w,fun _ => hw⟩
    · exact ⟨0, fun h => (hj h).elim⟩
  choose w hw using hwex
  have htri : ∀ j : ℕ, 0<j → j≤n-1 →
      ∑ i ∈ Finset.range (j+1), ((n-i).choose (j-i):K)*
        P.coeff (n-i)*(w j)^(j-i)=0 := by
    intro j hj hle
    have hjn : j<n := by omega
    have hh := hw j ⟨hj,hjn⟩
    have he := hasse_eval_descending P j hjn.le (w j)
    exact he.symm.trans hh
  have hsup := triangular_frobenius_support p n e (n-1)
    (fun i => P.coeff (n-i)) w hn htri
  intro k hk
  by_cases hkn : k≤n
  · have hkp : 0<k := by
      by_contra hh
      have h0 : k=0 := by omega
      exact hk (h0 ▸ dvd_zero _)
    have hj : ¬p^e ∣ n-k := by
      intro hd
      apply hk
      have he := Nat.dvd_sub hn hd
      rwa [show n-(n-k)=k by omega] at he
    have he := hsup (n-k) (by omega) hj
    rw [show n-(n-k)=k by omega] at he
    exact he
  · exact coeff_eq_zero_of_natDegree_lt (Nat.lt_of_not_ge hkn)

/-- Complete characteristic-p descent for genuine polynomial witnesses.
The contracted polynomial has all of the same CA witness conditions in
its lower degree. Mixed-characteristic normalization is a separate
arithmetical step. -/
theorem CA_contract_descent (P : K[X]) (e : ℕ) (hn : p^e ∣ P.natDegree)
    (hCA : ∀ j : ℕ, 0<j → j<P.natDegree → ∃ w : K,
      P.eval w=0 ∧ (hasseDeriv j P).eval w=0) :
    (expand K (p^e) (contract (p^e) P)=P) ∧
    (∀ j : ℕ, 0<j → j<(contract (p^e) P).natDegree →
      ∃ w : K, (contract (p^e) P).eval w=0 ∧
        (hasseDeriv j (contract (p^e) P)).eval w=0) := by
  have hp : 0<p^e := pow_pos (Fact.out : p.Prime).pos _
  have he := expand_contract_of_support (p^e) hp P (CA_polynomial_support p P e hn hCA)
  refine ⟨he,?_⟩
  intro j hj hlt
  have hd : P.natDegree=(contract (p^e) P).natDegree*p^e := by
    calc
      _ = (expand K (p^e) (contract (p^e) P)).natDegree := congrArg natDegree he.symm
      _ = _ := natDegree_expand _ _
  have hjp : 0<p^e*j := Nat.mul_pos hp hj
  have hjlt : p^e*j<P.natDegree := by rw [hd, mul_comm (p^e) j]; exact Nat.mul_lt_mul_of_pos_right hlt hp
  obtain ⟨w,hw0,hwj⟩ := hCA (p^e*j) hjp hjlt
  rw [← he, expand_eval] at hw0
  rw [← he] at hwj
  exact ⟨w^(p^e),hw0,witness_descends p e j _ w hwj⟩

#print axioms CA_polynomial_support
#print axioms CA_contract_descent
end CasasAlvero.PrimePowerResidue

namespace CasasAlvero.PrimePowerResidue
open Polynomial
variable {K : Type*} [Field K] (p : ℕ) [Fact p.Prime] [CharP K p]

/-- A characteristic-p CA polynomial with a power of X dividing it and
a nonzero root must have deficiency at least every prime-power divisor
of its degree. -/
theorem CA_power_factor_bound (P : K[X]) (e M : ℕ) (hm : P.Monic)
    (hn : p^e ∣ P.natDegree) (hpow : (X:K[X])^M ∣ P)
    (hroot : ∃ w : K, w≠0 ∧ P.eval w=0)
    (hCA : ∀ j : ℕ, 0<j → j<P.natDegree → ∃ w : K,
      P.eval w=0 ∧ (hasseDeriv j P).eval w=0) :
    p^e ≤ P.natDegree-M := by
  have hs := CA_polynomial_support p P e hn hCA
  by_contra h
  have hlt : P.natDegree-M<p^e := Nat.lt_of_not_ge h
  have he : P=X^P.natDegree := by
    apply Polynomial.ext
    intro k
    by_cases hk : k=P.natDegree
    · subst k
      rw [hm.coeff_natDegree, coeff_X_pow_self]
    · rw [coeff_X_pow, if_neg hk]
      by_cases hkn : k<P.natDegree
      · by_cases hkM : k<M
        · obtain ⟨Q,hQ⟩ := hpow
          rw [hQ, coeff_X_pow_mul', if_neg (Nat.not_le_of_gt hkM)]
        · have hM : M≤k := Nat.le_of_not_gt hkM
          apply hs k
          intro hd
          have hdiff : p^e ∣ P.natDegree-k := Nat.dvd_sub hn hd
          have hp : 0<P.natDegree-k := Nat.sub_pos_of_lt hkn
          have hle := Nat.le_of_dvd hp hdiff
          omega
      · apply coeff_eq_zero_of_natDegree_lt
        exact lt_of_le_of_ne (Nat.le_of_not_gt hkn) (Ne.symm hk)
  obtain ⟨w,hw0,hw⟩ := hroot
  rw [he, eval_pow, eval_X] at hw
  exact (pow_ne_zero _ hw0) hw

/-- Mapping an actual monic polynomial and its integral witnesses through a
ring homomorphism into a characteristic-p field preserves the CA equations.
The only normalization hypotheses are divisibility by X^M and a root whose
image is nonzero. This isolates the remaining existence-of-normalization
step of the mixed-characteristic prime-power argument. -/
theorem normalized_map_deficiency_bound {R : Type*} [CommRing R]
    (φ : R →+* K) (P : R[X]) (e M : ℕ) (hm : P.Monic)
    (hn : p^e ∣ P.natDegree) (hpow : (X:R[X])^M ∣ P)
    (hroot : ∃ w : R, φ w≠0 ∧ P.eval w=0)
    (hCA : ∀ j : ℕ, 0<j → j<P.natDegree → ∃ w : R,
      P.eval w=0 ∧ (hasseDeriv j P).eval w=0) :
    p^e ≤ P.natDegree-M := by
  rw [← hm.natDegree_map φ]
  apply CA_power_factor_bound p (P.map φ) e M (hm.map φ)
  · rwa [hm.natDegree_map]
  · have he := Polynomial.map_dvd φ hpow
    rwa [Polynomial.map_pow, Polynomial.map_X] at he
  · obtain ⟨w,hw0,hw⟩ := hroot
    exact ⟨φ w,hw0,by rw [eval_map_apply,hw,map_zero]⟩
  · intro j hj hjn
    rw [hm.natDegree_map] at hjn
    obtain ⟨w,hw0,hwj⟩ := hCA j hj hjn
    exact ⟨φ w, by rw [eval_map_apply,hw0,map_zero],
      by rw [hasseDeriv_map,eval_map_apply,hwj,map_zero]⟩

#print axioms CA_power_factor_bound
#print axioms normalized_map_deficiency_bound
end CasasAlvero.PrimePowerResidue
namespace CasasAlvero.PrimePowerResidue.TaylorAux
variable {K : Type*} [Field K]

noncomputable def reverseHom : K[X] →* K[X] where
  toFun := Polynomial.reverse
  map_one' := by simpa using (Polynomial.reverse_C (1 : K))
  map_mul' := Polynomial.reverse_mul_of_domain

private theorem reverse_taylor_linear (a b : K) :
    Polynomial.reverse (Polynomial.taylor a (X-C b)) = 1+C (a-b)*X := by
  rw [map_sub, Polynomial.taylor_X, Polynomial.taylor_C, add_sub_assoc, ← C_sub]
  rw [Polynomial.reverse_add_C]
  have hx : (X : K[X]).reverse = 1 := by
    calc
      _ = (X * (1 : K[X])).reverse := by rw [mul_one]
      _ = (1 : K[X]).reverse := Polynomial.reverse_X_mul _
      _ = 1 := by simpa using (Polynomial.reverse_C (1 : K))
  simp [hx]

/-- Reversal of the translated root factorization. -/
theorem reverse_taylor_factors {ι : Type*} [Fintype ι]
    (a : K) (roots : ι → K) (mult : ι → ℕ) :
    Polynomial.reverse (Polynomial.taylor a (∏ i, (X-C (roots i))^(mult i))) =
      ∏ i, (1+C (a-roots i)*X)^(mult i) := by
  classical
  change reverseHom ((Polynomial.taylorAlgHom a) (∏ i, (X-C (roots i))^(mult i))) = _
  rw [map_prod, map_prod]
  apply Finset.prod_congr rfl
  intro i _
  rw [map_pow, map_pow]
  change (Polynomial.reverse (Polynomial.taylor a (X-C (roots i))))^(mult i) = _
  rw [reverse_taylor_linear]

/-- The reverse Taylor coefficient is precisely the complementary-order Hasse value. -/
theorem complementary_hasse_coeff (P : K[X]) (a : K) (k : ℕ)
    (hk : k ≤ P.natDegree) :
    (Polynomial.reverse (Polynomial.taylor a P)).coeff k =
      (Polynomial.hasseDeriv (P.natDegree-k) P).eval a := by
  rw [Polynomial.coeff_reverse, Polynomial.natDegree_taylor, revAt_le hk, Polynomial.taylor_coeff]

/-- Explicit equality for the factorized polynomial, the first tensor-recurrence bridge. -/
theorem factor_coeff_eq_hasse {ι : Type*} [Fintype ι]
    (a : K) (roots : ι → K) (mult : ι → ℕ) (k : ℕ)
    (hk : k ≤ ∑ i, mult i) :
    (∏ i, (1+C (a-roots i)*X)^(mult i)).coeff k =
      (Polynomial.hasseDeriv ((∑ i, mult i)-k)
        (∏ i, (X-C (roots i))^(mult i))).eval a := by
  have hdeg : (∏ i, (X-C (roots i))^(mult i)).natDegree = ∑ i, mult i := by
    rw [Polynomial.natDegree_prod_of_monic]
    · simp
    · intro i _
      exact (Polynomial.monic_X_sub_C (roots i)).pow _
  rw [← reverse_taylor_factors]
  rw [complementary_hasse_coeff _ _ _ (hdeg.symm ▸ hk), hdeg]

end CasasAlvero.PrimePowerResidue.TaylorAux

namespace CasasAlvero.PrimePowerResidue
open Polynomial
open scoped BigOperators

variable {K : Type*} [Field K] [CharZero K]

/-- Extend the elementary nonunit condition on the prime integer to a
valuation subring of an arbitrary characteristic-zero field. -/
theorem exists_prime_nonunit_valuation (p : ℕ) (hp : p.Prime) :
    ∃ V : ValuationSubring K, (p:K) ∈ V.nonunits := by
  let A : Subring K := (Int.castRingHom K).range
  let pa : A := ⟨(p:K),⟨(p:ℤ),by simp⟩⟩
  let I : Ideal A := Ideal.span {pa}
  have hP : ¬ IsUnit pa := by
    intro hu
    obtain ⟨b,hb⟩ := isUnit_iff_exists_inv.mp hu
    obtain ⟨z,hz⟩ := b.property
    have hK : (p:K)*(b:K)=1 := congrArg Subtype.val hb
    change (z:K)=(b:K) at hz
    rw [← hz] at hK
    have hZ : (p:ℤ)*z=1 := by exact_mod_cast hK
    have hdiv : (p:ℤ) ∣ 1 := ⟨z,hZ.symm⟩
    have hn : p ∣ 1 := by exact_mod_cast hdiv
    exact hp.not_dvd_one hn
  have hI : I≠⊤ := fun he => hP (Ideal.span_singleton_eq_top.mp he)
  obtain ⟨V,_,hV⟩ := Ideal.image_subset_nonunits_valuationSubring I hI
  exact ⟨V,hV ⟨pa,Ideal.subset_span (by simp),rfl⟩⟩

/-- Shift and scale all root differences; their elementary Taylor
coefficient of index k acquires only the scalar c^(-k). -/
theorem scaled_root_coeff {ι : Type*} [Fintype ι]
    (a : ι→K) (m : ι→ℕ) (α c : K) (i : ι) (k : ℕ) :
    (∏ j, (1+C ((a i-α)/c-(a j-α)/c)*X)^(m j)).coeff k =
      (∏ j, (1+C (a i-a j)*X)^(m j)).coeff k * (c⁻¹)^k := by
  classical
  have hcomp :
      (∏ j, (1+C ((a i-α)/c-(a j-α)/c)*X)^(m j)) =
      (∏ j, (1+C (a i-a j)*X)^(m j)).comp (C c⁻¹*X) := by
    rw [prod_comp]
    apply Finset.prod_congr rfl
    intro j _
    rw [pow_comp, add_comp, one_comp, mul_comp, C_comp, X_comp]
    have hscalar : (a i-α)/c-(a j-α)/c=(a i-a j)*c⁻¹ := by
      rw [div_eq_mul_inv,div_eq_mul_inv]
      ring
    rw [hscalar,C_mul]
    ring
  rw [hcomp,comp_C_mul_X_coeff]

/-- Actual mixed-characteristic prime-power deficiency bound for a
factorized characteristic-zero CA polynomial, with one selected root
as center. The valuation normalization is constructed internally. -/
theorem factorized_CA_prime_power_bound {ι : Type*} [Fintype ι]
    (a : ι→K) (m : ι→ℕ) (iMax : ι)
    (hm : ∀ i, 0<m i) (hne : ∃ i, a i≠a iMax)
    (p e : ℕ) (hp : p.Prime) (hdiv : p^e ∣ ∑ i, m i)
    (hCA : ∀ j : ℕ, 0<j → j<(∑ i,m i) → ∃ i,
      (hasseDeriv j (∏ k,(X-C (a k))^(m k))).eval (a i)=0) :
    p^e≤(∑ i,m i)-m iMax := by
  classical
  letI : Fact p.Prime := ⟨hp⟩
  obtain ⟨V,hpV⟩ := exists_prime_nonunit_valuation (K:=K) p hp
  let d : ι→K := fun i => a i-a iMax
  obtain ⟨j,_,hj⟩ := Finset.exists_max_image Finset.univ
    (fun i => V.valuation (d i)) ⟨iMax,Finset.mem_univ _⟩
  let c := d j
  have hc : c≠0 := by
    intro hc0
    obtain ⟨i,hi⟩ := hne
    have hh := hj i (Finset.mem_univ i)
    change V.valuation (d i)≤V.valuation c at hh
    rw [hc0,map_zero] at hh
    have hd0 : d i≠0 := sub_ne_zero.mpr hi
    exact ((_root_.map_ne_zero V.valuation).mpr hd0) (le_zero_iff.mp hh)
  have hmem (i : ι) : d i/c ∈ V := by
    apply V.mem_of_valuation_le_one
    rw [map_div₀,div_le_one₀ (pos_iff_ne_zero.mpr ((_root_.map_ne_zero V.valuation).mpr hc))]
    exact hj i (Finset.mem_univ i)
  let b : ι→V := fun i => ⟨d i/c,hmem i⟩
  let F : V[X] := ∏ i, (X-C (b i))^(m i)
  have hb0 : b iMax=0 := by apply Subtype.ext; simp [b,d]
  have hb1 : b j=1 := by apply Subtype.ext; change c/c=1; exact div_self hc
  have hFmonic : F.Monic := monic_prod_of_monic _ _ (fun i _ => (monic_X_sub_C (b i)).pow _)
  have hFn : F.natDegree=∑ i,m i := by
    unfold F
    rw [natDegree_prod_of_monic]
    · simp
    · intro i _
      exact (monic_X_sub_C (b i)).pow _
  have hFpow : (X:V[X])^m iMax ∣ F := by
    have hh : (X-C (b iMax))^m iMax ∣ F :=
      Finset.dvd_prod_of_mem (fun i => (X-C (b i))^m i) (Finset.mem_univ iMax)
    simpa [hb0] using hh
  have hFroot (i : ι) : F.eval (b i)=0 := by
    unfold F
    rw [eval_prod]
    apply Finset.prod_eq_zero (Finset.mem_univ i)
    simp [eval_pow,(hm i).ne']
  let L := IsLocalRing.ResidueField V
  let φ := IsLocalRing.residue V
  have hpmax : (p:V) ∈ IsLocalRing.maximalIdeal V :=
    V.coe_mem_nonunits_iff.mp hpV
  have hpzero : (p:L)=0 := by
    rw [← map_natCast φ p]
    exact (IsLocalRing.residue_eq_zero_iff _).mpr hpmax
  letI : CharP L p := (CharP.charP_iff_prime_eq_zero hp).mpr hpzero
  have hFCA (k : ℕ) (hk : 0<k) (hkn : k<F.natDegree) :
      ∃ w : V, F.eval w=0 ∧ (hasseDeriv k F).eval w=0 := by
    let n := ∑ i,m i
    have hkn' : k<n := by
      change k<∑ i,m i
      rwa [hFn] at hkn
    obtain ⟨i,hi⟩ := hCA k hk hkn'
    refine ⟨b i,hFroot i,?_⟩
    have hkj : n-k≤n := Nat.sub_le _ _
    have hzero : (∏ j, (1+C (a i-a j)*X)^(m j)).coeff (n-k)=0 := by
      rw [TaylorAux.factor_coeff_eq_hasse _ _ _ _ hkj,
        show n-(n-k)=k by omega]
      exact hi
    have hscaled : (∏ j, (1+C ((d i/c)-(d j/c))*X)^(m j)).coeff (n-k)=0 := by
      rw [scaled_root_coeff a m (a iMax) c i (n-k), hzero,zero_mul]
    have hder : (hasseDeriv k (∏ j,(X-C (d j/c))^(m j))).eval (d i/c)=0 := by
      rw [TaylorAux.factor_coeff_eq_hasse _ _ _ _ hkj,
        show n-(n-k)=k by omega] at hscaled
      exact hscaled
    have hmap : F.map V.toSubring.subtype = ∏ j,(X-C (d j/c))^(m j) := by
      unfold F
      rw [Polynomial.map_prod]
      apply Finset.prod_congr rfl
      intro j _
      simp [b]
    apply Subtype.ext
    change (V.toSubring.subtype ((hasseDeriv k F).eval (b i)))=0
    rw [← eval_map_apply, ← hasseDeriv_map, hmap]
    exact hder
  have H := normalized_map_deficiency_bound p φ F e (m iMax) hFmonic
    (by rwa [hFn]) hFpow
    ⟨b j,by rw [hb1,map_one]; exact one_ne_zero,hFroot j⟩ hFCA
  rwa [hFn] at H

#print axioms exists_prime_nonunit_valuation
#print axioms factorized_CA_prime_power_bound
end CasasAlvero.PrimePowerResidue
