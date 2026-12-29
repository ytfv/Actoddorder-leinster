import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Algebra.Polynomial.HasseDeriv
import Mathlib.Tactic

open Polynomial
namespace CasasAlvero.NearPrimeClusterBound

variable {K : Type*} [Field K]

/-- If X^p A+B is nonproportional in characteristic p and both blocks have
small degree, every residue root has multiplicity at most that degree. -/
theorem cluster_bound (p u m : ℕ) [Fact p.Prime] [CharP K p]
    (A B : K[X]) (a : K)
    (hAu : A.natDegree ≤ u) (hBu : B.natDegree ≤ u) (hup : u < p)
    (hNon : ∀ c : K, C c * A + B ≠ 0)
    (hdiv : (X - C a)^m ∣ X^p*A+B) : m ≤ u := by
  by_contra hm
  have hmu : u+1 ≤ m := by omega
  have hpu : u+1 ≤ p := by omega
  have hpow : (X-C a)^p = X^p-C (a^p) := by
    rw [sub_pow_char, C_pow]
  have hsmall : (X-C a)^(u+1) ∣ X^p*A+B :=
    (pow_dvd_pow _ hmu).trans hdiv
  have hlarge : (X-C a)^(u+1) ∣ (X-C a)^p*A :=
    dvd_mul_of_dvd_left (pow_dvd_pow _ hpu) _
  have hdiff : (X-C a)^(u+1) ∣ C (a^p)*A+B := by
    convert dvd_sub hsmall hlarge using 1
    rw [hpow]
    ring
  have hdeg : (C (a^p)*A+B).natDegree ≤ u := by
    apply (natDegree_add_le _ _).trans
    apply max_le
    · exact (natDegree_C_mul_le _ _).trans hAu
    · exact hBu
  have hs := natDegree_le_of_dvd hdiff (hNon (a^p))
  rw [natDegree_pow, natDegree_X_sub_C] at hs
  omega

#print axioms cluster_bound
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


/-- Every vanishing binomial coefficient forces the corresponding descending
coefficient of the CA polynomial to vanish, in arbitrary characteristic.
This is stronger than just the prime-power-divisibility support statement. -/
theorem triangular_binomial_support (n δ : ℕ) (a w : ℕ → K)
    (hw : ∀ j : ℕ, 0 < j → j ≤ δ →
      ∑ i ∈ Finset.range (j+1), ((n-i).choose (j-i):K)*a i*(w j)^(j-i)=0) :
    ∀ j : ℕ, j≤δ → (n.choose j : K)=0 → a j=0 := by
  intro j
  induction j using Nat.strong_induction_on with
  | ind j ih =>
    intro hjδ hjzero
    have hj : 0 < j := by
      by_contra h
      have hh : j=0 := by omega
      subst j
      simp at hjzero
    have he := hw j hj hjδ
    rw [Finset.sum_range_succ] at he
    simp only [Nat.sub_self, Nat.choose_zero_right, Nat.cast_one, one_mul, pow_zero, mul_one] at he
    have hz : (∑ i ∈ Finset.range j, ((n-i).choose (j-i):K)*a i*(w j)^(j-i))=0 := by
      apply Finset.sum_eq_zero
      intro i hi
      have hij := Finset.mem_range.mp hi
      by_cases hi0 : (n.choose i : K)=0
      · rw [ih i hij (hij.le.trans hjδ) hi0, mul_zero, zero_mul]
      · have hc : (n.choose j : K)*(j.choose i : K) =
            (n.choose i : K)*((n-i).choose (j-i):K) := by
          have hnat := Nat.choose_mul (n:=n) (k:=j) (s:=i) hij.le
          simpa only [Nat.cast_mul] using congrArg (fun t : ℕ => (t : K)) hnat
        rw [hjzero,zero_mul] at hc
        have h0 : ((n-i).choose (j-i):K)=0 := (mul_eq_zero.mp hc.symm).resolve_left hi0
        rw [h0,zero_mul,zero_mul]
    rwa [hz,zero_add] at he

/-- Positive-characteristic Hasse witnesses constrain the full support to
Lucas-allowed exponents, with no condition that p divides the degree. -/
theorem CA_binomial_support (P : K[X])
    (hCA : ∀ j : ℕ, 0 < j → j < P.natDegree → ∃ w : K,
      P.eval w=0 ∧ (hasseDeriv j P).eval w=0) :
    ∀ k : ℕ, (P.natDegree.choose k : K)=0 → P.coeff k=0 := by
  classical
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
  have hsup := triangular_binomial_support n (n-1) (fun i => P.coeff (n-i)) w htri
  intro k hk
  by_cases hkn : k≤n
  · have hkp : 0<k := by
      by_contra hh
      have h0 : k=0 := by omega
      subst k
      simp at hk
    have hzero : (n.choose (n-k) : K)=0 := by
      change (n.choose k : K)=0 at hk
      rw [Nat.choose_symm hkn]
      exact hk
    have he := hsup (n-k) (by omega) hzero
    rwa [show n-(n-k)=k by omega] at he
  · exact coeff_eq_zero_of_natDegree_lt (Nat.lt_of_not_ge hkn)

#print axioms CA_binomial_support


/-- The multiplicity mass of a centered root cluster in a factorized
Hasse–CA polynomial must be a binomial-allowed exponent. Thus in CharP p
it is a base-p digit submask of the degree, by Lucas. -/
theorem centered_cluster_binomial_nonzero {ι : Type*} [Fintype ι]
    [DecidableEq ι] [DecidableEq K] (b : ι → K) (m : ι → ℕ)
    (hCA : ∀ j : ℕ, 0 < j → j < ∑ i, m i → ∃ w : K,
      (∏ i, (X-C (b i))^(m i)).eval w=0 ∧
      (hasseDeriv j (∏ i, (X-C (b i))^(m i))).eval w=0) :
    ((∑ i, m i).choose (∑ i ∈ (Finset.univ : Finset ι).filter (fun i => b i=0), m i) : K) ≠ 0 := by
  classical
  let s := (Finset.univ : Finset ι).filter (fun i => b i=0)
  let t := (Finset.univ : Finset ι).filter (fun i => ¬b i=0)
  let M := ∑ i ∈ s, m i
  let F : K[X] := ∏ i, (X-C (b i))^(m i)
  let G : K[X] := ∏ i ∈ t, (X-C (b i))^(m i)
  have hFn : F.natDegree=∑ i,m i := by
    unfold F
    rw [natDegree_prod_of_monic]
    · simp
    · intro i _
      exact (monic_X_sub_C (b i)).pow _
  have hsplit : F=X^M*G := by
    unfold F G M
    have h := Finset.prod_filter_mul_prod_filter_not (Finset.univ : Finset ι)
      (fun i => b i=0) (fun i => (X-C (b i))^(m i))
    rw [← h]
    change (∏ i ∈ s, (X-C (b i))^(m i)) * (∏ i ∈ t, (X-C (b i))^(m i)) = _
    congr 1
    rw [← Finset.prod_pow_eq_pow_sum]
    apply Finset.prod_congr rfl
    intro i hi
    have h_i : b i=0 := (Finset.mem_filter.mp hi).2
    rw [h_i, C_0, sub_zero]
  have hG0 : G.coeff 0 ≠ 0 := by
    rw [coeff_zero_eq_eval_zero]
    unfold G
    rw [eval_prod]
    apply Finset.prod_ne_zero_iff.mpr
    intro i hi
    have hib : b i≠0 := (Finset.mem_filter.mp hi).2
    simp [eval_pow, hib]
  have hc : F.coeff M ≠ 0 := by
    rw [hsplit]
    have hh : (X ^ M * G).coeff M = G.coeff 0 := by
      simpa only [zero_add] using coeff_X_pow_mul G M 0
    rw [hh]
    exact hG0
  intro hchoose
  apply hc
  apply CA_binomial_support F (fun j hj hjn => hCA j hj (by rwa [hFn] at hjn)) M
  rw [hFn]
  exact hchoose

#print axioms centered_cluster_binomial_nonzero

end CasasAlvero.NearPrimeClusterBound
