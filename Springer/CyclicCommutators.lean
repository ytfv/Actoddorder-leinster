import Mathlib

/-!
# One-sided overlapping commutator chains

Exact trace recurrence, its factorization, powered scalar calculation, and
the abstract depth descent used in the rational commutator-chain argument.
The actual p-adic valuation bridge is not formalized here.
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
  dsimp only at he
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
      rw [Nat.succ_eq_add_one, e]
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

#print axioms factored_recurrence
#print axioms powered_factored
#print axioms rational_chain_factored
#print axioms no_depth_descent
#print axioms eventually_not_bad

end Springer.CyclicCommutators
