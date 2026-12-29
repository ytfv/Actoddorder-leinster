import Mathlib

open scoped BigOperators
open Polynomial Matrix
namespace CasasAlvero.BackwardRows.Internal.RationalObservationRows
variable {K : Type*} [Field K]

abbrev Frac (K : Type*) [Field K] := FractionRing K[X]

/-- Translation of the rational indeterminate, obtained from Taylor's
polynomial ring automorphism by the fraction-field universal property. -/
noncomputable def shift (a : K) : Frac K ≃+* Frac K :=
  IsFractionRing.ringEquivOfRingEquiv (Polynomial.taylorEquiv a).toRingEquiv

@[simp] theorem shift_polynomial (a : K) (P : K[X]) :
    shift a (algebraMap K[X] (Frac K) P) =
      algebraMap K[X] (Frac K) (Polynomial.taylor a P) := by
  exact IsFractionRing.ringEquivOfRingEquiv_algebraMap _ _

/-- Translation followed by row multiplication gives the semilinear
observation operator. -/
noncomputable def rowShift {ι : Type*} [Fintype ι]
    (U : Matrix ι ι (Frac K)) : (ι → Frac K) →ₛₗ[(shift (1:K)).toRingHom] (ι → Frac K) where
  toFun v := (fun i => shift (1:K) (v i)) ᵥ* U
  map_add' x y := by
    have hh : (fun i => shift (1:K) ((x+y) i)) =
        (fun i => shift (1:K) (x i)) + (fun i => shift (1:K) (y i)) := by
      funext i
      simp
    rw [hh, Matrix.add_vecMul]
  map_smul' c v := by
    have hh : (fun i => shift (1:K) ((c • v) i)) =
        (shift (1:K) c) • (fun i => shift (1:K) (v i)) := by
      funext i
      simp [smul_eq_mul]
    rw [hh, Matrix.smul_vecMul]
    rfl

theorem rowShift_injective {ι : Type*} [Fintype ι] [DecidableEq ι]
    (U V : Matrix ι ι (Frac K)) (hUV : U*V=1) : Function.Injective (rowShift U) := by
  intro x y h
  change (fun i => shift (1:K) (x i)) ᵥ* U = (fun i => shift (1:K) (y i)) ᵥ* U at h
  have hh := congrArg (fun v : ι → Frac K => v ᵥ* V) h
  simp only [Matrix.vecMul_vecMul, hUV, Matrix.vecMul_one] at hh
  funext i
  exact (shift (1:K)).injective (congrFun hh i)

/-- Polynomial observation rows before passing to the fraction field. -/
noncomputable def rows {ι : Type*} [Fintype ι]
    (U : Matrix ι ι K[X]) (e : ι → K[X]) : ℕ → ι → K[X]
  | 0 => e
  | j+1 => fun a => ∑ b, Polynomial.taylor 1 (rows U e j b) * U b a

theorem row_degree_bound {ι : Type*} [Fintype ι] (U : Matrix ι ι K[X])
    (e : ι → K[X]) (d : ℕ)
    (hU : ∀ a b, (U a b).natDegree ≤ d) (he : ∀ a, (e a).natDegree = 0) :
    ∀ j a, (rows U e j a).natDegree ≤ d*j := by
  intro j
  induction j with
  | zero => intro a; simp [rows, he]
  | succ j ih =>
    intro a
    change (∑ b, Polynomial.taylor 1 (rows U e j b) * U b a).natDegree ≤ d*(j+1)
    apply Polynomial.natDegree_sum_le_of_forall_le
    intro b _
    apply Polynomial.natDegree_mul_le.trans
    rw [Polynomial.natDegree_taylor, Nat.mul_succ]
    exact Nat.add_le_add (ih b) (hU b a)

/-- The polynomial recurrence maps to the generic semilinear operator. -/
theorem rows_shift {ι : Type*} [Fintype ι] (U : Matrix ι ι K[X])
    (e : ι → K[X]) (j : ℕ) :
    rowShift (U.map (algebraMap K[X] (Frac K)))
        (fun i => algebraMap K[X] (Frac K) (rows U e j i)) =
      fun i => algebraMap K[X] (Frac K) (rows U e (j+1) i) := by
  funext i
  change (∑ b, shift (1:K) (algebraMap K[X] (Frac K) (rows U e j b)) *
      algebraMap K[X] (Frac K) (U b i)) =
        algebraMap K[X] (Frac K) (∑ b, Polynomial.taylor 1 (rows U e j b) * U b i)
  simp only [shift_polynomial, map_sum, map_mul]

#print axioms shift_polynomial
#print axioms rowShift_injective
#print axioms row_degree_bound
#print axioms rows_shift
end CasasAlvero.BackwardRows.Internal.RationalObservationRows
namespace CasasAlvero.BackwardRows
open scoped BigOperators
open Polynomial Matrix
variable {K : Type*} [Field K]
abbrev Frac (K : Type*) [Field K] := FractionRing K[X]

/-- Backward observations as polynomial adjugate rows, with no denominators. -/
noncomputable def backRows {ι : Type*} [Fintype ι] [DecidableEq ι]
    (U : Matrix ι ι K[X]) (e : ι → K[X]) : ℕ → ι → K[X]
  | 0 => e
  | j+1 => fun a => Polynomial.taylor (-1) ((backRows U e j ᵥ* U.adjugate) a)

theorem adjugate_back_step {ι : Type*} [Fintype ι] [DecidableEq ι]
    (U : Matrix ι ι K[X]) (e : ι → K[X]) (j : ℕ) :
    Internal.RationalObservationRows.rowShift (U.map (algebraMap K[X] (Frac K)))
        (fun i => algebraMap K[X] (Frac K) (backRows U e (j+1) i)) =
      (algebraMap K[X] (Frac K) U.det) •
        (fun i => algebraMap K[X] (Frac K) (backRows U e j i)) := by
  classical
  let f := algebraMap K[X] (Frac K)
  have ht : (fun i => Internal.RationalObservationRows.shift (1:K) (f (backRows U e (j+1) i))) =
      fun i => f ((backRows U e j ᵥ* U.adjugate) i) := by
    funext i
    change Internal.RationalObservationRows.shift (1:K)
      (f (Polynomial.taylor (-1) ((backRows U e j ᵥ* U.adjugate) i))) = _
    rw [Internal.RationalObservationRows.shift_polynomial, Polynomial.taylor_taylor, add_neg_cancel,
      Polynomial.taylor_zero]
  change (fun i => Internal.RationalObservationRows.shift (1:K) (f (backRows U e (j+1) i))) ᵥ* U.map f =
    f U.det • (fun i => f (backRows U e j i))
  rw [ht]
  funext a
  change ((f ∘ (backRows U e j ᵥ* U.adjugate)) ᵥ* U.map f) a = _
  rw [← RingHom.map_vecMul f U (backRows U e j ᵥ* U.adjugate) a,
    Matrix.vecMul_vecMul, Matrix.adjugate_mul, Matrix.vecMul_smul, Matrix.vecMul_one]
  simp [Pi.smul_apply, smul_eq_mul]

/-- Evaluating a polynomial backward step at j+1 yields the previous
backward row at j multiplied by the adjugate of the jth transition. -/
theorem back_eval_succ {ι : Type*} [Fintype ι] [DecidableEq ι]
    (U : Matrix ι ι K[X]) (e : ι → K[X]) (j : ℕ) :
    (fun i => (backRows U e (j+1) i).eval ((j+1:ℕ):K)) =
      (fun i => (backRows U e j i).eval (j:K)) ᵥ*
        (U.map (Polynomial.evalRingHom (j:K))).adjugate := by
  classical
  funext a
  change (Polynomial.taylor (-1) ((backRows U e j ᵥ* U.adjugate) a)).eval ((j+1:ℕ):K) = _
  rw [Polynomial.taylor_eval]
  have he : ((j+1:ℕ):K)+(-1:K) = j := by push_cast; ring
  rw [he]
  change (Polynomial.evalRingHom (j:K)) ((backRows U e j ᵥ* U.adjugate) a) = _
  rw [RingHom.map_vecMul]
  have hm : U.adjugate.map (Polynomial.evalRingHom (j:K)) =
      (U.map (Polynomial.evalRingHom (j:K))).adjugate :=
    (Polynomial.evalRingHom (j:K)).map_adjugate U
  rw [hm]
  rfl

#print axioms adjugate_back_step
#print axioms back_eval_succ
end CasasAlvero.BackwardRows
namespace CasasAlvero.BackwardRows
open scoped BigOperators
open Polynomial Matrix
variable {K : Type*} [Field K]

/-- A backward adjugate observation is nonzero at every invertible
prefix of a state recurrence whose initial observation is nonzero. -/
theorem backwards_nonzero {ι : Type*} [Fintype ι] [DecidableEq ι]
    (U : Matrix ι ι K[X]) (e : ι → K[X]) (W : ℕ → ι → K) (c : ℕ → K) (L : ℕ)
    (hstep : ∀ j, j<L →
      (U.map (Polynomial.evalRingHom (j:K))) *ᵥ W j = c j • W (j+1))
    (hdet : ∀ j, j<L → (U.map (Polynomial.evalRingHom (j:K))).det ≠ 0)
    (h0 : (fun i => (e i).eval 0) ⬝ᵥ W 0 ≠ 0) :
    (fun i => (backRows U e L i).eval (L:K)) ⬝ᵥ W L ≠ 0 := by
  have aux : ∀ j, j≤L → (fun i => (backRows U e j i).eval (j:K)) ⬝ᵥ W j ≠ 0 := by
    intro j
    induction j with
    | zero =>
      intro _
      simpa [backRows] using h0
    | succ j ih =>
      intro hj
      have hp := ih (by omega)
      have hlt : j<L := by omega
      let A := U.map (Polynomial.evalRingHom (j:K))
      let b := fun i => (backRows U e j i).eval (j:K)
      have hEq : c j • ((fun i => (backRows U e (j+1) i).eval ((j+1:ℕ):K)) ⬝ᵥ W (j+1)) =
          A.det • (b ⬝ᵥ W j) := by
        rw [← dotProduct_smul, ← hstep j hlt, back_eval_succ, Matrix.dotProduct_mulVec]
        change ((b ᵥ* A.adjugate) ᵥ* A) ⬝ᵥ W j = _
        rw [Matrix.vecMul_vecMul, Matrix.adjugate_mul, Matrix.vecMul_smul, Matrix.vecMul_one,
          smul_dotProduct]
      intro hz
      rw [hz, smul_zero] at hEq
      exact (mul_ne_zero (hdet j hlt) hp) hEq.symm
  exact aux L le_rfl

/-- Evaluation of the polynomial forward observation rows commutes with
one transition step. -/
theorem forward_eval_succ {ι : Type*} [Fintype ι]
    (U : Matrix ι ι K[X]) (e : ι → K[X]) (j L : ℕ) :
    (fun a => (Internal.RationalObservationRows.rows U e (j+1) a).eval (L:K)) =
      (fun a => (Internal.RationalObservationRows.rows U e j a).eval ((L+1:ℕ):K)) ᵥ*
        U.map (Polynomial.evalRingHom (L:K)) := by
  funext a
  change (∑ b, Polynomial.taylor 1 (Internal.RationalObservationRows.rows U e j b) * U b a).eval (L:K) =
    ∑ b, (Internal.RationalObservationRows.rows U e j b).eval ((L+1:ℕ):K) * (U b a).eval (L:K)
  change (Polynomial.evalRingHom (L:K)) (∑ b, _) = _
  rw [map_sum]
  apply Finset.sum_congr rfl
  intro b _
  rw [map_mul]
  change (Polynomial.taylor 1 (Internal.RationalObservationRows.rows U e j b)).eval (L:K) * _ = _
  rw [Polynomial.taylor_eval, Nat.cast_add, Nat.cast_one]
  rfl

theorem forward_zero {ι : Type*} [Fintype ι]
    (U : Matrix ι ι K[X]) (e : ι → K[X]) (W : ℕ → ι → K) (c : ℕ → K)
    (hstep : ∀ L : ℕ, (U.map (Polynomial.evalRingHom (L:K))) *ᵥ W L = c L • W (L+1))
    (hzero : ∀ L : ℕ, 1≤L → (fun i => (e i).eval (L:K)) ⬝ᵥ W L = 0) :
    ∀ j L : ℕ, 1≤L → (fun i => (Internal.RationalObservationRows.rows U e j i).eval (L:K)) ⬝ᵥ W L = 0 := by
  intro j
  induction j with
  | zero =>
    intro L hL
    exact hzero L hL
  | succ j ih =>
    intro L hL
    rw [forward_eval_succ, ← Matrix.dotProduct_mulVec, hstep L, dotProduct_smul,
      ih (L+1) (by omega), smul_zero]

#print axioms backwards_nonzero
#print axioms forward_eval_succ
#print axioms forward_zero
end CasasAlvero.BackwardRows
