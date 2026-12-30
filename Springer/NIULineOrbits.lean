import Springer.CommutatorSplit
import Springer.NIURankMetric

/-! Equal stabilizers of the two rational eigenlines of a noncentral
element in a unipotent-free subgroup. The pairwise orbit relation gives
the canonical equivariant bijection of its two rational line orbits. -/

namespace Springer.NIULineOrbits
open Matrix

abbrev S := Matrix.SpecialLinearGroup (Fin 2) ℚ
abbrev M := Matrix (Fin 2) (Fin 2) ℚ
abbrev V := Fin 2 → ℚ

def NoUnipotents (H : Subgroup S) : Prop :=
  ∀ g ∈ H, g.val.trace=2 → g=1

lemma action_ne_zero (g : S) {v : V} (hv : v ≠ 0) :
    g.val *ᵥ v ≠ 0 := by
  intro hz
  have e := congrArg (fun w : V => (g⁻¹).val *ᵥ w) hz
  rw [Matrix.mulVec_mulVec,← Matrix.SpecialLinearGroup.coe_mul,inv_mul_cancel] at e
  change (1 : M) *ᵥ v = (g⁻¹).val *ᵥ (0 : V) at e
  rw [Matrix.one_mulVec,Matrix.mulVec_zero] at e
  exact hv e

lemma eigenvalue_ne_zero (g : S) {v : V} (hv : v ≠ 0) {a : ℚ}
    (he : g.val *ᵥ v=a • v) : a ≠ 0 := by
  intro hz
  apply action_ne_zero g hv
  rw [he,hz,zero_smul]

lemma scalar_eq_of_smul_eq {v : V} (hv : v ≠ 0) {a b : ℚ}
    (h : a • v=b • v) : a=b := by
  obtain ⟨i,hi⟩ := Function.ne_iff.mp hv
  have e := congrFun h i
  change a*v i=b*v i at e
  exact mul_right_cancel₀ hi e

def lineStabilizer (v : V) : Subgroup S where
  carrier := {g | ∃ a : ℚ, a ≠ 0 ∧ g.val *ᵥ v=a • v}
  one_mem' := by
    refine ⟨1,one_ne_zero,?_⟩
    change (1 : M) *ᵥ v=1 • v
    simp
  mul_mem' := by
    rintro g h ⟨a,ha,hea⟩ ⟨b,hb,heb⟩
    refine ⟨b*a,mul_ne_zero hb ha,?_⟩
    rw [Matrix.SpecialLinearGroup.coe_mul,← Matrix.mulVec_mulVec,
      heb,Matrix.mulVec_smul,hea,smul_smul]
  inv_mem' := by
    rintro g ⟨a,ha,hea⟩
    refine ⟨a⁻¹,inv_ne_zero ha,?_⟩
    have e := congrArg (fun w : V => (g⁻¹).val *ᵥ w) hea
    rw [Matrix.mulVec_mulVec,← Matrix.SpecialLinearGroup.coe_mul,inv_mul_cancel] at e
    change (1 : M) *ᵥ v = (g⁻¹).val *ᵥ (a • v) at e
    rw [Matrix.one_mulVec,Matrix.mulVec_smul] at e
    have e' := congrArg (fun w : V => a⁻¹ • w) e
    rw [smul_smul,inv_mul_cancel₀ ha,one_smul] at e'
    exact e'.symm

/-- An H-element stabilizing one eigenline of A commutes with A, hence
stabilizes its other eigenline whenever their eigenvalues differ. -/
theorem stabilizes_other (H : Subgroup S) (hNIU : NoUnipotents H)
    (A : S) (hAH : A ∈ H) {v w : V} (hv : v ≠ 0) (hw : w ≠ 0)
    {a b : ℚ} (hav : A.val *ᵥ v=a • v) (haw : A.val *ᵥ w=b • w) (hne : a ≠ b)
    (g : S) (hgH : g ∈ H) (hgv : g ∈ lineStabilizer v) :
    g ∈ lineStabilizer w := by
  change ∃ c : ℚ, c ≠ 0 ∧ g.val *ᵥ v=c • v at hgv
  obtain ⟨c,_,hgv⟩ := hgv
  have ht := CommutatorSplit.trace_two_of_common_eigenline A g v hv a c hav hgv
  have hm : CommutatorSplit.comm A g ∈ H :=
    H.mul_mem (H.mul_mem (H.mul_mem hAH hgH) (H.inv_mem hAH)) (H.inv_mem hgH)
  have he := hNIU _ hm ht
  have e := congrArg (fun z : S => z*g*A) he
  have hAg : A*g=g*A := by simpa [CommutatorSplit.comm,mul_assoc] using e
  let X : M := A.val-b • (1 : M)
  have hx : X ≠ 0 := by
    intro hz
    have e : A.val=b • (1 : M) := sub_eq_zero.mp hz
    have hh : A.val *ᵥ v=b • v := by
      rw [e,Matrix.smul_mulVec,Matrix.one_mulVec]
    exact hne (scalar_eq_of_smul_eq hv (hav.symm.trans hh))
  have hwker : X *ᵥ w=0 := by
    simp [X,Matrix.sub_mulVec,Matrix.smul_mulVec,Matrix.one_mulVec,haw]
  have em : A.val*g.val=g.val*A.val := congrArg (fun z : S => z.val) hAg
  have eg : A.val *ᵥ (g.val *ᵥ w)=b • (g.val *ᵥ w) := by
    rw [Matrix.mulVec_mulVec,em,← Matrix.mulVec_mulVec,haw,Matrix.mulVec_smul]
  have hgker : X *ᵥ (g.val *ᵥ w)=0 := by
    change (A.val-b • (1 : M)) *ᵥ (g.val *ᵥ w)=0
    rw [Matrix.sub_mulVec,Matrix.smul_mulVec,Matrix.one_mulVec,eg,sub_self]
  obtain ⟨q,hq⟩ := CommutatorSplit.kernel_multiple X hx hw hwker hgker
  exact ⟨q,eigenvalue_ne_zero g hw hq,hq⟩

/-- The stabilizers inside H of the two distinct rational eigenlines are
equal. -/
theorem stabilizers_equal (H : Subgroup S) (hNIU : NoUnipotents H)
    (A : S) (hAH : A ∈ H) {v w : V} (hv : v ≠ 0) (hw : w ≠ 0)
    {a b : ℚ} (hav : A.val *ᵥ v=a • v) (haw : A.val *ᵥ w=b • w) (hne : a ≠ b) :
    H ⊓ lineStabilizer v = H ⊓ lineStabilizer w := by
  apply le_antisymm
  · intro g hg
    exact ⟨hg.1,stabilizes_other H hNIU A hAH hv hw hav haw hne g hg.1 hg.2⟩
  · intro g hg
    exact ⟨hg.1,stabilizes_other H hNIU A hAH hw hv haw hav hne.symm g hg.1 hg.2⟩

def SameLine (v w : V) : Prop := ∃ a : ℚ, a ≠ 0 ∧ v=a • w

lemma sameLine_iff_relative_stabilizer (g k : S) (v : V) :
    SameLine (g.val *ᵥ v) (k.val *ᵥ v) ↔ k⁻¹*g ∈ lineStabilizer v := by
  constructor
  · rintro ⟨a,ha,e⟩
    refine ⟨a,ha,?_⟩
    have h := congrArg (fun z : V => (k⁻¹).val *ᵥ z) e
    have h' : (k⁻¹*g).val *ᵥ v = a • ((1 : S).val *ᵥ v) := by
      simpa only [Matrix.mulVec_mulVec,← Matrix.SpecialLinearGroup.coe_mul,
        Matrix.mulVec_smul,inv_mul_cancel] using h
    change (k⁻¹*g).val *ᵥ v = a • ((1 : M) *ᵥ v) at h'
    rwa [Matrix.one_mulVec] at h'
  · rintro ⟨a,ha,e⟩
    refine ⟨a,ha,?_⟩
    have h := congrArg (fun z : V => k.val *ᵥ z) e
    simpa only [Matrix.mulVec_mulVec,← Matrix.SpecialLinearGroup.coe_mul,
      mul_inv_cancel_left,Matrix.mulVec_smul] using h

/-- Exact pairwise relation for the canonical bijection
g·line(v) ↦ g·line(w) of rational line orbits. Since the same g occurs
on both sides, the correspondence is H-equivariant. -/
theorem orbit_relation_equal (H : Subgroup S) (hNIU : NoUnipotents H)
    (A : S) (hAH : A ∈ H) {v w : V} (hv : v ≠ 0) (hw : w ≠ 0)
    {a b : ℚ} (hav : A.val *ᵥ v=a • v) (haw : A.val *ᵥ w=b • w) (hne : a ≠ b)
    (g k : S) (hg : g ∈ H) (hk : k ∈ H) :
    SameLine (g.val *ᵥ v) (k.val *ᵥ v) ↔
      SameLine (g.val *ᵥ w) (k.val *ᵥ w) := by
  rw [sameLine_iff_relative_stabilizer,sameLine_iff_relative_stabilizer]
  have he := stabilizers_equal H hNIU A hAH hv hw hav haw hne
  have hm : k⁻¹*g ∈ H := H.mul_mem (H.inv_mem hk) hg
  constructor
  · intro h
    have h' : k⁻¹*g ∈ H ⊓ lineStabilizer v := ⟨hm,h⟩
    rw [he] at h'
    exact h'.2
  · intro h
    have h' : k⁻¹*g ∈ H ⊓ lineStabilizer w := ⟨hm,h⟩
    rw [← he] at h'
    exact h'.2

lemma eigenvalue_poly (A : S) {v : V} (hv : v ≠ 0) {a : ℚ}
    (ha : A.val *ᵥ v=a • v) : a^2-A.val.trace*a+1=0 := by
  let X : M := A.val-a • (1 : M)
  have hk : X *ᵥ v=0 := by
    simp [X,Matrix.sub_mulVec,Matrix.smul_mulVec,Matrix.one_mulVec,ha]
  have hd := CommutatorSplit.det_zero_of_kernel X hv hk
  dsimp [X] at hd
  simp [Matrix.det_fin_two,Matrix.trace,Matrix.diag,Fin.sum_univ_two] at hd ⊢
  linear_combination hd-CommutatorSplit.determinant A

lemma pow_trace_two (X : M) (hd : X.det=1) :
    (X^2).trace=X.trace^2-2 := by
  simp [Matrix.trace,Matrix.diag,Matrix.det_fin_two,Matrix.mul_apply,
    Fin.sum_univ_two,pow_two] at hd ⊢
  linear_combination -2*hd

/-- In a NIU subgroup, a noncentral rational matrix with one rational
eigenline has a second rational eigenline of distinct eigenvalue. -/
theorem second_eigenline (H : Subgroup S) (hNIU : NoUnipotents H)
    (A : S) (hAH : A ∈ H) (hA1 : A.val ≠ 1) (hAm : A.val ≠ -1)
    {v : V} (hv : v ≠ 0) {a : ℚ} (hav : A.val *ᵥ v=a • v) :
    ∃ w : V, w ≠ 0 ∧ ∃ b : ℚ, a ≠ b ∧ A.val *ᵥ w=b • w := by
  have hp := eigenvalue_poly A hv hav
  let b := A.val.trace-a
  have hab : a ≠ b := by
    intro he
    have ht : A.val.trace=2*a := by dsimp [b] at he; linarith
    have he' : (a-1)*(a+1)=0 := by
      rw [ht] at hp
      linear_combination -hp
    rcases mul_eq_zero.mp he' with h | h
    · have ha : a=1 := by linarith
      have htr : A.val.trace=2 := by rw [ht,ha,mul_one]
      exact hA1 (congrArg (fun z : S => z.val) (hNIU A hAH htr))
    · have ha : a= -1 := by linarith
      have htr : A.val.trace= -2 := by rw [ht,ha]; norm_num
      have htr2 : (A^2).val.trace=2 := by
        rw [pow_two,Matrix.SpecialLinearGroup.coe_mul,← pow_two,
          pow_trace_two A.val A.property,htr]
        norm_num
      have hA2 : A^2=1 := hNIU _ (H.pow_mem hAH 2) htr2
      have hm : A.val^2=1 := by
        have e := congrArg (fun z : S => z.val) hA2
        simp only [pow_two,Matrix.SpecialLinearGroup.coe_mul] at e
        change A.val*A.val=(1 : M) at e
        simpa only [pow_two] using e
      have hch := CommutatorSplit.ch_two A.val A.property
      rw [hm,htr] at hch
      apply hAm
      ext i j
      have e := congrFun (congrFun hch i) j
      simp only [Matrix.add_apply,Matrix.smul_apply,smul_eq_mul,Matrix.neg_apply] at e ⊢
      linarith
  have hpb : b^2-A.val.trace*b+1=0 := by
    dsimp [b]
    linear_combination hp
  let X : M := A.val-b • (1 : M)
  have hd : X.det=0 := by
    dsimp [X]
    simp [Matrix.det_fin_two,Matrix.trace,Matrix.diag,Fin.sum_univ_two] at hpb ⊢
    linear_combination hpb+CommutatorSplit.determinant A
  have hx : X ≠ 0 := by
    intro hz
    have e : A.val=b • (1 : M) := sub_eq_zero.mp hz
    have ew : A.val *ᵥ v=b • v := by
      rw [e,Matrix.smul_mulVec,Matrix.one_mulVec]
    exact hab (scalar_eq_of_smul_eq hv (hav.symm.trans ew))
  obtain ⟨w,hw,hker⟩ := CommutatorSplit.nonzero_kernel X hx hd
  change (A.val-b • (1 : M)) *ᵥ w=0 at hker
  rw [Matrix.sub_mulVec,Matrix.smul_mulVec,Matrix.one_mulVec] at hker
  exact ⟨w,hw,b,hab,sub_eq_zero.mp hker⟩

#print axioms stabilizers_equal
#print axioms orbit_relation_equal
#print axioms second_eigenline

end Springer.NIULineOrbits
