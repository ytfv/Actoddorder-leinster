import Mathlib

/-! Finite group equations isolating trace-two matrices and a concrete
relative equation-transfer criterion. The transfer property itself is an
explicit additional hypothesis, not a consequence established from Springer
uniqueness. -/

namespace Springer.EquationIsolation
open Matrix

abbrev S := Matrix.SpecialLinearGroup (Fin 2) ℚ
abbrev M := Matrix (Fin 2) (Fin 2) ℚ

def mat : S →* M where
  toFun g := g.val
  map_one' := rfl
  map_mul' _ _ := rfl

lemma pow_trace_two (X : M) (hd : X.det = 1) :
    (X^2).trace = X.trace^2-2 := by
  simp [Matrix.trace, Matrix.diag, Matrix.det_fin_two, Matrix.mul_apply,
    Fin.sum_univ_two, pow_two] at hd ⊢
  linear_combination -2*hd

lemma ch_two (X : M) (hd : X.det = 1) :
    X^2+1 = X.trace • X := by
  simp [Matrix.det_fin_two] at hd
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two, pow_two] <;>
      first | ring1 | linear_combination -hd

/-- The fourth-power trace equation gives trace two, order dividing three,
or order dividing five. -/
theorem trace_fourth_order (X : M) (hd : X.det = 1)
    (ht : (X^4).trace = X.trace) :
    X.trace = 2 ∨ X^3 = 1 ∨ X^5 = 1 := by
  by_cases hn : X.trace = 2
  · exact Or.inl hn
  have hs : (X^2).det = 1 := by simp [hd]
  rw [show 4 = 2*2 from rfl, pow_mul, pow_trace_two _ hs, pow_trace_two _ hd] at ht
  have h : (X.trace-2)*((X.trace+1)*(X.trace^2+X.trace-1))=0 := by
    linear_combination ht
  have hch := ch_two X hd
  have combine (t : ℚ) (Y : M) : t • Y + Y = (t+1) • Y := by
    rw [add_smul, one_smul]
  rcases mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hn)) with h₃ | h₅
  · have hc : X^2+X+1=0 := by
      rw [add_right_comm, hch, combine, h₃, zero_smul]
    exact Or.inr (Or.inl (calc
      X^3 = (X^2+X+1)*(X-1)+1 := by noncomm_ring
      _ = 1 := by rw [hc, zero_mul, zero_add]))
  · have hc : X^4+X^3+X^2+X+1=0 := by
      calc
        _ = ((X^2)^2+1)+(X^2+1)*X+X^2 := by noncomm_ring
        _ = (X.trace^2+X.trace-1) • (X^2) := by
          rw [ch_two _ hs, pow_trace_two _ hd, hch, smul_mul_assoc, ← pow_two,
            ← add_smul, combine]
          congr 1
          ring
        _ = 0 := by rw [h₅, zero_smul]
    exact Or.inr (Or.inr (calc
      X^5 = (X^4+X^3+X^2+X+1)*(X-1)+1 := by noncomm_ring
      _ = 1 := by rw [hc, zero_mul, zero_add]))

lemma trace_conj (a x : S) : (mat (a*x*a⁻¹)).trace = (mat x).trace := by
  rw [map_mul, Matrix.trace_mul_comm, ← map_mul,
    show a⁻¹*(a*x)=x by group]

/-- Just three conjugacy equations isolate trace two. -/
theorem trace_two_of_power_equations (x a b c : S)
    (h4 : a*x=x^4*a) (h9 : b*x=x^9*b) (h25 : c*x=x^25*c) :
    x.val.trace=2 := by
  have hconj : a*x*a⁻¹=x^4 := by
    rw [h4, mul_assoc, mul_inv_cancel, mul_one]
  have ht : (mat x^4).trace=(mat x).trace := by
    rw [← map_pow, ← hconj, trace_conj]
  rcases trace_fourth_order (mat x) x.property ht with ht | h3 | h5
  · exact ht
  · have hx : x^3=1 := by
      apply Subtype.ext
      change mat (x^3)=mat 1
      simpa only [map_pow,map_one] using h3
    have hx9 : x^9=1 := by
      rw [show 9=3*3 from rfl,pow_mul,hx,one_pow]
    rw [hx9,one_mul] at h9
    have e := congrArg (fun g : S => b⁻¹*g) h9
    have hx1 : x=1 := by simpa [← mul_assoc] using e
    rw [hx1]
    norm_num [Matrix.trace,Matrix.diag,Fin.sum_univ_two]
  · have hx : x^5=1 := by
      apply Subtype.ext
      change mat (x^5)=mat 1
      simpa only [map_pow,map_one] using h5
    have hx25 : x^25=1 := by
      rw [show 25=5*5 from rfl,pow_mul,hx,one_pow]
    rw [hx25,one_mul] at h25
    have e := congrArg (fun g : S => c⁻¹*g) h25
    have hx1 : x=1 := by simpa [← mul_assoc] using e
    rw [hx1]
    norm_num [Matrix.trace,Matrix.diag,Fin.sum_univ_two]

def U (t : ℚ) : S := ⟨!![1,t;0,1],by simp [Matrix.det_fin_two]⟩
def L (t : ℚ) : S := ⟨!![1,0;t,1],by simp [Matrix.det_fin_two]⟩
def D (a : ℚ) (ha : a ≠ 0) : S :=
  ⟨!![a,0;0,a⁻¹],by simp [Matrix.det_fin_two,ha]⟩
def J : S := ⟨!![0,-1;1,0],by norm_num [Matrix.det_fin_two]⟩

lemma coord (a b : S) (i j : Fin 2) :
    (a*b) i j=a i 0*b 0 j+a i 1*b 1 j := by
  change ((a.val*b.val) i j)=_
  simp only [Matrix.mul_apply,Fin.sum_univ_two]

lemma determinant (g : S) :
    g 0 0*g 1 1-g 0 1*g 1 0=1 := by
  simpa only [Matrix.det_fin_two] using g.property

lemma U_add (s t : ℚ) : U (s+t)=U s*U t := by
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp only [Matrix.SpecialLinearGroup.coe_mul,Matrix.mul_apply,Fin.sum_univ_two] <;>
    simp [U,add_comm]

lemma U_zero : U 0=1 := by
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j <;> simp [U]

lemma U_inv (t : ℚ) : U (-t)=(U t)⁻¹ := by
  apply eq_inv_of_mul_eq_one_left
  rw [← U_add,neg_add_cancel,U_zero]

lemma U_pow (t : ℚ) (n : ℕ) : U t ^ n = U ((n : ℚ)*t) := by
  induction n with
  | zero => simp [U_zero]
  | succ n ih => rw [pow_succ,ih,← U_add,Nat.cast_succ,add_mul,one_mul]

lemma L_add (s t : ℚ) : L (s+t)=L s*L t := by
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp only [Matrix.SpecialLinearGroup.coe_mul,Matrix.mul_apply,Fin.sum_univ_two] <;>
    simp [L,add_comm]

lemma L_zero : L 0=1 := by
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j <;> simp [L]

lemma diag_mul_upper (a : ℚ) (ha : a ≠ 0) (t : ℚ) :
    D a ha*U t=U (a^2*t)*D a ha := by
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp only [Matrix.SpecialLinearGroup.coe_mul,Matrix.mul_apply,Fin.sum_univ_two] <;>
    simp [D,U,ha,pow_two] <;> field_simp <;> ring

lemma diag_conj_upper (a : ℚ) (ha : a ≠ 0) (t : ℚ) :
    D a ha*U t*(D a ha)⁻¹=U (a^2*t) := by
  rw [diag_mul_upper,mul_assoc,mul_inv_cancel,mul_one]

lemma lower_conj (t : ℚ) : J*U (-t)*J⁻¹=L t := by
  have h : J*U (-t)=L t*J := by
    apply Subtype.ext
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp only [Matrix.SpecialLinearGroup.coe_mul,Matrix.mul_apply,Fin.sum_univ_two] <;>
      simp [J,U,L]
  rw [h,mul_assoc,mul_inv_cancel,mul_one]

def Isolation (x a b c : S) : Prop :=
  a*x=x^4*a ∧ b*x=x^9*b ∧ c*x=x^25*c

theorem upper_isolation (t : ℚ) : ∃ a b c : S, Isolation (U t) a b c := by
  refine ⟨D 2 (by norm_num),D 3 (by norm_num),D 5 (by norm_num),?_,?_,?_⟩
  · simpa [U_pow,show (2 : ℚ)^2=4 by norm_num] using
      diag_mul_upper 2 (by norm_num) t
  · simpa [U_pow,show (3 : ℚ)^2=9 by norm_num] using
      diag_mul_upper 3 (by norm_num) t
  · simpa [U_pow,show (5 : ℚ)^2=25 by norm_num] using
      diag_mul_upper 5 (by norm_num) t

/-- A finite product of conjugates of x and its inverse. The Boolean
sequence fixes the word; only the conjugators are variables. -/
def word (x : S) : List (S × Bool) → S
  | [] => 1
  | p::w => p.1*(if p.2 then x else x⁻¹)*p.1⁻¹*word x w

lemma word_append (x : S) (u v : List (S × Bool)) :
    word x (u++v)=word x u*word x v := by
  induction u with
  | nil => simp [word]
  | cons p u ih => simp [word,ih,mul_assoc]

lemma word_conj (x g : S) (w : List (S × Bool)) :
    word x (w.map fun p => (g*p.1,p.2))=g*word x w*g⁻¹ := by
  induction w with
  | nil => simp [word]
  | cons p w ih =>
    simp only [List.map_cons,word,ih]
    group

lemma word_one (w : List (S × Bool)) : word 1 w=1 := by
  induction w with
  | nil => rfl
  | cons p w ih => simp [word,ih]

def Generated (g : S) : Prop := ∃ w : List (S × Bool), g=word (U 1) w

lemma generated_mul {g h : S} (hg : Generated g) (hh : Generated h) :
    Generated (g*h) := by
  obtain ⟨u,hu⟩ := hg
  obtain ⟨v,hv⟩ := hh
  exact ⟨u++v,by rw [word_append,← hu,← hv]⟩

lemma square_diff (t : ℚ) :
    ∃ a b : ℚ, a ≠ 0 ∧ b ≠ 0 ∧ a^2-b^2=t := by
  by_cases h1 : t=1
  · exact ⟨5/4,3/4,by norm_num,by norm_num,by rw [h1]; norm_num⟩
  by_cases h2 : t = -1
  · exact ⟨3/4,5/4,by norm_num,by norm_num,by rw [h2]; norm_num⟩
  refine ⟨(t+1)/2,(t-1)/2,?_,?_,by ring⟩
  · intro h
    apply h2
    linarith
  · intro h
    apply h1
    linarith

lemma generated_U (t : ℚ) : Generated (U t) := by
  obtain ⟨a,b,ha,hb,ht⟩ := square_diff t
  have ea : D a ha*U 1*(D a ha)⁻¹=U (a^2) := by
    simpa using diag_conj_upper a ha 1
  have eb : D b hb*U 1*(D b hb)⁻¹=U (b^2) := by
    simpa using diag_conj_upper b hb 1
  have ei : D b hb*(U 1)⁻¹*(D b hb)⁻¹=U (-(b^2)) := by
    calc
      _ = (D b hb*U 1*(D b hb)⁻¹)⁻¹ := by group
      _ = _ := by rw [eb,U_inv]
  refine ⟨[(D a ha,true),(D b hb,false)],?_⟩
  change U t = (D a ha*U 1*(D a ha)⁻¹)*
    ((D b hb*(U 1)⁻¹*(D b hb)⁻¹)*1)
  rw [ea,ei,mul_one,← U_add,← sub_eq_add_neg,ht]

lemma generated_L (t : ℚ) : Generated (L t) := by
  obtain ⟨w,hw⟩ := generated_U (-t)
  refine ⟨w.map fun p => (J*p.1,p.2),?_⟩
  rw [word_conj,← hw,lower_conj]

lemma same_three (g h : S)
    (ha : g 0 0=h 0 0) (hc : g 1 0=h 1 0) (hd : g 1 1=h 1 1)
    (hne : h 1 0 ≠ 0) : g=h := by
  have e := determinant g
  rw [ha,hc,hd] at e
  have hb : g 0 1=h 0 1 := by
    apply mul_right_cancel₀ hne
    linarith [determinant h]
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j
  · exact ha
  · exact hb
  · exact hc
  · exact hd

lemma three_shear (s c t : ℚ) :
    (U s*L c*U t) 0 0=1+s*c ∧
    (U s*L c*U t) 1 0=c ∧
    (U s*L c*U t) 1 1=1+c*t := by
  simp only [coord]
  simp [U,L,add_comm]

lemma generated_open (g : S) (hc : g 1 0 ≠ 0) : Generated g := by
  let s := (g 0 0-1)/(g 1 0)
  let t := (g 1 1-1)/(g 1 0)
  obtain ⟨ha,hc',hd⟩ := three_shear s (g 1 0) t
  have he : U s*L (g 1 0)*U t=g := by
    apply same_three _ _ _ _ _ hc
    · rw [ha]
      dsimp [s]
      field_simp <;> ring
    · exact hc'
    · rw [hd]
      dsimp [t]
      field_simp <;> ring
  rw [← he]
  exact generated_mul (generated_mul (generated_U s) (generated_L (g 1 0))) (generated_U t)

/-- Every rational determinant-one matrix is a finite product of conjugates
of the unit shear and its inverse. -/
theorem generated_all (g : S) : Generated g := by
  by_cases hc : g 1 0 = 0
  · have ha : g 0 0 ≠ 0 := by
      intro hz
      have e := determinant g
      simp [hc,hz] at e
    have hc' : (L 1*g) 1 0 ≠ 0 := by
      rw [coord]
      simpa [L,hc] using ha
    have hg := generated_mul (generated_L (-1)) (generated_open (L 1*g) hc')
    have e : L (-1)*(L 1*g)=g := by
      rw [← mul_assoc,← L_add,neg_add_cancel,L_zero,one_mul]
    rwa [e] at hg
  · exact generated_open g hc

/-- A specific finite-equation transfer principle, for the isolation
system and a fixed Boolean conjugate-word pattern. It is an additional
hypothesis, weaker than transfer of all finite group-equation systems. -/
def IsolationTransfer (H : Subgroup S) : Prop :=
  ∀ h ∈ H, ∀ signs : List Bool,
    (∃ (x a b c : S) (w : List (S × Bool)),
      w.map Prod.snd=signs ∧ Isolation x a b c ∧ h=word x w) →
    ∃ x ∈ H, ∃ a ∈ H, ∃ b ∈ H, ∃ c ∈ H, ∃ w : List (S × Bool),
      (∀ p ∈ w, p.1 ∈ H) ∧ w.map Prod.snd=signs ∧ Isolation x a b c ∧ h=word x w

/-- Even equation transfer without inequations suffices: the fixed
nonidentity parameter h forces the isolated matrix to be nonidentity. -/
theorem nontrivial_trace_two_of_transfer (H : Subgroup S)
    (htransfer : IsolationTransfer H) (h : S) (hh : h ∈ H) (hne : h ≠ 1) :
    ∃ x ∈ H, x ≠ 1 ∧ x.val.trace=2 := by
  obtain ⟨w,hw⟩ := generated_all h
  obtain ⟨a,b,c,his⟩ := upper_isolation 1
  obtain ⟨x,hx,a',ha,b',hb,c',hc,w',hm,hs,his',hw'⟩ :=
    htransfer h hh (w.map Prod.snd) ⟨U 1,a,b,c,w,rfl,his,hw⟩
  refine ⟨x,hx,?_,trace_two_of_power_equations x a' b' c' his'.1 his'.2.1 his'.2.2⟩
  intro e
  rw [e,word_one] at hw'
  exact hne hw'

#print axioms trace_two_of_power_equations
#print axioms upper_isolation
#print axioms generated_all
#print axioms nontrivial_trace_two_of_transfer

end Springer.EquationIsolation
