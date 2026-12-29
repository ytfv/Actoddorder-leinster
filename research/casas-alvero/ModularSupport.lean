import Mathlib

namespace CasasAlvero
open Polynomial

variable {K : Type*} [Field K]

theorem coeff_zero_of_choose_zero (P : Polynomial K) (n : ℕ)
    (hn : P.natDegree ≤ n)
    (hroot : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0)
    (k : ℕ) (hk : k ≤ n) (hc : (n.choose k : K) = 0) :
    P.coeff k = 0 := by
  have aux : ∀ d j : ℕ, n - j = d → j ≤ n →
      (n.choose j : K) = 0 → P.coeff j = 0 := by
    intro d
    refine Nat.strong_induction_on d ?_
    intro d ih j hd hj hz
    have hj0 : 0 < j := by
      by_contra! h
      have h' : j = 0 := by omega
      subst j
      simp at hz
    have hjn : j < n := by
      by_contra! h
      have h' : j = n := by omega
      subst j
      simp at hz
    have hpoly : Polynomial.hasseDeriv j P = Polynomial.C (P.coeff j) := by
      ext m
      by_cases hm : m = 0
      · subst m
        simp [Polynomial.hasseDeriv_coeff]
      · have hzero : (Polynomial.hasseDeriv j P).coeff m = 0 := by
          rw [Polynomial.hasseDeriv_coeff]
          by_cases hbound : m + j ≤ n
          · have hNat : n.choose (m + j) * (m + j).choose j =
                  n.choose j * (n - j).choose ((m + j) - j) := by
              exact Nat.choose_mul (by omega)
            have hMul := congrArg (fun z : ℕ => (z : K)) hNat
            simp only [Nat.cast_mul, hz, zero_mul] at hMul
            rcases mul_eq_zero.mp hMul with hb | hb
            · have hcoef := ih (n - (m + j)) (by omega) (m + j) rfl hbound hb
              rw [hcoef, mul_zero]
            · rw [hb, zero_mul]
          · have hcoef : P.coeff (m + j) = 0 :=
              Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
            rw [hcoef, mul_zero]
        rw [hzero, Polynomial.coeff_C_of_ne_zero hm]
    obtain ⟨x, hx⟩ := hroot j hj0 hjn
    rw [hpoly] at hx
    simpa using hx
  exact aux (n - k) k rfl hk hc

#print axioms coeff_zero_of_choose_zero

open scoped BigOperators

theorem coeff_zero_of_digit_lt (P : Polynomial K) (n p a i k : ℕ)
    [Fact p.Prime] [CharP K p]
    (hn : P.natDegree ≤ n)
    (hroot : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0)
    (hk : k ≤ n) (ha : n < p ^ a) (hi : i < a)
    (hdigit : n / p ^ i % p < k / p ^ i % p) :
    P.coeff k = 0 := by
  have hprod : (∏ j ∈ Finset.range a,
      (n / p ^ j % p).choose (k / p ^ j % p)) = 0 := by
    apply Finset.prod_eq_zero (i := i) (Finset.mem_range.mpr hi)
    exact Nat.choose_eq_zero_iff.mpr hdigit
  have hLucas := Choose.lucas_theorem_nat (n := n) (k := k) (p := p)
    ha (lt_of_le_of_lt hk ha)
  rw [hprod] at hLucas
  have hdiv : p ∣ n.choose k := Nat.modEq_zero_iff_dvd.mp hLucas
  apply coeff_zero_of_choose_zero P n hn hroot k hk
  exact (CharP.cast_eq_zero_iff K p (n.choose k)).2 hdiv

theorem eq_X_pow_of_all_choose_zero (P : Polynomial K) (n : ℕ)
    (hn : P.natDegree = n) (hm : P.Monic) (h0 : P.coeff 0 = 0)
    (hroot : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0)
    (hchoose : ∀ j : ℕ, 0 < j → j < n → (n.choose j : K) = 0) :
    P = Polynomial.X ^ n := by
  ext j
  by_cases hj : j = n
  · subst j
    rw [Polynomial.coeff_X_pow_self, ← hn, Polynomial.coeff_natDegree]
    exact hm
  · rw [Polynomial.coeff_X_pow, if_neg hj]
    by_cases hj0 : j = 0
    · simpa [hj0] using h0
    by_cases hjn : j < n
    · exact coeff_zero_of_choose_zero P n hn.le hroot j (le_of_lt hjn)
        (hchoose j (by omega) hjn)
    · exact Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)

#print axioms coeff_zero_of_digit_lt
#print axioms eq_X_pow_of_all_choose_zero


/-- The lowest base-p digit alone forces a coefficient gap even when
n exceeds 2p. This is the support lemma for bivariate Frobenius reduction. -/
theorem unit_digit_coeff_zero (P : Polynomial K) (n p k : ℕ)
    [Fact p.Prime] [CharP K p]
    (hn : P.natDegree ≤ n)
    (hroot : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0)
    (hk : k ≤ n) (hd : n % p < k % p) : P.coeff k = 0 := by
  apply coeff_zero_of_choose_zero P n hn hroot k hk
  have hmod := Choose.choose_modEq_choose_mod_mul_choose_div_nat
    (n := n) (k := k) (p := p)
  have hz : (n % p).choose (k % p) = 0 := Nat.choose_eq_zero_iff.mpr hd
  rw [hz, zero_mul] at hmod
  exact (CharP.cast_eq_zero_iff K p (n.choose k)).2 (Nat.modEq_zero_iff_dvd.mp hmod)

#print axioms unit_digit_coeff_zero

/-- Translation commutes with Hasse derivatives in every characteristic. -/
theorem hasseDeriv_taylor_comm (P : Polynomial K) (x : K) (j : ℕ) :
    Polynomial.hasseDeriv j (Polynomial.taylor x P) =
      Polynomial.taylor x (Polynomial.hasseDeriv j P) := by
  ext k
  rw [Polynomial.hasseDeriv_coeff, Polynomial.taylor_coeff, Polynomial.taylor_coeff]
  have h := LinearMap.congr_fun (Polynomial.hasseDeriv_comp (R := K) k j) P
  simp only [LinearMap.comp_apply, LinearMap.smul_apply] at h
  rw [h, Nat.choose_symm_of_eq_add (rfl : k+j=k+j)]
  simp

/-- Applying the lowest-digit coefficient restriction after translating to
an arbitrary root gives the lowest-digit restriction on its multiplicity. -/
theorem rootMultiplicity_unit_digit_le (P : Polynomial K) (n p : ℕ)
    [Fact p.Prime] [CharP K p]
    (hn : P.natDegree ≤ n) (hP : P ≠ 0)
    (hroot : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0) (a : K) :
    P.rootMultiplicity a % p ≤ n % p := by
  let m := P.rootMultiplicity a
  have hm : m ≤ n := by
    classical
    change P.rootMultiplicity a ≤ n
    rw [← Polynomial.count_roots]
    exact (Multiset.count_le_card a P.roots).trans ((Polynomial.card_roots' P).trans hn)
  have hroot' : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j (Polynomial.taylor a P)).eval x = 0 := by
    intro j hj hjn
    obtain ⟨x,hx⟩ := hroot j hj hjn
    refine ⟨x-a, ?_⟩
    rw [hasseDeriv_taylor_comm, Polynomial.taylor_apply, Polynomial.eval_comp]
    simpa using hx
  by_contra! hbad
  have hzero := unit_digit_coeff_zero (Polynomial.taylor a P) n p m
    (by simpa using hn) hroot' hm hbad
  have hfac := P.pow_mul_divByMonic_rootMultiplicity_eq a
  have hfac' : X^m * Polynomial.taylor a (P /ₘ (X-C a)^m) = Polynomial.taylor a P := by
    have h := congrArg (Polynomial.taylor a) hfac
    simpa [m, Polynomial.taylor_pow] using h
  have hcoeff : (X^m * Polynomial.taylor a (P /ₘ (X-C a)^m)).coeff m =
      (Polynomial.taylor a (P /ₘ (X-C a)^m)).coeff 0 := by
    simpa only [Nat.zero_add] using Polynomial.coeff_X_pow_mul (Polynomial.taylor a (P /ₘ (X-C a)^m)) m 0
  rw [← hfac', hcoeff, Polynomial.taylor_coeff_zero] at hzero
  exact Polynomial.eval_divByMonic_pow_rootMultiplicity_ne_zero a hP hzero

#print axioms hasseDeriv_taylor_comm
#print axioms rootMultiplicity_unit_digit_le

/-- Lucas's theorem forces the coefficient gap in degree p+u.
For a prime characteristic p and 0 ≤ u < p, every coefficient whose
index k lies strictly between u and p vanishes in a Hasse-CA polynomial
of degree at most p+u. This is the p+u analogue of the prime-plus-one
obstruction and is used with (p,u)=(17,3) in the degree-20 profile sieve.
-/
theorem degree_p_plus_u_gap_coeff_zero (P : Polynomial K) (p u k : ℕ)
    [Fact p.Prime] [CharP K p]
    (hu : u < p)
    (hn : P.natDegree ≤ p + u)
    (hroot : ∀ j : ℕ, 0 < j → j < p + u →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0)
    (hku : u < k) (hkp : k < p) :
    P.coeff k = 0 := by
  have hp : 2 ≤ p := Nat.Prime.two_le (Fact.out : p.Prime)
  have hp_mul : 2 * p ≤ p * p := Nat.mul_le_mul_right p hp
  have hsmall : p + u < 2 * p := by omega
  have hpow : p + u < p ^ 2 := by
    exact lt_of_lt_of_le hsmall (by simpa [pow_two] using hp_mul)
  have hmod : (p + u) % p = u := by
    calc
      (p + u) % p = ((p % p) + (u % p)) % p := by rw [Nat.add_mod]
      _ = u := by simp [Nat.mod_eq_of_lt hu]
  have hkmod : k % p = k := Nat.mod_eq_of_lt hkp
  have hdigit : (p + u) / p ^ 0 % p < k / p ^ 0 % p := by
    simpa only [pow_zero, Nat.div_one, hmod, hkmod] using hku
  exact coeff_zero_of_digit_lt P (p + u) p 2 0 k hn hroot
    (by omega) hpow (by omega) hdigit

#print axioms degree_p_plus_u_gap_coeff_zero


/-- In degree p+1 and characteristic p, every interior coefficient with
index 2 ≤ k < p vanishes for a Hasse-CA polynomial.  This is the
prime-plus-one Lucas obstruction used in the degree-20 attack (p = 19).
It is only a characteristic-p statement; the valuation/realisation bridge
from characteristic zero is a separate argument. -/
theorem prime_plus_one_interior_coeff_zero (P : Polynomial K) (p k : ℕ)
    [Fact p.Prime] [CharP K p]
    (hn : P.natDegree ≤ p + 1)
    (hroot : ∀ j : ℕ, 0 < j → j < p + 1 →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0)
    (hk : 2 ≤ k) (hkp : k < p) :
    P.coeff k = 0 := by
  have hp2 : 2 ≤ p := Nat.Prime.two_le (Fact.out : p.Prime)
  have hp_mul : 2 * p ≤ p * p := Nat.mul_le_mul_right p hp2
  have hpow : p + 1 < p ^ 2 := by
    nlinarith
  have hmod : (p + 1) % p = 1 := by
    have hp1 : 1 < p := by omega
    simpa [Nat.mod_eq_of_lt hp1] using (Nat.add_mod p 1 p)
  have hdigit :
      (p + 1) / p ^ 0 % p < k / p ^ 0 % p := by
    simp only [pow_zero, Nat.div_one]
    rw [hmod, Nat.mod_eq_of_lt hkp]
    exact hk
  exact coeff_zero_of_digit_lt P (p + 1) p 2 0 k hn hroot
    (by omega) hpow (by omega) hdigit

#print axioms prime_plus_one_interior_coeff_zero

/-- Lucas descent: a missing trailing divisibility forces p | choose. -/
theorem dvd_choose_of_not_dvd_pow (p a m k : ℕ) [Fact p.Prime]
    (hk : ¬ p ^ a ∣ k) : p ∣ (p ^ a * m).choose k := by
  induction a generalizing k with
  | zero => simp at hk
  | succ a ih =>
    have hN : p ^ (a + 1) * m = p * (p ^ a * m) := by
      rw [pow_succ]
      ac_rfl
    rw [hN]
    by_cases hpk : p ∣ k
    · rcases hpk with ⟨l, rfl⟩
      have hk' : ¬ p ^ a ∣ l := by
        intro hd
        rcases hd with ⟨s, hs⟩
        apply hk
        refine ⟨s, ?_⟩
        rw [hs, pow_succ]
        ac_rfl
      have hd := ih l hk'
      have hmod := Choose.choose_mul_mul_modEq_choose_nat
        (a := p ^ a * m) (b := l) (p := p)
      exact Nat.modEq_zero_iff_dvd.mp
        (hmod.trans (Nat.modEq_zero_iff_dvd.mpr hd))
    · have hmod := Choose.choose_modEq_choose_mod_mul_choose_div_nat
        (n := p * (p ^ a * m)) (k := k) (p := p)
      have hmod0 : (p * (p ^ a * m)) % p = 0 := by simp
      have hkmod : 0 < k % p := Nat.emod_pos_of_not_dvd hpk
      have hchoose : (0 : ℕ).choose (k % p) = 0 :=
        Nat.choose_eq_zero_iff.mpr hkmod
      rw [hmod0, hchoose, zero_mul] at hmod
      exact Nat.modEq_zero_iff_dvd.mp hmod

theorem expand_contract_of_hasse_roots (P : Polynomial K) (n p a : ℕ)
    [Fact p.Prime] [CharP K p]
    (hn : P.natDegree ≤ n) (hdiv : p ^ a ∣ n)
    (hroot : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0) :
    (Polynomial.expand K (p ^ a)) (Polynomial.contract (p ^ a) P) = P := by
  have hq : 0 < p ^ a := pow_pos (Nat.Prime.pos (Fact.out : p.Prime)) _
  ext k
  rw [Polynomial.coeff_expand hq]
  by_cases hk : p ^ a ∣ k
  · rw [if_pos hk, Polynomial.coeff_contract (ne_of_gt hq), Nat.div_mul_cancel hk]
  · rw [if_neg hk]
    symm
    by_cases hkn : k ≤ n
    · apply coeff_zero_of_choose_zero P n hn hroot k hkn
      rcases hdiv with ⟨m, hm⟩
      rw [hm]
      exact (CharP.cast_eq_zero_iff K p ((p ^ a * m).choose k)).2
        (dvd_choose_of_not_dvd_pow p a m k hk)
    · exact Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)

theorem prime_pow_dvd_rootMultiplicity (P : Polynomial K) (n p a : ℕ)
    [Fact p.Prime] [CharP K p]
    (hn : P.natDegree ≤ n) (hdiv : p ^ a ∣ n)
    (hroot : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0) (x : K) :
    p ^ a ∣ Polynomial.rootMultiplicity x P := by
  have hE := expand_contract_of_hasse_roots P n p a hn hdiv hroot
  refine ⟨Polynomial.rootMultiplicity (x ^ p ^ a) (Polynomial.contract (p ^ a) P), ?_⟩
  calc
    Polynomial.rootMultiplicity x P = Polynomial.rootMultiplicity x
        ((Polynomial.expand K (p ^ a)) (Polynomial.contract (p ^ a) P)) :=
      congrArg (Polynomial.rootMultiplicity x) hE.symm
    _ = _ := Polynomial.rootMultiplicity_expand_pow

private theorem two_counts_le_card {α : Type*} [DecidableEq α]
    (s : Multiset α) (x y : α) (hxy : x ≠ y) :
    s.count x + s.count y ≤ s.card := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons z s ih =>
    simp only [Multiset.count_cons, Multiset.card_cons]
    by_cases hx : x = z <;> by_cases hy : y = z
    · exact (hxy (hx.trans hy.symm)).elim
    · have hcount : Multiset.count y s ≤ s.card :=
        Multiset.count_le_card y s
      simp [hx, hy] at *
      omega
    · have hcount : Multiset.count x s ≤ s.card :=
        Multiset.count_le_card x s
      simp [hx, hy] at *
      omega
    · simp [hx, hy] at *
      omega

theorem rootMultiplicity_le_sub_prime_pow (P : Polynomial K) (n p a : ℕ)
    [Fact p.Prime] [CharP K p]
    (hn : P.natDegree ≤ n) (hdiv : p ^ a ∣ n)
    (hroot : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0)
    (x y : K) (hxy : x ≠ y) (hy : 0 < Polynomial.rootMultiplicity y P) :
    Polynomial.rootMultiplicity x P ≤ n - p ^ a := by
  classical
  have hq : p ^ a ≤ Polynomial.rootMultiplicity y P :=
    Nat.le_of_dvd hy (prime_pow_dvd_rootMultiplicity P n p a hn hdiv hroot y)
  have hsum := two_counts_le_card P.roots x y hxy
  rw [Polynomial.count_roots, Polynomial.count_roots] at hsum
  have hcard := Polynomial.card_roots' P
  omega

#print axioms dvd_choose_of_not_dvd_pow
#print axioms expand_contract_of_hasse_roots
#print axioms prime_pow_dvd_rootMultiplicity
#print axioms rootMultiplicity_le_sub_prime_pow


/-- In characteristic 19, a centered monic degree-20 polynomial satisfying
the Hasse-derivative root conditions has no terms of degrees 2 through 18.
This is the exact finite-characteristic shape used in the degree-20
valuation reduction; the valuation-normalisation argument is separate. -/
theorem degree20_centered_shape (P : Polynomial K) [CharP K 19]
    (hn : P.natDegree = 20) (hm : P.Monic)
    (h0 : P.coeff 0 = 0) (h19 : P.coeff 19 = 0)
    (hroot : ∀ j : ℕ, 0 < j → j < 20 →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0) :
    P = Polynomial.X ^ 20 + Polynomial.C (P.coeff 1) * Polynomial.X := by
  letI : Fact (Nat.Prime (19 : ℕ)) := ⟨by norm_num⟩
  ext k
  by_cases hk0 : k = 0
  · subst k
    simp [h0]
  by_cases hk1 : k = 1
  · subst k
    simp
  by_cases hk19 : k = 19
  · subst k
    simp [h19]
  by_cases hk20 : k = 20
  · subst k
    have hlead : P.coeff 20 = 1 := by
      rw [← hn, Polynomial.coeff_natDegree]
      exact hm
    simp [hlead]
  by_cases hlt : k < 20
  · have hk2 : 2 ≤ k := by omega
    have hk19' : k < 19 := by omega
    have hz := prime_plus_one_interior_coeff_zero P 19 k (by omega) hroot hk2 hk19'
    simp [hz, hk20, Polynomial.coeff_X_of_ne_one hk1]
  · have hkgt : 20 < k := by omega
    have hz : P.coeff k = 0 :=
      Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
    simp [hz, hk20, Polynomial.coeff_X_of_ne_one hk1]

/-- The surviving linear coefficient in the characteristic-19 centered
degree-20 shape is nonzero whenever the reduced polynomial has a nonzero
root. -/
theorem degree20_linear_coeff_ne_zero (P : Polynomial K) [CharP K 19]
    (hn : P.natDegree = 20) (hm : P.Monic)
    (h0 : P.coeff 0 = 0) (h19 : P.coeff 19 = 0)
    (hroot : ∀ j : ℕ, 0 < j → j < 20 →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0)
    (hunit : ∃ x : K, x ≠ 0 ∧ Polynomial.eval x P = 0) :
    P.coeff 1 ≠ 0 := by
  rcases hunit with ⟨x, hx0, hx⟩
  have hshape := degree20_centered_shape P hn hm h0 h19 hroot
  have heval : x ^ 20 + P.coeff 1 * x = 0 := by
    have hpEval :
        P.eval x =
          (Polynomial.X ^ 20 + Polynomial.C (P.coeff 1) * Polynomial.X).eval x :=
      congrArg (fun Q : Polynomial K => Q.eval x) hshape
    rw [hx] at hpEval
    simpa using hpEval.symm
  intro hzero
  have hpow : x ^ 20 = 0 := by simpa [hzero] using heval
  exact (pow_ne_zero 20 hx0) hpow

#print axioms degree20_centered_shape
#print axioms degree20_linear_coeff_ne_zero

end CasasAlvero



namespace CasasAlvero
open Polynomial
variable {K : Type*} [Field K]

/-- Every root multiplicity of a Hasse--Casas--Alvero polynomial has a
nonzero degree-binomial coefficient in the base characteristic.  Equivalently,
Lucas' theorem implies that the multiplicity is digitwise bounded by the
degree. -/
theorem rootMultiplicity_choose_cast_ne_zero (P : Polynomial K) (n p : ℕ)
    [Fact p.Prime] [CharP K p]
    (hn : P.natDegree ≤ n) (hP : P ≠ 0)
    (hroot : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0) (a : K) :
    (n.choose (P.rootMultiplicity a) : K) ≠ 0 := by
  classical
  let m := P.rootMultiplicity a
  have hm : m ≤ n := by
    change P.rootMultiplicity a ≤ n
    rw [← Polynomial.count_roots]
    exact (Multiset.count_le_card a P.roots).trans
      ((Polynomial.card_roots' P).trans hn)
  have hroot' : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K,
        (Polynomial.hasseDeriv j (Polynomial.taylor a P)).eval x = 0 := by
    intro j hj hjn
    obtain ⟨x, hx⟩ := hroot j hj hjn
    refine ⟨x-a, ?_⟩
    rw [hasseDeriv_taylor_comm, Polynomial.taylor_apply, Polynomial.eval_comp]
    simpa using hx
  intro hchoose
  have hzero := coeff_zero_of_choose_zero (Polynomial.taylor a P) n
    (by simpa using hn) hroot' m (by simpa [m] using hm) (by simpa [m] using hchoose)
  have hfac := P.pow_mul_divByMonic_rootMultiplicity_eq a
  have hfac' :
      X^m * Polynomial.taylor a (P /ₘ (X-C a)^m) =
        Polynomial.taylor a P := by
    have h := congrArg (Polynomial.taylor a) hfac
    simpa [m, Polynomial.taylor_pow] using h
  have hcoeff :
      (X^m * Polynomial.taylor a (P /ₘ (X-C a)^m)).coeff m =
        (Polynomial.taylor a (P /ₘ (X-C a)^m)).coeff 0 := by
    simpa only [Nat.zero_add] using
      Polynomial.coeff_X_pow_mul
        (Polynomial.taylor a (P /ₘ (X-C a)^m)) m 0
  rw [← hfac', hcoeff, Polynomial.taylor_coeff_zero] at hzero
  exact (Polynomial.eval_divByMonic_pow_rootMultiplicity_ne_zero a hP hzero)

#print axioms rootMultiplicity_choose_cast_ne_zero

end CasasAlvero

