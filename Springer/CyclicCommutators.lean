import Mathlib

/-!
# One-sided overlapping commutator chains

Exact trace recurrence, its factorization, powered scalar calculation, and
the abstract depth descent used in the rational commutator-chain argument.
The direct rational chain theorem is proved via 2-adic valuation descent and a polynomial commutation argument.
-/

namespace Springer.CyclicCommutators

section Polynomial
variable {R : Type*} [CommRing R]

/-- Fricke's expression is unchanged by the two possible adjacent
product traces. -/
theorem fricke_eliminate (u v w z : R)
    (hz : z = u^2 + v^2 + w^2 - u*v*w - 2)
    (hw : w = v ∨ w = v*(u-1)) :
    z = u^2 + (2-u)*v^2 - 2 := by
  rcases hw with hw | hw
  · rw [hw] at hz
    linear_combination hz
  · rw [hw] at hz
    linear_combination hz

theorem fricke_flip (u v w : R) :
    u^2 + v^2 + (u*v-w)^2 - u*v*(u*v-w) - 2 =
      u^2 + v^2 + w^2 - u*v*w - 2 := by ring

theorem excess_recurrence (x : ℕ → R)
    (h : ∀ i, x i = x (i+1)^2 + (2-x (i+1))*x (i+2)^2 - 2)
    (i : ℕ) :
    x i - 2 =
      (x (i+1)-2)*((x (i+1)-2)-(x (i+2)-2)^2-4*(x (i+2)-2)) := by
  linear_combination h i

/-- The overlapping trace recurrence factors using its next instance. -/
theorem factored_recurrence (y : ℕ → R)
    (h : ∀ i, y i = y (i+1)*(y (i+1)-y (i+2)^2-4*y (i+2)))
    (i : ℕ) :
    y i = -y (i+1)*y (i+2)*(y (i+3)+2)^2 := by
  have hn : y (i+1) = y (i+2)*(y (i+2)-y (i+3)^2-4*y (i+3)) := by
    simpa [Nat.add_assoc] using h (i+1)
  linear_combination h i + y (i+1)*hn

/-- Powered-commutator scalar elimination, assuming the two Chebyshev
identities. The alternatives are the two product traces. -/
theorem powered_fricke (d u x v t w z : R)
    (hx : x^2-4 = (d+2)*u)
    (ht : t^2-x*t+1 = -u)
    (hz : z = x^2+v^2+w^2-x*v*w-2)
    (hw : w = v*t ∨ w = v*(x-t)) :
    z-2 = u*(d+2-v^2) := by
  rcases hw with hw | hw <;> rw [hw] at hz <;>
    linear_combination hz + hx + v^2*ht

/-- Factorization in the arbitrary output-powered chain. -/
theorem powered_factored (d x u y : ℕ → R)
    (hy : ∀ i, y i = d i-2)
    (hx : ∀ i, x i^2-4 = (d i+2)*u i)
    (h : ∀ i, y i = u (i+1)*(d (i+1)+2-x (i+2)^2))
    (i : ℕ) :
    y i = -u (i+1)*u (i+2)*x (i+3)^2 := by
  have hn : y (i+1) = u (i+2)*(d (i+2)+2-x (i+3)^2) := by
    simpa [Nat.add_assoc] using h (i+1)
  linear_combination h i + u (i+1)*(hn - hy (i+1) - hx (i+2))

end Polynomial

section AbstractTrace
variable {G : Type*} [Group G] {R : Type*} [CommRing R]

def comm (a b : G) : G := a*b*a⁻¹*b⁻¹

structure TraceLaw (t : G → R) : Prop where
  one : t 1 = 2
  cyclic : ∀ x y, t (x*y) = t (y*x)
  skein : ∀ x y, t (x*y) + t (x⁻¹*y) = t x*t y

namespace TraceLaw
variable {t : G → R} (ht : TraceLaw t)
include ht

lemma inv (x : G) : t x⁻¹ = t x := by
  have e := ht.skein x 1
  rw [mul_one, mul_one, ht.one] at e
  linear_combination e

lemma conj (x y : G) : t (x*y*x⁻¹) = t y := by
  rw [ht.cyclic, inv_mul_cancel_left]

lemma fricke (x y : G) :
    t (comm x y) = t x^2+t y^2+t (x*y)^2-t x*t y*t (x*y)-2 := by
  unfold comm
  have e := ht.skein (x*y) (y*x)
  rw [ht.cyclic (x*y) (y*x), ← ht.inv ((x*y)⁻¹ * (y*x)),
      _root_.mul_inv_rev, inv_inv, ht.cyclic ((y*x)⁻¹), _root_.mul_inv_rev, ← mul_assoc (x*y),
      ht.cyclic y x] at e
  have h₁ := ht.skein y (x*(x*y))
  rw [← ht.cyclic (x*(x*y)) y⁻¹, mul_assoc x (x*y), mul_inv_cancel_right,
      ← mul_assoc y x (x*y)] at h₁
  have h₂ := ht.skein x (x*y)
  rw [inv_mul_cancel_left] at h₂
  have h₃ := ht.skein x x
  rw [inv_mul_cancel, ht.one] at h₃
  linear_combination e - h₁ + h₃ - t y * h₂

/-- With the convention [x,y]=xyx⁻¹y⁻¹, multiplying by the right
factor has its original trace. -/
lemma comm_right (x y : G) : t (comm x y * y) = t y := by
  rw [show comm x y * y = x*y*x⁻¹ by unfold comm; group, ht.conj]

/-- Multiplying by the left factor has trace tr(x)(tr([x,y])-1). -/
lemma comm_left (x y : G) :
    t (comm x y * x) = t x*(t (comm x y)-1) := by
  have e := ht.skein x (comm x y)
  rw [ht.cyclic x (comm x y)] at e
  have q : t (x⁻¹*comm x y) = t x := by
    rw [show x⁻¹*comm x y = y*x⁻¹*y⁻¹ by unfold comm; group,
      ht.conj, ht.inv]
  rw [q] at e
  linear_combination e

lemma comm_flip_left (x y : G) :
    t (comm x⁻¹ y) = t (comm x y) := by
  have hp : t (x⁻¹*y)=t x*t y-t (x*y) := by
    linear_combination ht.skein x y
  rw [ht.fricke, ht.fricke, ht.inv, hp]
  ring

lemma comm_swap (x y : G) : t (comm y x) = t (comm x y) := by
  rw [ht.fricke, ht.fricke, ht.cyclic y x]
  ring

/-- The direct overlapping chain forces the stated trace recurrence. -/
theorem chain_trace (A : ℕ → G)
    (hA : ∀ i, A i = comm (A (i+1)) (A (i+2))) (i : ℕ) :
    t (A i) = t (A (i+1))^2 +
      (2-t (A (i+1)))*t (A (i+2))^2 - 2 := by
  have hh : A (i+1) = comm (A (i+2)) (A (i+3)) := by
    simpa [Nat.add_assoc] using hA (i+1)
  have hp : t (A (i+1)*A (i+2)) =
      t (A (i+2))*(t (A (i+1))-1) := by
    rw [hh]
    exact ht.comm_left _ _
  have e := ht.fricke (A (i+1)) (A (i+2))
  rw [← hA i, hp] at e
  linear_combination e

/-- The factorized excess-trace recurrence of a direct chain. -/
theorem chain_factored (A : ℕ → G)
    (hA : ∀ i, A i = comm (A (i+1)) (A (i+2))) (i : ℕ) :
    t (A i)-2 = -(t (A (i+1))-2)*(t (A (i+2))-2)*t (A (i+3))^2 := by
  have he := factored_recurrence (fun j => t (A j)-2)
    (excess_recurrence (fun j => t (A j)) (ht.chain_trace A hA)) i
  linear_combination he

end TraceLaw
end AbstractTrace

section RationalMatrices
open Matrix
abbrev S := Matrix.SpecialLinearGroup (Fin 2) ℚ
abbrev M := Matrix (Fin 2) (Fin 2) ℚ

lemma ch_two (X : M) (hd : X.det = 1) :
    X^2+1 = X.trace • X := by
  simp [Matrix.det_fin_two] at hd
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two, pow_two] <;>
      first | ring1 | linear_combination -hd

theorem rational_trace_law : TraceLaw (fun g : S => g.val.trace) := by
  constructor
  · norm_num [Matrix.trace, Matrix.diag, Fin.sum_univ_two]
  · intro x y
    simp only [Matrix.SpecialLinearGroup.coe_mul, Matrix.trace_mul_comm x.val]
  · intro x y
    have hm : x.val * (x⁻¹*y).val = y.val := by
      rw [← Matrix.SpecialLinearGroup.coe_mul, mul_inv_cancel_left]
    have e := congrArg (fun a : M => a * (x⁻¹*y).val) (ch_two x.val x.property)
    rw [add_mul, one_mul, pow_two, mul_assoc, smul_mul_assoc, hm] at e
    simpa only [Matrix.SpecialLinearGroup.coe_mul, Matrix.trace_add,
      Matrix.trace_smul, smul_eq_mul] using congrArg Matrix.trace e

theorem rational_chain_factored (A : ℕ → S)
    (hA : ∀ i, A i = comm (A (i+1)) (A (i+2))) (i : ℕ) :
    (A i).val.trace-2 =
      -((A (i+1)).val.trace-2)*((A (i+2)).val.trace-2)*(A (i+3)).val.trace^2 :=
  rational_trace_law.chain_factored A hA i

end RationalMatrices

section Depth
/-- A partial depth process on natural indices cannot decrease strictly
forever with jump three while remaining in its domain. -/
theorem no_depth_descent (depth : ℕ → ℕ) (bad : ℕ → Prop)
    (hstep : ∀ i, bad i → bad (i+3) ∧ depth (i+3) < depth i) :
    ∀ i, ¬ bad i := by
  intro i hi
  have hbound : ∀ n, bad (i+3*n) ∧ depth (i+3*n)+n ≤ depth i := by
    intro n
    induction n with
    | zero => simpa using hi
    | succ n ih =>
      have e : i+3*(n+1)=i+3*n+3 := by omega
      rw [e]
      obtain ⟨hb, hd⟩ := hstep (i+3*n) ih.1
      exact ⟨hb, by omega⟩
  have e := (hbound (depth i+1)).2
  omega

/-- Abstract valuation-tail criterion. A negative valuation cannot follow
a nonnegative one if each such transition produces a smaller transition
three places later; an infinite initial negative run is also impossible
if consecutive positive depths decrease. -/
theorem eventually_not_bad (bad : ℕ → Prop) (depth : ℕ → ℕ)
    (htransition : ∀ i, ¬bad i → bad (i+1) →
      ¬bad (i+3) ∧ bad (i+4) ∧ depth (i+4) < depth (i+1))
    (hnegative : ∀ i, bad i → bad (i+1) → bad (i+2) → bad (i+3) →
      depth (i+1) < depth i) :
    ∃ N, ∀ i, N ≤ i → ¬bad i := by
  classical
  have hno : ∀ i, ¬(¬bad i ∧ bad (i+1)) := by
    apply no_depth_descent (fun i => depth (i+1))
      (fun i => ¬bad i ∧ bad (i+1))
    intro i hi
    obtain ⟨h₁,h₂,h₃⟩ := htransition i hi.1 hi.2
    simpa [Nat.add_assoc] using (show
      (¬bad (i+3) ∧ bad (i+4)) ∧ depth (i+4) < depth (i+1)
      from ⟨⟨h₁,h₂⟩,h₃⟩)
  have hprop : ∀ i, ¬bad i → ¬bad (i+1) := by
    intro i hi hi'
    exact hno i ⟨hi,hi'⟩
  by_cases hall : ∀ i, bad i
  · have hdesc (i : ℕ) : depth (i+1) < depth i :=
      hnegative i (hall _) (hall _) (hall _) (hall _)
    have hstep : ∀ i, True → True ∧ depth (i+3) < depth i := by
      intro i _
      have h₁ := hdesc i
      have h₂ : depth (i+2) < depth (i+1) := by
        simpa [Nat.add_assoc] using hdesc (i+1)
      have h₃ : depth (i+3) < depth (i+2) := by
        simpa [Nat.add_assoc] using hdesc (i+2)
      exact ⟨trivial, by omega⟩
    exact False.elim (no_depth_descent depth (fun _ => True) hstep 0 trivial)
  · push_neg at hall
    obtain ⟨N,hN⟩ := hall
    refine ⟨N, ?_⟩
    have htail : ∀ n, ¬bad (N+n) := by
      intro n
      induction n with
      | zero => simpa using hN
      | succ n ih => simpa [Nat.add_assoc] using hprop (N+n) ih
    intro i hi
    have e : N+(i-N)=i := by omega
    rw [← e]
    exact htail _

end Depth

section TwoAdic
local instance : Fact (Nat.Prime 2) := ⟨by decide⟩

local notation "v2" => padicValRat 2

lemma v2_two : v2 2 = 1 := by
  exact padicValRat.self (p := 2) (by decide)

lemma v2_four : v2 4 = 2 := by
  rw [show (4 : ℚ) = 2^2 by norm_num, padicValRat.pow, v2_two] <;> norm_num

lemma v2_add_left {a b : ℚ} (ha : a ≠ 0) (hb : b ≠ 0)
    (h : v2 a < v2 b) : v2 (a+b) = v2 a := by
  have hn : a+b ≠ 0 := by
    intro hz
    have eq : a = -b := by linarith
    have he : v2 a = v2 b := by
      rw [eq]
      exact padicValRat.neg b
    omega
  exact padicValRat.add_eq_of_lt hn ha hb h

lemma v2_add_nonneg {a b : ℚ} (ha : 0 ≤ v2 a) (hb : 0 ≤ v2 b) :
    0 ≤ v2 (a+b) := by
  by_cases hz : a+b = 0
  · rw [hz, padicValRat.zero] <;> omega
  · exact le_trans (le_min ha hb) (padicValRat.min_le_padicValRat_add hz)

/-- Cancellation at a transition from integral to nonintegral. -/
theorem v2_cancel {a b : ℚ} (ha : a ≠ 0) (hb : b ≠ 0)
    (hn : v2 a < 0) (hpos : 0 < v2 (a-b^2-4*b)) :
    2*v2 b = v2 a := by
  let s := b^2+4*b
  have hsq : v2 (b^2) = 2*v2 b := by
    exact padicValRat.pow b
  have hlin : v2 (4*b) = 2+v2 b := by
    rw [padicValRat.mul (by norm_num : (4 : ℚ) ≠ 0) hb, v2_four]
  have he : a-b^2-4*b = a-s := by dsimp [s]; ring
  rw [he] at hpos
  by_cases hnon : 0 ≤ v2 b
  · have hS : 0 ≤ v2 s := by
      dsimp [s]
      apply v2_add_nonneg <;> omega
    by_cases hs : s = 0
    · simp [hs] at hpos
      omega
    · have ht : v2 a < v2 (-s) := by
        rw [padicValRat.neg]
        omega
      have heq := v2_add_left ha (neg_ne_zero.mpr hs) ht
      rw [sub_eq_add_neg, heq] at hpos
      omega
  · have ht : v2 (b^2) < v2 (4*b) := by omega
    have hS : v2 s = 2*v2 b := by
      dsimp [s]
      rw [v2_add_left (pow_ne_zero _ hb)
        (mul_ne_zero (by norm_num : (4 : ℚ) ≠ 0) hb) ht, hsq]
    have hs : s ≠ 0 := by
      intro hz
      rw [hz, padicValRat.zero] at hS
      omega
    by_contra hne
    have hneq : v2 a ≠ v2 (-s) := by
      rw [padicValRat.neg, hS]
      omega
    have h0 : a + (-s) ≠ 0 := by
      intro hz
      rw [sub_eq_add_neg, hz, padicValRat.zero] at hpos
      omega
    have heq := padicValRat.add_eq_min (p := 2) h0 ha
      (neg_ne_zero.mpr hs) hneq
    rw [padicValRat.neg, hS] at heq
    rw [sub_eq_add_neg, heq] at hpos
    have hm := min_le_left (v2 a) (2*v2 b)
    omega

lemma v2_shift_of_lt {a : ℚ} (ha : a ≠ 0) (h : v2 a < 1) :
    v2 (a+2) = v2 a := by
  apply v2_add_left ha (by norm_num)
  rw [v2_two]
  exact h

lemma v2_shift_back_high (a : ℚ) (h : 1 < v2 (a+2)) :
    v2 a = 1 := by
  have hx : a+2 ≠ 0 := by
    intro hz
    rw [hz, padicValRat.zero] at h
    omega
  have ht : v2 (-2) < v2 (a+2) := by
    rw [padicValRat.neg, v2_two]
    exact h
  have e := v2_add_left (by norm_num : (-2 : ℚ) ≠ 0) hx ht
  rw [show (-2 : ℚ)+(a+2)=a by ring, padicValRat.neg, v2_two] at e
  exact e

lemma v2_shift_back_low (a : ℚ) (h : v2 (a+2) < 0) :
    v2 a = v2 (a+2) := by
  have hx : a+2 ≠ 0 := by
    intro hz
    rw [hz, padicValRat.zero] at h
    omega
  have ht : v2 (a+2) < v2 (-2) := by
    rw [padicValRat.neg, v2_two]
    omega
  have e := v2_add_left hx (by norm_num : (-2 : ℚ) ≠ 0) ht
  rw [show a+2+(-2)=a by ring] at e
  exact e

/-- Actual 2-adic valuation descent for a nonzero direct recurrence. -/
theorem eventually_integral_nonzero (y : ℕ → ℚ)
    (hn : ∀ i, y i ≠ 0)
    (h : ∀ i, y i = y (i+1)*(y (i+1)-y (i+2)^2-4*y (i+2))) :
    ∃ N, ∀ i, N ≤ i → 0 ≤ v2 (y i) := by
  let Y := fun i => v2 (y i)
  let X := fun i => v2 (y i+2)
  have hX (i : ℕ) : y (i+3)+2 ≠ 0 := by
    intro hz
    apply hn i
    rw [factored_recurrence y h i, hz]
    ring
  have hvfact (i : ℕ) :
      Y i = Y (i+1)+Y (i+2)+2*X (i+3) := by
    change v2 (y i) = v2 (y (i+1))+v2 (y (i+2))+2*v2 (y (i+3)+2)
    rw [factored_recurrence y h i,
      padicValRat.mul (mul_ne_zero (neg_ne_zero.mpr (hn _)) (hn _))
        (pow_ne_zero _ (hX i)),
      padicValRat.mul (neg_ne_zero.mpr (hn _)) (hn _),
      padicValRat.neg, padicValRat.pow] <;> rfl
  have hcancel (i : ℕ) (hp : 0 ≤ Y i) (hm : Y (i+1) < 0) :
      2*Y (i+2) = Y (i+1) := by
    have hbr : y (i+1)-y (i+2)^2-4*y (i+2) ≠ 0 := by
      intro hz
      apply hn i
      rw [h i, hz, mul_zero]
    have hvb : Y i = Y (i+1)+v2 (y (i+1)-y (i+2)^2-4*y (i+2)) := by
      change v2 (y i) = _
      rw [h i, padicValRat.mul (hn _) hbr] <;> rfl
    have hpos : 0 < v2 (y (i+1)-y (i+2)^2-4*y (i+2)) := by omega
    exact v2_cancel (hn _) (hn _) hm hpos
  obtain ⟨N,hN⟩ := eventually_not_bad (fun i => Y i < 0)
    (fun i => (-Y i).toNat)
    (by
      intro i hp hm
      have hn₀ : 0 ≤ Y i := le_of_not_gt hp
      have hc := hcancel i hn₀ hm
      have f₀ := hvfact i
      have f₁ : Y (i+1) = Y (i+2)+Y (i+3)+2*X (i+4) := by
        simpa [Nat.add_assoc] using hvfact (i+1)
      have hx₃ : 1 < X (i+3) := by omega
      have hy₃ : Y (i+3) = 1 := v2_shift_back_high _ hx₃
      have hx₄ : X (i+4) < 0 := by omega
      have hy₄ : Y (i+4) = X (i+4) := v2_shift_back_low _ hx₄
      have hy₄neg : Y (i+4) < 0 := by omega
      refine ⟨by omega, hy₄neg, ?_⟩
      change (-Y (i+4)).toNat < (-Y (i+1)).toNat
      omega)
    (by
      intro i h₀ h₁ h₂ h₃
      have ex : X (i+3) = Y (i+3) := v2_shift_of_lt (hn _) (by
        change Y (i+3) < 1
        omega)
      have f := hvfact i
      change (-Y (i+1)).toNat < (-Y i).toNat
      omega)
  exact ⟨N, fun i hi => le_of_not_gt (hN i hi)⟩

/-- The zero cases also cause no difficulty: zeros propagate backwards,
or one may discard a finite prefix with zeros. -/
theorem eventually_integral (y : ℕ → ℚ)
    (h : ∀ i, y i = y (i+1)*(y (i+1)-y (i+2)^2-4*y (i+2))) :
    ∃ N, ∀ i, N ≤ i → 0 ≤ v2 (y i) := by
  classical
  by_cases hz : ∀ N, ∃ j, N ≤ j ∧ y j = 0
  · have back (i n : ℕ) : y (i+n) = 0 → y i = 0 := by
      induction n with
      | zero => simpa
      | succ n ih =>
        intro hzero
        apply ih
        have e : y (i+n+1)=0 := by simpa [Nat.add_assoc] using hzero
        rw [h (i+n), e, zero_mul]
    refine ⟨0, ?_⟩
    intro i _
    obtain ⟨j,hij,hj⟩ := hz i
    have e : i+(j-i)=j := by omega
    have hi := back i (j-i) (by rw [e]; exact hj)
    rw [hi, padicValRat.zero] <;> omega
  · push_neg at hz
    obtain ⟨N,hN⟩ := hz
    have hn (i : ℕ) : y (N+i) ≠ 0 := hN _ (by omega)
    have he (i : ℕ) :
        y (N+i) = y (N+(i+1))*(y (N+(i+1))-y (N+(i+2))^2-4*y (N+(i+2))) := by
      simpa [Nat.add_assoc] using h (N+i)
    obtain ⟨M,hM⟩ := eventually_integral_nonzero (fun i => y (N+i)) hn he
    refine ⟨N+M, ?_⟩
    intro i hi
    have hm : M ≤ i-N := by omega
    have hh := hM (i-N) hm
    change 0 ≤ v2 (y (N+(i-N))) at hh
    have e : N+(i-N)=i := by omega
    rwa [e] at hh

/-- Direct rational commutator chains have eventually integral 2-adic
traces (not yet the full assertion that all matrices are identity). -/
theorem rational_chain_eventually_integral (A : ℕ → S)
    (hA : ∀ i, A i = comm (A (i+1)) (A (i+2))) :
    ∃ N, ∀ i, N ≤ i → 0 ≤ v2 ((A i).val.trace) := by
  obtain ⟨N,hN⟩ := eventually_integral (fun i => (A i).val.trace-2)
    (excess_recurrence (fun i => (A i).val.trace) (rational_trace_law.chain_trace A hA))
  refine ⟨N, ?_⟩
  intro i hi
  have e : (A i).val.trace = ((A i).val.trace-2)+2 := by ring
  rw [e]
  exact v2_add_nonneg (hN i hi) (by rw [v2_two]; decide)

/-- Two consecutive instances of the recurrence force zero mod two. -/
theorem mod_two_recurrence_zero (z : ℕ → ZMod 2)
    (h : ∀ i, z i = z (i+1)*(z (i+1)-z (i+2)^2-4*z (i+2))) :
    ∀ i, z i = 0 := by
  have local_test : ∀ a b c d : ZMod 2,
      a = b*(b-c^2-4*c) → b = c*(c-d^2-4*d) → a = 0 := by decide
  intro i
  have e : z (i+1) = z (i+2)*(z (i+2)-z (i+3)^2-4*z (i+3)) := by
    simpa [Nat.add_assoc] using h (i+1)
  exact local_test _ _ _ _ (h i) e

/-- Integral 2-adic recurrence values vanish, directly, without a
trace-ring closure argument. -/
theorem padic_recurrence_zero (y : ℕ → ℤ_[2])
    (h : ∀ i, y i = y (i+1)*(y (i+1)-y (i+2)^2-4*y (i+2))) :
    ∀ i, y i = 0 := by
  have hz := mod_two_recurrence_zero (fun i => PadicInt.toZMod (y i)) (by
    intro i
    simpa only [map_mul, map_sub, map_pow, map_ofNat] using
      congrArg PadicInt.toZMod (h i))
  have heven (i : ℕ) : (2 : ℤ_[2]) ∣ y i := by
    have e := hz i
    change PadicInt.toZMod (y i) = 0 at e
    rw [← RingHom.mem_ker, PadicInt.ker_toZMod,
      PadicInt.maximalIdeal_eq_span_p, Ideal.mem_span_singleton] at e
    exact e
  have hdiv : ∀ n i : ℕ, (2 : ℤ_[2])^n ∣ y i := by
    intro n
    induction n with
    | zero => intro i; simp
    | succ n ih =>
      intro i
      rw [factored_recurrence y h i, pow_succ]
      exact dvd_mul_of_dvd_left
        (mul_dvd_mul (dvd_neg.mpr (ih (i+1))) (heven (i+2))) _
  intro i
  apply PadicInt.ext_of_toZModPow.mp
  intro n
  rw [← sub_eq_zero, ← map_sub, ← RingHom.mem_ker,
    PadicInt.ker_toZModPow, Ideal.mem_span_singleton]
  simpa using hdiv n i

/-- Every rational direct recurrence is zero: first pass to an integral
tail, then use the internal 2-adic recurrence, and propagate backwards. -/
theorem rational_recurrence_zero (y : ℕ → ℚ)
    (h : ∀ i, y i = y (i+1)*(y (i+1)-y (i+2)^2-4*y (i+2))) :
    ∀ i, y i = 0 := by
  obtain ⟨N,hN⟩ := eventually_integral y h
  let z : ℕ → ℤ_[2] := fun i => ⟨(y (N+i) : ℚ_[2]),
    (Padic.norm_le_one_iff_val_nonneg _).2 (by
      rw [Padic.valuation_ratCast]
      exact hN _ (by omega))⟩
  have hz (i : ℕ) :
      z i = z (i+1)*(z (i+1)-z (i+2)^2-4*z (i+2)) := by
    apply PadicInt.coe_inj.mp
    have e := congrArg (fun q : ℚ => (q : ℚ_[2])) (h (N+i))
    change (y (N+i) : ℚ_[2]) =
      (y (N+(i+1)) : ℚ_[2])*
        ((y (N+(i+1)) : ℚ_[2])-(y (N+(i+2)) : ℚ_[2])^2-
          4*(y (N+(i+2)) : ℚ_[2]))
    simpa [Nat.add_assoc] using e
  have ht (i : ℕ) : y (N+i) = 0 := by
    have e := congrArg (fun q : ℤ_[2] => (q : ℚ_[2]))
      (padic_recurrence_zero z hz i)
    change (y (N+i) : ℚ_[2]) = 0 at e
    exact_mod_cast e
  have back (i n : ℕ) : y (i+n) = 0 → y i = 0 := by
    induction n with
    | zero => simp
    | succ n ih =>
      intro hzero
      apply ih
      have e : y (i+n+1)=0 := by simpa [Nat.add_assoc] using hzero
      rw [h (i+n), e, zero_mul]
  intro i
  apply back i N
  rw [Nat.add_comm]
  exact ht i

end TwoAdic

section TraceTwoPair
open Matrix

/-- Two determinant-one matrices of trace two whose product has trace two
commute. This is a direct rational polynomial argument. -/
theorem trace_two_pair_commute (A B : S)
    (hA : A.val.trace = 2) (hB : B.val.trace = 2)
    (hAB : (A*B).val.trace = 2) : A*B = B*A := by
  have hA' : A 0 0+A 1 1=2 := by
    simpa [Matrix.trace, Matrix.diag, Fin.sum_univ_two] using hA
  have hB' : B 0 0+B 1 1=2 := by
    simpa [Matrix.trace, Matrix.diag, Fin.sum_univ_two] using hB
  have aD : A 1 1 = 2-A 0 0 := by linarith
  have bD : B 1 1 = 2-B 0 0 := by linarith
  let a := A 0 0-1
  let b := A 0 1
  let c := A 1 0
  let d := B 0 0-1
  let e := B 0 1
  let f := B 1 0
  have hNa : a^2+b*c=0 := by
    dsimp [a,b,c]
    have h : A 0 0*A 1 1-A 0 1*A 1 0=1 := by
      simpa only [Matrix.det_fin_two] using A.property
    rw [aD] at h
    linear_combination -h
  have hNb : d^2+e*f=0 := by
    dsimp [d,e,f]
    have h : B 0 0*B 1 1-B 0 1*B 1 0=1 := by
      simpa only [Matrix.det_fin_two] using B.property
    rw [bD] at h
    linear_combination -h
  have hAB' : A 0 0*B 0 0+A 0 1*B 1 0+
      (A 1 0*B 0 1+A 1 1*B 1 1)=2 := by
    simpa [Matrix.SpecialLinearGroup.coe_mul, Matrix.trace, Matrix.diag,
      Matrix.mul_apply, Fin.sum_univ_two] using hAB
  have ht : 2*a*d+b*f+c*e=0 := by
    dsimp [a,b,c,d,e,f]
    rw [aD,bD] at hAB'
    linear_combination hAB'
  have hae : (a*e-b*d)^2=0 := by
    linear_combination e^2*hNa+b^2*hNb-b*e*ht
  have haf : (a*f-c*d)^2=0 := by
    linear_combination f^2*hNa+c^2*hNb-c*f*ht
  have hbf : (b*f-c*e)^2=0 := by
    linear_combination (b*f+c*e-2*a*d)*ht-4*e*f*hNa+4*a^2*hNb
  have sqzero (q : ℚ) (hq : q^2=0) : q=0 := by
    rw [pow_two, mul_eq_zero] at hq
    exact hq.elim id id
  have hae' := sqzero _ hae
  have haf' := sqzero _ haf
  have hbf' := sqzero _ hbf
  dsimp [a,b,c,d,e,f] at hae' haf' hbf'
  apply Subtype.ext
  ext i j
  change (A.val*B.val) i j = (B.val*A.val) i j
  fin_cases i <;> fin_cases j
  · change (A.val*B.val) 0 0 = (B.val*A.val) 0 0
    simp only [Matrix.mul_apply, Fin.sum_univ_two]
    linear_combination hbf'
  · change (A.val*B.val) 0 1 = (B.val*A.val) 0 1
    simp only [Matrix.mul_apply, Fin.sum_univ_two]
    rw [aD, bD]
    linear_combination 2*hae'
  · change (A.val*B.val) 1 0 = (B.val*A.val) 1 0
    simp only [Matrix.mul_apply, Fin.sum_univ_two]
    rw [aD, bD]
    linear_combination -2*haf'
  · change (A.val*B.val) 1 1 = (B.val*A.val) 1 1
    simp only [Matrix.mul_apply, Fin.sum_univ_two]
    linear_combination -hbf'

/-- Complete direct overlapping-chain theorem over the rational
special linear group. This is not a claim about arbitrary perfect groups
or the full Springer quotient problem. -/
theorem rational_direct_chain_trivial (A : ℕ → S)
    (hA : ∀ i, A i = comm (A (i+1)) (A (i+2))) :
    ∀ i, A i = 1 := by
  have hzero := rational_recurrence_zero (fun i => (A i).val.trace-2)
    (excess_recurrence (fun i => (A i).val.trace) (rational_trace_law.chain_trace A hA))
  have ht (i : ℕ) : (A i).val.trace=2 := by
    have he := hzero i
    linarith
  intro i
  have hh : A (i+1) = comm (A (i+2)) (A (i+3)) := by
    simpa [Nat.add_assoc] using hA (i+1)
  have hp : (A (i+1)*A (i+2)).val.trace =
      (A (i+2)).val.trace*((A (i+1)).val.trace-1) := by
    rw [hh]
    exact rational_trace_law.comm_left _ _
  have hp2 : (A (i+1)*A (i+2)).val.trace=2 := by
    rw [ht, ht] at hp
    norm_num at hp ⊢
    exact hp
  have hc := trace_two_pair_commute (A (i+1)) (A (i+2)) (ht _) (ht _) hp2
  rw [hA i]
  unfold comm
  rw [hc]
  group

end TraceTwoPair

#print axioms rational_recurrence_zero
#print axioms trace_two_pair_commute
#print axioms rational_direct_chain_trivial

#print axioms v2_cancel
#print axioms rational_chain_eventually_integral

#print axioms factored_recurrence
#print axioms powered_factored
#print axioms rational_chain_factored
#print axioms no_depth_descent
#print axioms eventually_not_bad

end Springer.CyclicCommutators
