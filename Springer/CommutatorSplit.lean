import Mathlib

/-!
# Trace-two commutators and rational simultaneous eigenlines

A noncommuting rational pair in SL₂ whose commutator has trace two
must preserve one common rational line. This is a restriction on possible
unipotent commutators, not the Springer quotient theorem.
-/

namespace Springer.CommutatorSplit
open Matrix

abbrev S := Matrix.SpecialLinearGroup (Fin 2) ℚ
abbrev M := Matrix (Fin 2) (Fin 2) ℚ
abbrev V := Fin 2 → ℚ

def comm (A B : S) : S := A*B*A⁻¹*B⁻¹

def gap (A B : S) : M := A.val*B.val-B.val*A.val

def HasRationalEigenline (A : S) : Prop :=
  ∃ v : V, v ≠ 0 ∧ ∃ a : ℚ, A.val *ᵥ v = a • v

lemma determinant (g : S) :
    g 0 0*g 1 1-g 0 1*g 1 0=1 := by
  simpa only [Matrix.det_fin_two] using g.property

lemma det_sub_identity (g : S) :
    (g.val-1).det=2-g.val.trace := by
  simp [Matrix.det_fin_two,Matrix.trace,Matrix.diag,Fin.sum_univ_two]
  linear_combination determinant g

lemma ch_two (X : M) (hd : X.det=1) :
    X^2+1=X.trace • X := by
  simp [Matrix.det_fin_two] at hd
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.trace,Matrix.diag,Matrix.mul_apply,Fin.sum_univ_two,pow_two] <;>
      first | ring1 | linear_combination -hd

theorem comm_sub_identity (A B : S) :
    (comm A B).val-1=gap A B*(A⁻¹).val*(B⁻¹).val := by
  have h : B.val*A.val*(A⁻¹).val*(B⁻¹).val=1 := by
    rw [← Matrix.SpecialLinearGroup.coe_mul,← Matrix.SpecialLinearGroup.coe_mul,
      ← Matrix.SpecialLinearGroup.coe_mul]
    have e : B*A*A⁻¹*B⁻¹=1 := by group
    rw [e]
    rfl
  simp only [comm,gap,Matrix.SpecialLinearGroup.coe_mul]
  rw [← h]
  noncomm_ring

theorem det_commutator_gap (A B : S) :
    (gap A B).det=2-(comm A B).val.trace := by
  rw [← det_sub_identity (comm A B),comm_sub_identity,Matrix.det_mul,
    Matrix.det_mul,(A⁻¹).property,(B⁻¹).property,mul_one,mul_one]

/-- The gap anticommutes with the traceless part of either factor. -/
theorem anticommutator_left (A B : S) :
    A.val*gap A B+gap A B*A.val=A.val.trace • gap A B := by
  unfold gap
  calc
    _ = (A.val^2+1)*B.val-B.val*(A.val^2+1) := by noncomm_ring
    _ = _ := by rw [ch_two A.val A.property,smul_mul_assoc,mul_smul_comm,
      ← smul_sub]

theorem anticommutator_right (A B : S) :
    B.val*gap A B+gap A B*B.val=B.val.trace • gap A B := by
  unfold gap
  calc
    _ = A.val*(B.val^2+1)-(B.val^2+1)*A.val := by noncomm_ring
    _ = _ := by rw [ch_two B.val B.property,smul_mul_assoc,mul_smul_comm,
      ← smul_sub]

/-- An explicit nonzero rational kernel vector for a nonzero singular
two-by-two matrix. -/
lemma nonzero_kernel (X : M) (hx : X ≠ 0) (hd : X.det=0) :
    ∃ v : V, v ≠ 0 ∧ X *ᵥ v=0 := by
  have hd' : X 0 0*X 1 1-X 0 1*X 1 0=0 := by
    simpa only [Matrix.det_fin_two] using hd
  by_cases hrow : X 0 0=0 ∧ X 0 1=0
  · let v : V := ![-X 1 1,X 1 0]
    have hv : v ≠ 0 := by
      intro h
      have h0 : X 1 1=0 := by simpa [v] using congrFun h 0
      have h1 : X 1 0=0 := by simpa [v] using congrFun h 1
      apply hx
      ext i j
      fin_cases i <;> fin_cases j
      · exact hrow.1
      · exact hrow.2
      · exact h1
      · exact h0
    refine ⟨v,hv,?_⟩
    funext i
    fin_cases i
    · change (X *ᵥ v) 0=0
      simp [Matrix.mulVec,dotProduct,Fin.sum_univ_two,v,hrow.1,hrow.2]
    · change (X *ᵥ v) 1=0
      simp [Matrix.mulVec,dotProduct,Fin.sum_univ_two,v] <;> ring
  · let v : V := ![-X 0 1,X 0 0]
    have hv : v ≠ 0 := by
      intro h
      apply hrow
      exact ⟨by simpa [v] using congrFun h 1,by simpa [v] using congrFun h 0⟩
    refine ⟨v,hv,?_⟩
    funext i
    fin_cases i
    · change (X *ᵥ v) 0=0
      simp [Matrix.mulVec,dotProduct,Fin.sum_univ_two,v] <;> ring
    · change (X *ᵥ v) 1=0
      simp [Matrix.mulVec,dotProduct,Fin.sum_univ_two,v]
      linear_combination hd'

/-- Any two vectors in the kernel of a nonzero matrix in dimension two
are dependent, provided the first is nonzero. -/
lemma kernel_multiple (X : M) (hx : X ≠ 0) {v w : V}
    (hv : v ≠ 0) (hvker : X *ᵥ v=0) (hwker : X *ᵥ w=0) :
    ∃ q : ℚ, w=q • v := by
  have hentry : ∃ i j, X i j ≠ 0 := by
    by_contra! h
    apply hx
    ext i j
    exact h i j
  obtain ⟨i,j,hij⟩ := hentry
  have ev := congrFun hvker i
  have ew := congrFun hwker i
  simp only [Matrix.mulVec,dotProduct,Fin.sum_univ_two,Pi.zero_apply] at ev ew
  have hwedge : v 0*w 1-v 1*w 0=0 := by
    fin_cases j
    · change X i 0 ≠ 0 at hij
      have h : X i 0*(v 0*w 1-v 1*w 0)=0 := by
        linear_combination w 1*ev-v 1*ew
      exact (mul_eq_zero.mp h).resolve_left hij
    · change X i 1 ≠ 0 at hij
      have h : X i 1*(v 0*w 1-v 1*w 0)=0 := by
        linear_combination v 0*ew-w 0*ev
      exact (mul_eq_zero.mp h).resolve_left hij
  by_cases h0 : v 0=0
  · have h1 : v 1 ≠ 0 := by
      intro hz
      apply hv
      funext i
      fin_cases i
      · exact h0
      · exact hz
    have hw0 : w 0=0 := by
      have e : v 1*w 0=0 := by rw [h0] at hwedge; linarith
      exact (mul_eq_zero.mp e).resolve_left h1
    refine ⟨w 1/v 1,?_⟩
    funext i
    fin_cases i
    · change w 0=(w 1/v 1)*v 0
      simp [h0,hw0]
    · change w 1=(w 1/v 1)*v 1
      field_simp
  · refine ⟨w 0/v 0,?_⟩
    funext i
    fin_cases i
    · change w 0=(w 0/v 0)*v 0
      field_simp
    · change w 1=(w 0/v 0)*v 1
      field_simp
      linear_combination hwedge

lemma det_zero_of_kernel (X : M) {v : V} (hv : v ≠ 0)
    (hker : X *ᵥ v=0) : X.det=0 := by
  have e0 := congrFun hker 0
  have e1 := congrFun hker 1
  simp only [Matrix.mulVec,dotProduct,Fin.sum_univ_two,Pi.zero_apply] at e0 e1
  have h0 : (X 0 0*X 1 1-X 0 1*X 1 0)*v 0=0 := by
    linear_combination X 1 1*e0-X 0 1*e1
  have h1 : (X 0 0*X 1 1-X 0 1*X 1 0)*v 1=0 := by
    linear_combination X 0 0*e1-X 1 0*e0
  rw [Matrix.det_fin_two]
  by_cases hz : v 0=0
  · have hv1 : v 1 ≠ 0 := by
      intro hz1
      apply hv
      funext i
      fin_cases i
      · exact hz
      · exact hz1
    exact (mul_eq_zero.mp h1).resolve_right hv1
  · exact (mul_eq_zero.mp h0).resolve_right hz

lemma kernel_preserved (X A : M) (a : ℚ)
    (hanti : A*X+X*A=a • X) (v : V) (hv : X *ᵥ v=0) :
    X *ᵥ (A *ᵥ v)=0 := by
  have e := congrArg (fun Y : M => Y *ᵥ v) hanti
  simpa only [Matrix.add_mulVec,← Matrix.mulVec_mulVec,Matrix.smul_mulVec,
    hv,Matrix.mulVec_zero,smul_zero,zero_add] using e

/-- Noncommuting trace-two commutator factors preserve the same rational
line, not merely a complex eigenline. -/
theorem common_rational_eigenline (A B : S)
    (ht : (comm A B).val.trace=2) (hne : comm A B ≠ 1) :
    ∃ v : V, v ≠ 0 ∧ ∃ a b : ℚ, A.val *ᵥ v=a • v ∧ B.val *ᵥ v=b • v := by
  have hx : gap A B ≠ 0 := by
    intro hz
    apply hne
    apply Subtype.ext
    have e := comm_sub_identity A B
    rw [hz,zero_mul,zero_mul] at e
    exact sub_eq_zero.mp e
  have hd : (gap A B).det=0 := by
    rw [det_commutator_gap,ht,sub_self]
  obtain ⟨v,hv,hker⟩ := nonzero_kernel _ hx hd
  have ha := kernel_preserved _ A.val _ (anticommutator_left A B) v hker
  have hb := kernel_preserved _ B.val _ (anticommutator_right A B) v hker
  obtain ⟨a,ha'⟩ := kernel_multiple _ hx hv hker ha
  obtain ⟨b,hb'⟩ := kernel_multiple _ hx hv hker hb
  exact ⟨v,hv,a,b,ha',hb'⟩

/-- A common rational line conversely forces trace two. -/
theorem trace_two_of_common_eigenline (A B : S) (v : V) (hv : v ≠ 0)
    (a b : ℚ) (ha : A.val *ᵥ v=a • v) (hb : B.val *ᵥ v=b • v) :
    (comm A B).val.trace=2 := by
  have eA : A.val *ᵥ (B.val *ᵥ v)=(b*a) • v := by
    rw [hb,Matrix.mulVec_smul,ha,smul_smul]
  have eB : B.val *ᵥ (A.val *ᵥ v)=(a*b) • v := by
    rw [ha,Matrix.mulVec_smul,hb,smul_smul]
  have hker : gap A B *ᵥ v=0 := by
    unfold gap
    rw [Matrix.sub_mulVec,← Matrix.mulVec_mulVec,← Matrix.mulVec_mulVec,
      eA,eB,mul_comm b a,sub_self]
  have hd := det_zero_of_kernel _ hv hker
  rw [det_commutator_gap] at hd
  linarith

/-- A rational eigenline makes the discriminant of the characteristic
polynomial a rational square. -/
theorem discriminant_square_of_eigenline (A : S)
    (h : HasRationalEigenline A) :
    ∃ q : ℚ, q^2=A.val.trace^2-4 := by
  obtain ⟨v,hv,a,ha⟩ := h
  let X : M := A.val-a • (1 : M)
  have hk : X *ᵥ v=0 := by
    simp [X,Matrix.sub_mulVec,Matrix.smul_mulVec,Matrix.one_mulVec,ha]
  have hd := det_zero_of_kernel X hv hk
  have hp : a^2-A.val.trace*a+1=0 := by
    dsimp [X] at hd
    simp [Matrix.det_fin_two,Matrix.trace,Matrix.diag,Fin.sum_univ_two] at hd ⊢
    linear_combination hd-determinant A
  exact ⟨A.val.trace-2*a, by linear_combination 4*hp⟩

/-- A nonsplit rational factor cannot participate in a nonidentity
trace-two commutator. -/
theorem commute_of_trace_two_of_nonsplit (A B : S)
    (hA : ¬ HasRationalEigenline A) (ht : (comm A B).val.trace=2) :
    A*B=B*A := by
  have hcomm : comm A B=1 := by
    by_contra hne
    obtain ⟨v,hv,a,b,ha,hb⟩ := common_rational_eigenline A B ht hne
    exact hA ⟨v,hv,a,ha⟩
  have e := congrArg (fun g : S => g*B*A) hcomm
  simpa [comm,mul_assoc] using e

theorem commute_of_trace_two_of_discriminant_nonsquare (A B : S)
    (hA : ¬ ∃ q : ℚ, q^2=A.val.trace^2-4)
    (ht : (comm A B).val.trace=2) : A*B=B*A := by
  apply commute_of_trace_two_of_nonsplit A B _ ht
  intro he
  exact hA (discriminant_square_of_eigenline A he)

#print axioms det_commutator_gap
#print axioms common_rational_eigenline
#print axioms trace_two_of_common_eigenline
#print axioms discriminant_square_of_eigenline
#print axioms commute_of_trace_two_of_discriminant_nonsquare

end Springer.CommutatorSplit
