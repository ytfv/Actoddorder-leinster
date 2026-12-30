import Mathlib

/-! Explicit rational pivot on the quartic arising from two split tori.
This is a conditional algebraic step, not a proof of Springer 19.79. -/

namespace Springer.SplitTorus
open Matrix

def N (b q x : ℚ) : ℚ := 1 + b * (q - 1) * (x^2 - 1)
def D (a b q x : ℚ) : ℚ := 1 + (a*q-b) * (x^2 - 1)
def k (a b q : ℚ) : ℚ := (a+b)*(q-1)/2

theorem quartic_factor (a b q x : ℚ) (hab : a-b=1) :
    (x + k a b q * (x^2-1))^2 - N b q x * D a b q x =
      ((q-1)/4) * (x-1)^2 * (x+1) *
        ((q-4*b-1)*x+(q+4*a-1)) := by
  have ha : a=b+1 := by linarith
  subst a
  unfold k N D
  ring

def pivotS (a b q : ℚ) : ℚ := -(q+4*a-1)/(q-4*b-1)
def pivotU (a b q : ℚ) : ℚ :=
  (pivotS a b q + k a b q * ((pivotS a b q)^2-1))/D a b q (pivotS a b q)

theorem pivot_rational (a b q : ℚ) (hab : a-b=1)
    (hn : q-4*b-1 ≠ 0) (hd : D a b q (pivotS a b q) ≠ 0) :
    (pivotU a b q)^2 * D a b q (pivotS a b q) =
      N b q (pivotS a b q) := by
  have hs : (q-4*b-1)*pivotS a b q+(q+4*a-1)=0 := by
    unfold pivotS
    field_simp [hn]
    ring
  have h := quartic_factor a b q (pivotS a b q) hab
  rw [hs, mul_zero] at h
  have he := sub_eq_zero.mp h
  unfold pivotU
  field_simp [hd]
  linear_combination he

def low (a b q x y : ℚ) : ℚ :=
  (x-1)*q*(a*y-b)+(a-b*x)*(y-1)

def high (a b q x y : ℚ) : ℚ :=
  (a*x-b)*q*(y-1)+(x-1)*(a-b*y)

theorem low_zero_of_pivot (a b q s u : ℚ) (hab : a-b=1)
    (h : u^2 * D a b q s = N b q s) :
    low a b q (s^2) (u^2)=0 := by
  unfold low
  calc
    (s^2-1)*q*(a*u^2-b)+(a-b*s^2)*(u^2-1) =
      u^2*((a-b)+(a*q-b)*(s^2-1))-((a-b)+b*(q-1)*(s^2-1)) := by ring
    _ = 0 := by rw [hab]; exact sub_eq_zero.mpr h

theorem simultaneous_zero (a b q x y : ℚ) (hab : a-b=1)
    (hl : low a b q x y=0) (hh : high a b q x y=0) :
    y=x ∨ x*y=1 := by
  have e : low a b q x y*(a*x-b)*(y-1) -
      high a b q x y*(x-1)*(a*y-b) =
        (a-b)^2*(y-x)*(x*y-1) := by unfold low high; ring
  rw [hl, hh, hab] at e
  have hz : (y-x)*(x*y-1)=0 := by linarith
  rcases mul_eq_zero.mp hz with h | h
  · left; exact sub_eq_zero.mp h
  · right; exact sub_eq_zero.mp h

theorem reciprocal_excluded (a b q x y : ℚ)
    (hl : low a b q x y=0) (hq : q≠1) (hx : x≠1)
    (ha : a-b*x≠0) : x*y≠1 := by
  intro hxy
  have e : x*low a b q x y =
      (x-1)*q*(a*(x*y)-b*x)+(a-b*x)*(x*y-x) := by unfold low; ring
  rw [hl, hxy] at e
  have hz : (x-1)*(a-b*x)*(q-1)=0 := by linear_combination -e
  exact (mul_ne_zero (mul_ne_zero (sub_ne_zero.mpr hx) ha)
    (sub_ne_zero.mpr hq)) hz

def T (s : ℚ) : Matrix (Fin 2) (Fin 2) ℚ := !![s, 0; 0, s⁻¹]

def S (a b c d s : ℚ) : Matrix (Fin 2) (Fin 2) ℚ :=
  !![a*d*s-b*c/s, a*b*(1/s-s); c*d*(s-1/s), a*d/s-b*c*s]

theorem lower_left (a b c d s t u : ℚ)
    (hs : s≠0) (ht : t≠0) (hu : u≠0) :
    (s*u*t)*(S a b c d s * T t * S a b c d u) 1 0 =
      c*d*low (a*d) (b*c) (t^2) (s^2) (u^2) := by
  simp [S, T, low, Matrix.mul_apply, Fin.sum_univ_two]
  field_simp [hs, ht, hu]

theorem upper_right (a b c d s t u : ℚ)
    (hs : s≠0) (ht : t≠0) (hu : u≠0) :
    (s*u*t)*(S a b c d s * T t * S a b c d u) 0 1 =
      -(a*b)*high (a*d) (b*c) (t^2) (s^2) (u^2) := by
  simp [S, T, high, Matrix.mul_apply, Fin.sum_univ_two]
  field_simp [hs, ht, hu]
  ring

/-- A rational pivot satisfying the nondegeneracy tests gives an upper
triangular, nondiagonal word in the two tori. -/
theorem triangular_pivot (a b c d s t u : ℚ) (hdet : a*d-b*c=1)
    (hs : s≠0) (ht : t≠0) (hu : u≠0) (ha : a≠0) (hb : b≠0)
    (hp : u^2 * D (a*d) (b*c) (t^2) s = N (b*c) (t^2) s)
    (hneq : u^2≠s^2) (hq : t^2≠1) (hx : s^2≠1)
    (hden : a*d-b*c*s^2≠0) :
    (S a b c d s * T t * S a b c d u) 1 0=0 ∧
      (S a b c d s * T t * S a b c d u) 0 1≠0 := by
  have hl := low_zero_of_pivot (a*d) (b*c) (t^2) s u hdet hp
  constructor
  · have e := lower_left a b c d s t u hs ht hu
    rw [hl, mul_zero] at e
    exact (mul_eq_zero.mp e).resolve_left (mul_ne_zero (mul_ne_zero hs hu) ht)
  · intro h
    have e := upper_right a b c d s t u hs ht hu
    rw [h, mul_zero] at e
    have hh : high (a*d) (b*c) (t^2) (s^2) (u^2)=0 :=
      (mul_eq_zero.mp e.symm).resolve_left (neg_ne_zero.mpr (mul_ne_zero ha hb))
    rcases simultaneous_zero (a*d) (b*c) (t^2) (s^2) (u^2) hdet hl hh with h | h
    · exact hneq h
    · exact reciprocal_excluded (a*d) (b*c) (t^2) (s^2) (u^2) hl hq hx hden h

#print axioms quartic_factor
#print axioms pivot_rational
#print axioms triangular_pivot

open Polynomial

lemma poly_ne_of_eval_ne (p : ℚ[X]) (z : ℚ) (h : p.eval z≠0) :
    p≠0 := by
  intro e
  simp [e] at h

lemma choose_square_avoiding (p : ℚ[X]) (hp : p≠0) :
    ∃ t : ℚ, p.eval (t^2)≠0 := by
  by_contra! h
  have inj : Function.Injective (fun n : ℕ => (n : ℚ)^2) := by
    intro i j e
    have hi : 0 ≤ (i : ℚ) := by positivity
    have hj : 0 ≤ (j : ℚ) := by positivity
    have ee : ((i:ℚ)-(j:ℚ))*((i:ℚ)+(j:ℚ))=0 := by linear_combination e
    have eq : (i:ℚ)=(j:ℚ) := by
      rcases mul_eq_zero.mp ee with e | e <;> linarith
    exact_mod_cast eq
  have inf : Set.Infinite (Set.range (fun n : ℕ => (n:ℚ)^2)) :=
    Set.infinite_range_of_injective inj
  apply hp
  apply Polynomial.eq_zero_of_infinite_isRoot
  apply inf.mono
  rintro _ ⟨n,rfl⟩
  exact h n

/-- The explicit quartic point has all required nonzero factors for some
rational square parameter. This uses only finitely many polynomial exclusions. -/
theorem nondegenerate_parameters (a b : ℚ) (hab : a-b=1) (hsum : a+b≠0) :
    ∃ s t u : ℚ, s≠0 ∧ t≠0 ∧ u≠0 ∧
      u^2 * D a b (t^2) s=N b (t^2) s ∧
      u^2≠s^2 ∧ t^2≠1 ∧ s^2≠1 ∧ a-b*s^2≠0 := by
  let dp : ℚ[X] := X-C (4*b+1)
  let np : ℚ[X] := X+C (4*a-1)
  let pd : ℚ[X] := dp^2+(C a*X-C b)*C (8*(a+b))*(X+1)
  let pn : ℚ[X] := dp^2+C b*C (8*(a+b))*(X-1)*(X+1)
  let ph : ℚ[X] := C a*dp^2-C b*np^2
  let pk : ℚ[X] := (C a*X-C b)*np^2+(C a-C b*X)*dp^2
  have hdp : dp≠0 := by
    apply poly_ne_of_eval_ne _ (4*b+2)
    simp [dp] <;> linarith
  have hnp : np≠0 := by
    apply poly_ne_of_eval_ne _ (2-4*a)
    simp [np] <;> linarith
  have hlin : (-1:ℚ)-(4*b+1)≠0 := by
    intro h
    apply hsum
    linarith
  have hpd : pd≠0 := by
    apply poly_ne_of_eval_ne _ (-1)
    simpa [pd,dp] using pow_ne_zero 2 hlin
  have hpn : pn≠0 := by
    apply poly_ne_of_eval_ne _ (-1)
    simpa [pn,dp] using pow_ne_zero 2 hlin
  have hph : ph≠0 := by
    apply poly_ne_of_eval_ne _ (-1)
    have he : ph.eval (-1)=4*(a+b)^2 := by
      simp [ph,dp,np]
      have ha : a=b+1 := by linarith
      subst a
      ring
    rw [he]
    exact mul_ne_zero (by norm_num) (pow_ne_zero 2 hsum)
  have hpk : pk≠0 := by
    apply poly_ne_of_eval_ne _ (4*b+1)
    have he : pk.eval (4*b+1)=16*(a+b)^4 := by
      simp [pk,dp,np]
      have ha : a=b+1 := by linarith
      subst a
      ring
    rw [he]
    exact mul_ne_zero (by norm_num) (pow_ne_zero 4 hsum)
  let p : ℚ[X] := X*(X-1)*dp*np*pd*pn*ph*pk
  have hp : p≠0 := by
    have hx : (X-1 : ℚ[X])≠0 := by
      apply poly_ne_of_eval_ne _ 0
      norm_num
    exact mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero
      (mul_ne_zero (mul_ne_zero (mul_ne_zero X_ne_zero hx) hdp) hnp) hpd) hpn) hph) hpk
  obtain ⟨t, ht⟩ := choose_square_avoiding p hp
  let q := t^2
  change p.eval q≠0 at ht
  simp only [p, eval_mul, mul_ne_zero_iff] at ht
  rcases ht with ⟨⟨⟨⟨⟨⟨⟨ht0, ht1⟩, hd⟩, hn⟩, hD⟩, hN⟩, hH⟩, hK⟩
  have hq0 : q≠0 := by simpa using ht0
  have hq1 : q≠1 := sub_ne_zero.mp (by simpa using ht1)
  have hd0 : q-4*b-1≠0 := by
    have e : dp.eval q=q-4*b-1 := by simp [dp]; ring
    rwa [e] at hd
  have hn0 : q+4*a-1≠0 := by
    have e : np.eval q=q+4*a-1 := by simp [np]; ring
    rwa [e] at hn
  let s := pivotS a b q
  have hs : s≠0 := div_ne_zero (neg_ne_zero.mpr hn0) hd0
  have hs2 : (s^2-1)*(q-4*b-1)^2=8*(a+b)*(q+1) := by
    dsimp [s,pivotS]
    field_simp [hd0]
    have ha : a=b+1 := by linarith
    subst a
    ring
  have hqplus : q+1≠0 := by dsimp [q]; positivity
  have hs1 : s^2≠1 := by
    intro h
    rw [h, sub_self, zero_mul] at hs2
    exact (mul_ne_zero (mul_ne_zero (by norm_num) hsum) hqplus) hs2.symm
  have heD : D a b q s*(q-4*b-1)^2=pd.eval q := by
    simp [D,pd,dp]
    linear_combination (a*q-b)*hs2
  have heN : N b q s*(q-4*b-1)^2=pn.eval q := by
    simp [N,pn,dp]
    linear_combination b*(q-1)*hs2
  have hD0 : D a b q s≠0 := by
    intro h
    rw [h, zero_mul] at heD
    exact hD heD.symm
  have hN0 : N b q s≠0 := by
    intro h
    rw [h, zero_mul] at heN
    exact hN heN.symm
  have hsnum : s^2*(q-4*b-1)^2=(q+4*a-1)^2 := by
    dsimp [s,pivotS]
    field_simp [hd0] <;> ring
  have heH : (a-b*s^2)*(q-4*b-1)^2=ph.eval q := by
    simp [ph,dp,np]
    linear_combination -b*hsnum
  have hH0 : a-b*s^2≠0 := by
    intro h
    rw [h, zero_mul] at heH
    exact hH heH.symm
  have heK : ((a*q-b)*s^2+(a-b*q))*(q-4*b-1)^2=pk.eval q := by
    simp [pk,dp,np]
    linear_combination (a*q-b)*hsnum
  have hK0 : (a*q-b)*s^2+(a-b*q)≠0 := by
    intro h
    rw [h, zero_mul] at heK
    exact hK heK.symm
  let u := pivotU a b q
  have hu2 : u^2*D a b q s=N b q s := pivot_rational a b q hab hd0 hD0
  have hu : u≠0 := by
    intro h
    rw [h, zero_pow (by decide : 2≠0), zero_mul] at hu2
    exact hN0 hu2.symm
  have hneq : u^2≠s^2 := by
    intro h
    have he : N b q s-s^2*D a b q s =
      (1-s^2)*((a*q-b)*s^2+(a-b*q)) := by
      unfold N D
      have ha : a=b+1 := by linarith
      subst a
      ring
    rw [← hu2, h, sub_self] at he
    exact (mul_ne_zero (sub_ne_zero.mpr (Ne.symm hs1)) hK0) he.symm
  exact ⟨s,t,u,hs,by intro h; apply hq0; simp [q,h],hu,hu2,hneq,hq1,hs1,hH0⟩

theorem exists_triangular_word (a b c d : ℚ)
    (hdet : a*d-b*c=1) (hsum : a*d+b*c≠0) (ha : a≠0) (hb : b≠0) :
    ∃ s t u : ℚ, s≠0 ∧ t≠0 ∧ u≠0 ∧
      (S a b c d s * T t * S a b c d u) 1 0=0 ∧
      (S a b c d s * T t * S a b c d u) 0 1≠0 := by
  obtain ⟨s,t,u,hs,ht,hu,hp,hn,hq,hx,hd⟩ :=
    nondegenerate_parameters (a*d) (b*c) hdet hsum
  obtain ⟨hl,hh⟩ := triangular_pivot a b c d s t u hdet hs ht hu ha hb hp hn hq hx hd
  exact ⟨s,t,u,hs,ht,hu,hl,hh⟩

#print axioms nondegenerate_parameters
#print axioms exists_triangular_word


/-! Rational algebraic core of the finite-index torus argument. The elliptic
curve and local convergence facts are in the mathematical note. -/

def crossDiff (x z K r : ℚ) : ℚ :=
  (r*z-1)*(z-K)*(r*x-K)*(x-1)-(r*x-1)*(x-K)*(r*z-K)*(z-1)

noncomputable def crossPoly (x z K : ℚ) : ℚ[X] :=
  (C z*X-1)*C (z-K)*(C x*X-C K)*C (x-1) -
    (C x*X-1)*C (x-K)*(C z*X-C K)*C (z-1)

lemma cross_eval (x z K r : ℚ) :
    (crossPoly x z K).eval r=crossDiff x z K r := by
  simp [crossPoly,crossDiff]
  ring

theorem cross_inverse (x z K : ℚ) (hx : x≠0) :
    crossDiff x z K x⁻¹=(z/x-1)*(z-K)*(1-K)*(x-1) := by
  unfold crossDiff
  field_simp [hx]
  ring

/-- Distinct points avoiding the branch lines cannot obey the same
cross-ratio scaling law at infinitely many rational scalars. -/
theorem cross_ratio_no_infinite (x z K : ℚ)
    (hx : x≠0) (hzx : z≠x) (hzk : z≠K) (hk : K≠1) (hx1 : x≠1)
    (hinf : Set.Infinite {r : ℚ | crossDiff x z K r=0}) : False := by
  have hfrac : z/x-1≠0 := by
    intro h
    apply hzx
    field_simp [hx] at h
    linarith
  have hp : crossPoly x z K≠0 := by
    apply poly_ne_of_eval_ne _ x⁻¹
    rw [cross_eval,cross_inverse x z K hx]
    exact mul_ne_zero (mul_ne_zero (mul_ne_zero hfrac (sub_ne_zero.mpr hzk))
      (sub_ne_zero.mpr (Ne.symm hk))) (sub_ne_zero.mpr hx1)
  apply hp
  apply Polynomial.eq_zero_of_infinite_isRoot
  apply hinf.mono
  intro r hr
  change (crossPoly x z K).eval r=0
  rw [cross_eval]
  exact hr

/-- The scalar on the fixed vector, after a torus transport from x to y and
back, has this explicit square. -/
theorem transport_eigenvalue_sq (x y K s t : ℚ)
    (hx : x≠0) (hx1 : x-1≠0) (hxk : x-K≠0)
    (hy1 : y-1≠0) (hyk : y-K≠0)
    (hs : s^2=y/x)
    (ht : t^2=((y-1)/(y-K))/((x-1)/(x-K))) :
    ((s/t)*(x-K)/(y-K))^2 =
      (y*(x-1)*(x-K))/(x*(y-1)*(y-K)) := by
  rw [div_pow,mul_pow,div_pow,hs,ht]
  field_simp [hx,hx1,hxk,hy1,hyk]

/-- Diagonal entries a,d and determinant one give exact root scaling. -/
theorem upper_conjugation (a b c d : ℚ) (h : a*d=1) :
    (!![a,b;0,d] : Matrix (Fin 2) (Fin 2) ℚ) *
      !![1,c;0,1] * !![d,-b;0,a] = !![1,a^2*c;0,1] := by
  have hd : d*a=1 := by simpa [mul_comm] using h
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply,Fin.sum_univ_two,h,hd] <;> ring

#print axioms cross_ratio_no_infinite
#print axioms transport_eigenvalue_sq
#print axioms upper_conjugation

end Springer.SplitTorus
