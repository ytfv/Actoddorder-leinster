import Mathlib

open scoped BigOperators
open Polynomial Matrix
namespace CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.BackwardRows.Internal.RationalObservationRows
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
end CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.BackwardRows.Internal.RationalObservationRows
namespace CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.BackwardRows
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
end CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.BackwardRows
namespace CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.BackwardRows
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
end CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.BackwardRows

open scoped BigOperators
open Matrix
namespace CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.ObservabilityBound.Internal.MinorCertificate
variable {K : Type*} [Field K]

/-- Independent rows admit a square nonzero minor obtained by selecting columns. -/
theorem exists_nonzero_column_minor {ι : Type*} [Fintype ι]
    (s : ℕ) (A : Matrix (Fin s) ι K) (h : LinearIndependent K A.row) :
    ∃ j : Fin s → ι, Function.Injective j ∧ (A.submatrix id j).det ≠ 0 := by
  classical
  obtain ⟨κ, a, ha, hspan, hli⟩ := exists_linearIndependent' K A.col
  letI : Finite κ := Finite.of_injective a ha
  letI : Fintype κ := Fintype.ofFinite κ
  have hcard : Fintype.card κ = s := by
    rw [← finrank_span_eq_card hli, hspan, Matrix.finrank_span_range_col, h.rank_matrix]
    simp
  let e : Fin s ≃ κ := Fintype.equivOfCardEq (by simpa using hcard.symm)
  let j := a ∘ e
  refine ⟨j, ha.comp e.injective, ?_⟩
  have hi : LinearIndependent K (A.submatrix id j).col := by
    have hh := hli.comp e e.injective
    convert hh using 1
    funext i k
    rfl
  exact Matrix.nonsingular_iff_det_ne_zero.mp (Matrix.Nonsingular.of_linearIndependent_col hi)

#print axioms exists_nonzero_column_minor
end CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.ObservabilityBound.Internal.MinorCertificate

open scoped BigOperators
open Polynomial Matrix
namespace CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.ObservabilityBound.Internal.SpecializationCertificate
variable {K : Type*} [Field K]

/-- A polynomial determinant has degree at most the sum of its column bounds. -/
theorem det_natDegree_le_columns {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M : Matrix ι ι K[X]) (d : ι → ℕ)
    (hM : ∀ i j, (M i j).natDegree ≤ d j) :
    M.det.natDegree ≤ ∑ i, d i := by
  rw [Matrix.det_apply]
  apply Polynomial.natDegree_sum_le_of_forall_le
  intro σ _
  calc
    (Equiv.Perm.sign σ • ∏ i, M (σ i) i).natDegree ≤
        (∏ i, M (σ i) i).natDegree := by
      rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h
      · rw [h, one_smul]
      · rw [h, Units.neg_smul, one_smul, Polynomial.natDegree_neg]
    _ ≤ ∑ i, (M (σ i) i).natDegree := Polynomial.natDegree_prod_le _ _
    _ ≤ ∑ i, d i := Finset.sum_le_sum fun i _ => hM (σ i) i

/-- Row-degree version, as needed for observation minors. -/
theorem det_natDegree_le_rows {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M : Matrix ι ι K[X]) (d : ι → ℕ)
    (hM : ∀ i j, (M i j).natDegree ≤ d i) :
    M.det.natDegree ≤ ∑ i, d i := by
  rw [← Matrix.det_transpose]
  apply det_natDegree_le_columns _ d
  intro i j
  exact hM j i

/-- A cleared polynomial row identity forces the observation minor to vanish
if the forward observations vanish but the backward observation is nonzero. -/
theorem minor_eval_zero {ι α : Type*} [Fintype ι] [Fintype α]
    (Δ : K[X]) (B : α → K[X]) (R : ι → α → K[X]) (C : ι → K[X])
    (h : ∀ a, Δ*B a = ∑ i, C i * R i a)
    (l : K) (w : α → K)
    (hR : ∀ i, ∑ a, (R i a).eval l * w a = 0)
    (hB : (∑ a, (B a).eval l * w a) ≠ 0) : Δ.eval l = 0 := by
  have hh : Δ.eval l * (∑ a, (B a).eval l * w a) = 0 := by
    calc
      _ = ∑ a, (Δ*B a).eval l * w a := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro a _
        rw [Polynomial.eval_mul, mul_assoc]
      _ = ∑ a, (∑ i, (C i).eval l * (R i a).eval l) * w a := by
        apply Finset.sum_congr rfl
        intro a _
        rw [h a]
        change (Polynomial.evalRingHom l) (∑ i, C i * R i a) * w a = _
        rw [map_sum]
        simp
      _ = ∑ i, (C i).eval l * (∑ a, (R i a).eval l * w a) := by
        simp only [Finset.sum_mul, Finset.mul_sum, mul_assoc]
        rw [Finset.sum_comm]
      _ = 0 := by simp [hR]
  exact (mul_eq_zero.mp hh).resolve_right hB

/-- A nonzero polynomial over characteristic zero has at least degree S
if it vanishes at integers 1,...,S. -/
theorem natDegree_ge_of_integer_zeros [CharZero K] (P : K[X]) (S : ℕ)
    (hP : P ≠ 0) (h : ∀ j : ℕ, 1 ≤ j → j ≤ S → P.eval (j:K)=0) :
    S ≤ P.natDegree := by
  classical
  let xs : Finset K := (Finset.Icc 1 S).image (fun j : ℕ => (j:K))
  have hcard : xs.card = S := by
    dsimp [xs]
    rw [Finset.card_image_of_injective _ Nat.cast_injective]
    simp
  have hsub : xs ⊆ P.roots.toFinset := by
    intro x hx
    obtain ⟨j,hj,rfl⟩ := Finset.mem_image.mp hx
    have hj' := Finset.mem_Icc.mp hj
    rw [Multiset.mem_toFinset, Polynomial.mem_roots hP]
    exact h j hj'.1 hj'.2
  rw [← hcard]
  exact (Finset.card_le_card hsub).trans
    ((Multiset.toFinset_card_le _).trans (Polynomial.card_roots' P))

#print axioms det_natDegree_le_columns
#print axioms det_natDegree_le_rows
#print axioms minor_eval_zero
#print axioms natDegree_ge_of_integer_zeros
end CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.ObservabilityBound.Internal.SpecializationCertificate
open scoped BigOperators
open Matrix
namespace CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.ObservabilityBound.Internal.ClearedMinorCertificate
variable {R K : Type*} [CommRing R] [Field K]

/-- A rational row-span identity can be cleared by a single adjugate
minor, with no extra denominator factors. -/
theorem clear_row_span {ι α : Type*} [Fintype ι] [DecidableEq ι] [Fintype α]
    (f : R →+* K) (hf : Function.Injective f)
    (A : Matrix ι α R) (B : α → R) (j : ι → α) (c : ι → K)
    (h : ∀ a, f (B a) = ∑ i, c i * f (A i a)) :
    ∃ C : ι → R, ∀ a, (A.submatrix id j).det * B a = ∑ i, C i * A i a := by
  classical
  let M := A.submatrix id j
  let N := M.map f
  let C := (fun i => B (j i)) ᵥ* M.adjugate
  refine ⟨C, ?_⟩
  have hrow : (fun i => f (B (j i))) = c ᵥ* N := by
    funext i
    exact h (j i)
  have hC : (fun i => f (C i)) = (fun i => f (B (j i))) ᵥ* N.adjugate := by
    funext i
    change f (∑ k, B (j k) * M.adjugate k i) =
      ∑ k, f (B (j k)) * N.adjugate k i
    rw [map_sum]
    apply Finset.sum_congr rfl
    intro k _
    rw [map_mul]
    have he : f (M.adjugate k i) = N.adjugate k i := by
      exact congrFun (congrFun (f.map_adjugate M) k) i
    rw [he]
  have hC' : (fun i => f (C i)) = N.det • c := by
    rw [hC, hrow, Matrix.vecMul_vecMul, Matrix.mul_adjugate, Matrix.vecMul_smul,
      Matrix.vecMul_one]
  intro a
  apply hf
  rw [map_mul, map_sum, f.map_det, h a, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [map_mul]
  have he := congrFun hC' i
  change f (C i) = N.det * c i at he
  change N.det * (c i * f (A i a)) = f (C i) * f (A i a)
  rw [he, mul_assoc]

#print axioms clear_row_span
end CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.ObservabilityBound.Internal.ClearedMinorCertificate
namespace CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.ObservabilityBound
open scoped BigOperators
open Polynomial Matrix
variable {K : Type*} [Field K] [CharZero K]
abbrev Frac (K : Type*) [Field K] := FractionRing K[X]

/-- Abstract observation-minor bound: if every positive index up to S has
a backward polynomial observation in the rational forward span, nonzero
on a vector killing all the forward rows, then S is bounded by the sum
of the forward row degrees. -/
theorem finite_zero_bound {α : Type*} [Fintype α] (s S : ℕ)
    (A : Matrix (Fin s) α K[X]) (d : Fin s → ℕ)
    (hdegree : ∀ i a, (A i a).natDegree ≤ d i)
    (hli : LinearIndependent (Frac K)
      (A.map (algebraMap K[X] (Frac K))).row)
    (hback : ∀ L : ℕ, 1 ≤ L → L ≤ S →
      ∃ (B : α → K[X]) (w : α → K),
        (fun a => algebraMap K[X] (Frac K) (B a)) ∈
          Submodule.span (Frac K) (Set.range (A.map (algebraMap K[X] (Frac K))).row) ∧
        (∀ i, ∑ a, (A i a).eval (L:K) * w a = 0) ∧
        (∑ a, (B a).eval (L:K) * w a) ≠ 0) :
    S ≤ ∑ i, d i := by
  classical
  let f := algebraMap K[X] (Frac K)
  obtain ⟨j, _, hj⟩ := Internal.MinorCertificate.exists_nonzero_column_minor s (A.map f) hli
  let Δ := (A.submatrix id j).det
  have hΔ : Δ ≠ 0 := by
    intro hzero
    apply hj
    have he : (A.map f).submatrix id j = (A.submatrix id j).map f := rfl
    rw [he]
    change (f.mapMatrix (A.submatrix id j)).det = 0
    rw [← f.map_det]
    change f Δ = 0
    rw [hzero, map_zero]
  have hd : Δ.natDegree ≤ ∑ i, d i :=
    Internal.SpecializationCertificate.det_natDegree_le_rows _ d (fun i k => hdegree i (j k))
  apply (Internal.SpecializationCertificate.natDegree_ge_of_integer_zeros Δ S hΔ ?_).trans hd
  intro L hL hLS
  obtain ⟨B,w,hB,hR,hNZ⟩ := hback L hL hLS
  obtain ⟨c,hc⟩ := (Submodule.mem_span_range_iff_exists_fun (Frac K)).mp hB
  have hc' : ∀ a, f (B a) = ∑ i, c i * f (A i a) := by
    intro a
    have he := congrFun hc a
    simpa [f, Matrix.row, Pi.smul_apply, smul_eq_mul] using he.symm
  obtain ⟨C,hC⟩ := Internal.ClearedMinorCertificate.clear_row_span f (IsFractionRing.injective _ _) A B j c hc'
  exact Internal.SpecializationCertificate.minor_eval_zero Δ B A C hC (L:K) w hR hNZ

#print axioms finite_zero_bound
end CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.ObservabilityBound

namespace CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.ObservabilityCertificate
variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
variable [FiniteDimensional K V]

/-- Any sequence of vectors in finite dimension has a first dependent
prefix; its final vector lies in the preceding independent span. -/
theorem exists_dependent_prefix (r : ℕ → V) :
    ∃ s : ℕ, s ≤ Module.finrank K V ∧
      LinearIndependent K (fun i : Fin s => r (i:ℕ)) ∧
      r s ∈ Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ))) := by
  classical
  by_contra! hnone
  have hind : ∀ s : ℕ, s ≤ Module.finrank K V+1 →
      LinearIndependent K (fun i : Fin s => r (i:ℕ)) := by
    intro s
    induction s with
    | zero =>
      intro _
      exact linearIndependent_empty_type
    | succ s ih =>
      intro hsd
      have hpre := ih (by omega)
      apply linearIndependent_finSucc'.mpr
      constructor
      · change LinearIndependent K (fun i : Fin s => r (Fin.init id i : ℕ))
        simpa only [Fin.init, id_eq, Fin.val_castSucc] using hpre
      · change r s ∉ Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ)))
        exact hnone s (by omega) hpre
  have h := (hind (Module.finrank K V+1) (by omega)).fintype_card_le_finrank
  simp at h

/-- A finite linearly independent semilinear orbit span is invariant as
soon as the next iterate lies in the span. This is the generic row-space
step of the tensor observability proof. -/
theorem orbit_span_map_eq (σ : K ≃+* K) [RingHomSurjective σ.toRingHom] (T : V →ₛₗ[σ.toRingHom] V)
    (hT : Function.Injective T) (r : ℕ → V) (s : ℕ)
    (hstep : ∀ j, T (r j) = r (j+1))
    (hLI : LinearIndependent K (fun i : Fin s => r (i:ℕ)))
    (hlast : r s ∈ Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ)))) :
    (Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ)))).map T =
      Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ))) := by
  have hLI' : LinearIndependent K (fun i : Fin s => r ((i:ℕ)+1)) := by
    have h := hLI.map_of_surjective_injectiveₛ σ T.toAddMonoidHom σ.surjective hT
      (fun c v => T.map_smulₛₗ c v)
    have he : (T.toAddMonoidHom ∘ fun i : Fin s => r (i:ℕ)) =
        (fun i : Fin s => r ((i:ℕ)+1)) := by
      funext i
      exact hstep i
    rw [he] at h
    exact h
  have hle : Submodule.span K (Set.range (fun i : Fin s => r ((i:ℕ)+1))) ≤
      Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ))) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i,rfl⟩
    by_cases h : (i:ℕ)+1<s
    · exact Submodule.subset_span ⟨⟨(i:ℕ)+1,h⟩,rfl⟩
    · have he : (i:ℕ)+1=s := by omega
      change r ((i:ℕ)+1) ∈ _
      rw [he]
      exact hlast
  have heq := Submodule.eq_of_le_of_finrank_le hle (by
    rw [finrank_span_eq_card hLI, finrank_span_eq_card hLI'])
  rw [Submodule.map_span]
  have himg : (⇑T) '' Set.range (fun i : Fin s => r (i:ℕ)) =
      Set.range (fun i : Fin s => r ((i:ℕ)+1)) := by
    ext w
    constructor
    · rintro ⟨u, ⟨i,rfl⟩, rfl⟩
      exact ⟨i,(hstep i).symm⟩
    · rintro ⟨i,rfl⟩
      exact ⟨r i,⟨i,rfl⟩,hstep i⟩
  rw [himg]
  exact heq

/-- Invariance and injectivity give backward membership, which is the
part needed for the backward observation row. -/
theorem mem_of_map_mem_orbit_span (σ : K ≃+* K) [RingHomSurjective σ.toRingHom] (T : V →ₛₗ[σ.toRingHom] V)
    (hT : Function.Injective T) (r : ℕ → V) (s : ℕ)
    (hstep : ∀ j, T (r j) = r (j+1))
    (hLI : LinearIndependent K (fun i : Fin s => r (i:ℕ)))
    (hlast : r s ∈ Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ))))
    (w : V) (hw : T w ∈ Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ)))) :
    w ∈ Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ))) := by
  rw [← orbit_span_map_eq σ T hT r s hstep hLI hlast] at hw
  obtain ⟨v, hv, he⟩ := Submodule.mem_map.mp hw
  exact hT he ▸ hv

#print axioms exists_dependent_prefix
#print axioms orbit_span_map_eq
#print axioms mem_of_map_mem_orbit_span
end CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.ObservabilityCertificate
namespace CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound
open scoped BigOperators
open Polynomial Matrix
variable {K : Type*} [Field K] [CharZero K]
abbrev Frac (K : Type*) [Field K] := FractionRing K[X]

/-- A polynomial transition recurrence with nonzero initial observation,
all later observations zero, and invertible prefix cannot have an
arbitrarily long invertible prefix. -/
theorem zero_tail_bound {ι : Type*} [Fintype ι] [DecidableEq ι]
    (U : Matrix ι ι K[X]) (e : ι → K[X]) (W : ℕ → ι → K) (c : ℕ → K)
    (d S : ℕ)
    (hU : ∀ a b, (U a b).natDegree ≤ d)
    (he : ∀ a, (e a).natDegree = 0)
    (hInv : ∃ V : Matrix ι ι (Frac K),
      U.map (algebraMap K[X] (Frac K)) * V = 1)
    (hstep : ∀ L : ℕ,
      (U.map (Polynomial.evalRingHom (L:K))) *ᵥ W L = c L • W (L+1))
    (hdet : ∀ L : ℕ, L<S → (U.map (Polynomial.evalRingHom (L:K))).det ≠ 0)
    (h0 : (fun i => (e i).eval 0) ⬝ᵥ W 0 ≠ 0)
    (hzero : ∀ L : ℕ, 1≤L → (fun i => (e i).eval (L:K)) ⬝ᵥ W L = 0) :
    ∃ s : ℕ, s ≤ Fintype.card ι ∧ S ≤ ∑ i : Fin s, d * (i:ℕ) := by
  classical
  let f := algebraMap K[X] (Frac K)
  let σ := Internal.BackwardRows.Internal.RationalObservationRows.shift (1:K)
  letI : RingHomSurjective σ.toRingHom := ⟨σ.surjective⟩
  let T := Internal.BackwardRows.Internal.RationalObservationRows.rowShift (U.map f)
  let r : ℕ → ι → Frac K := fun j a => f (Internal.BackwardRows.Internal.RationalObservationRows.rows U e j a)
  obtain ⟨V,hV⟩ := hInv
  have hT : Function.Injective T :=
    Internal.BackwardRows.Internal.RationalObservationRows.rowShift_injective (U.map f) V hV
  have hrStep : ∀ j, T (r j) = r (j+1) :=
    Internal.BackwardRows.Internal.RationalObservationRows.rows_shift U e
  obtain ⟨s,hs,hli,hlast⟩ := Internal.ObservabilityCertificate.exists_dependent_prefix (K := Frac K) r
  have hs' : s ≤ Fintype.card ι := by simpa using hs
  let span := Submodule.span (Frac K) (Set.range (fun i : Fin s => r (i:ℕ)))
  have hbase : r 0 ∈ span := by
    by_cases h : s=0
    · simpa [h, span] using hlast
    · exact Submodule.subset_span ⟨⟨0,Nat.pos_of_ne_zero h⟩,rfl⟩
  have hback : ∀ j, (fun a => f (Internal.BackwardRows.backRows U e j a)) ∈ span := by
    intro j
    induction j with
    | zero => exact hbase
    | succ j ih =>
      have hsMem : T (fun a => f (Internal.BackwardRows.backRows U e (j+1) a)) ∈ span := by
        rw [Internal.BackwardRows.adjugate_back_step]
        exact span.smul_mem (f U.det) ih
      exact Internal.ObservabilityCertificate.mem_of_map_mem_orbit_span σ T hT r s hrStep hli hlast
        (fun a => f (Internal.BackwardRows.backRows U e (j+1) a)) hsMem
  let A : Matrix (Fin s) ι K[X] := fun i a =>
    Internal.BackwardRows.Internal.RationalObservationRows.rows U e (i:ℕ) a
  have hdeg : ∀ i a, (A i a).natDegree ≤ d*(i:ℕ) :=
    fun i a => Internal.BackwardRows.Internal.RationalObservationRows.row_degree_bound U e d hU he i a
  have hli' : LinearIndependent (Frac K) (A.map f).row := hli
  refine ⟨s,hs',Internal.ObservabilityBound.finite_zero_bound s S A (fun i => d*(i:ℕ)) hdeg hli' ?_⟩
  intro L hL hLS
  refine ⟨Internal.BackwardRows.backRows U e L, W L, hback L, ?_, ?_⟩
  · intro i
    exact Internal.BackwardRows.forward_zero U e W c hstep hzero (i:ℕ) L hL
  · exact Internal.BackwardRows.backwards_nonzero U e W c L
      (fun j hj => hstep j) (fun j hj => hdet j (by omega)) h0

#print axioms zero_tail_bound
end CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound

open scoped BigOperators
namespace CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.TensorCertificate

section ProductState
variable {ι α K : Type*} [Fintype ι] [Fintype α] [DecidableEq ι] [DecidableEq α] [CommSemiring K]

noncomputable def tensorMatrix (M : ι → Matrix α α K) :
    Matrix (ι → α) (ι → α) K :=
  fun a b => ∏ i, M i (a i) (b i)

noncomputable def tensorVector (v : ι → α → K) : (ι → α) → K :=
  fun a => ∏ i, v i (a i)

theorem tensor_mulVec (M : ι → Matrix α α K) (v : ι → α → K) :
    (tensorMatrix M).mulVec (tensorVector v) =
      tensorVector (fun i => (M i).mulVec (v i)) := by
  classical
  funext a
  change (∑ b : ι → α, (∏ i, M i (a i) (b i)) * (∏ i, v i (b i))) =
    ∏ i, ∑ j : α, M i (a i) j * v i j
  rw [Fintype.prod_sum]
  apply Finset.sum_congr rfl
  intro b _
  rw [Finset.prod_mul_distrib]

theorem tensor_mul (M N : ι → Matrix α α K) :
    tensorMatrix M * tensorMatrix N = tensorMatrix (fun i => M i * N i) := by
  classical
  ext a b
  change (∑ z : ι → α, (∏ i, M i (a i) (z i)) * (∏ i, N i (z i) (b i))) =
    ∏ i, ∑ j : α, M i (a i) j * N i j (b i)
  rw [Fintype.prod_sum]
  apply Finset.sum_congr rfl
  intro z _
  rw [Finset.prod_mul_distrib]

/-- The tensor product of identity matrices is the identity matrix. -/
theorem tensorMatrix_one :
    tensorMatrix (fun _ : ι => (1 : Matrix α α K)) = 1 := by
  classical
  ext a b
  change (∏ i, (1 : Matrix α α K) (a i) (b i)) =
    (1 : Matrix (ι → α) (ι → α) K) a b
  by_cases hab : a = b
  · subst b
    simp
  · have hdiff : ∃ i, a i ≠ b i := by
      by_contra hn
      apply hab
      funext i
      exact not_not.mp (not_exists.mp hn i)
    rcases hdiff with ⟨i, hi⟩
    have hzero : (1 : Matrix α α K) (a i) (b i) = 0 := by
      simp [hi]
    rw [Finset.prod_eq_zero (Finset.mem_univ i) hzero]
    simp [hab]

/-- A coordinatewise left inverse induces a left inverse of the tensor matrix. -/
theorem tensor_mul_left_inverse
    (M N : ι → Matrix α α K)
    (h : ∀ i, N i * M i = 1) :
    tensorMatrix N * tensorMatrix M = 1 := by
  rw [tensor_mul]
  have hfun : (fun i => N i * M i) =
      (fun _ : ι => (1 : Matrix α α K)) := by
    funext i
    exact h i
  rw [hfun]
  exact tensorMatrix_one

/-- A coordinatewise right inverse induces a right inverse of the tensor matrix. -/
theorem tensor_mul_right_inverse
    (M N : ι → Matrix α α K)
    (h : ∀ i, M i * N i = 1) :
    tensorMatrix M * tensorMatrix N = 1 := by
  rw [tensor_mul]
  have hfun : (fun i => M i * N i) =
      (fun _ : ι => (1 : Matrix α α K)) := by
    funext i
    exact h i
  rw [hfun]
  exact tensorMatrix_one

theorem tensor_mulVec_common_scalar (M : ι → Matrix α α K)
    (v w : ι → α → K) (scl : K)
    (h : ∀ i, (M i).mulVec (v i) = scl • w i) :
    (tensorMatrix M).mulVec (tensorVector v) =
      scl ^ Fintype.card ι • tensorVector w := by
  rw [tensor_mulVec]
  funext a
  simp [tensorVector, h, Finset.prod_mul_distrib]
end ProductState

section Observation
variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

theorem span_observations_zero
    (S : Set (V →ₗ[K] K)) (x : V)
    (h : ∀ l ∈ S, l x = 0)
    (l : V →ₗ[K] K) (hl : l ∈ Submodule.span K S) : l x = 0 := by
  let ev : (V →ₗ[K] K) →ₗ[K] K :=
    { toFun := fun f => f x
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have hs : Submodule.span K S ≤ LinearMap.ker ev := by
    apply Submodule.span_le.mpr
    intro f hf
    exact h f hf
  exact hs hl
end Observation

section ZeroRun
variable {K : Type*} [Field K]

theorem no_full_zero_run (d : ℕ) (hd : 0 < d)
    (g b : ℕ → K) (h0 : g 0 = 1)
    (hzero : ∀ j : ℕ, 0 < j → j ≤ d → g j = 0)
    (hb : b (d-1) ≠ 0)
    (hrec : (∑ j ∈ Finset.range d, b j * g (d-1-j)) = 0) :
    False := by
  have hs : (∑ j ∈ Finset.range d, b j * g (d-1-j)) = b (d-1) := by
    calc
      _ = b (d-1) * g (d-1-(d-1)) := by
        apply Finset.sum_eq_single (d-1)
        · intro j hj hne
          have hj' := Finset.mem_range.mp hj
          have hpos : 0 < d-1-j := by omega
          have hle : d-1-j ≤ d := by omega
          rw [hzero _ hpos hle, mul_zero]
        · intro hn
          exact False.elim (hn (Finset.mem_range.mpr (by omega)))
      _ = b (d-1) := by simp [h0]
  exact hb (hs.symm.trans hrec)
end ZeroRun

#print axioms tensor_mulVec
#print axioms tensor_mul
#print axioms tensor_mulVec_common_scalar
#print axioms span_observations_zero
#print axioms no_full_zero_run
end CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound.Internal.TensorCertificate

namespace CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound
open scoped BigOperators
open Polynomial Matrix
variable {K : Type*} [Field K] [CharZero K]

/-- Tensoring polynomial-degree-one companion states gives the generic
exponential-in-label-count deficiency estimate. All arithmetic is exact. -/
theorem tensor_zero_tail_bound {ι α : Type*} [Fintype ι] [DecidableEq ι]
    [Fintype α] [DecidableEq α] (a0 : α)
    (U : ι → Matrix α α K[X]) (v : ℕ → ι → α → K) (c : ℕ → K) (S : ℕ)
    (hU : ∀ i a b, (U i a b).natDegree ≤ 1)
    (hInv : ∀ i, ∃ V : Matrix α α (Frac K),
      (U i).map (algebraMap K[X] (Frac K)) * V = 1)
    (hInv_eval : ∀ L : ℕ, L<S → ∀ i, ∃ V : Matrix α α K,
      (U i).map (Polynomial.evalRingHom (L:K)) * V = 1)
    (hstep : ∀ L : ℕ, ∀ i,
      (U i).map (Polynomial.evalRingHom (L:K)) *ᵥ v L i = c L • v (L+1) i)
    (h0 : (∏ i, v 0 i a0) ≠ 0)
    (hzero : ∀ L : ℕ, 1≤L → (∏ i, v L i a0)=0) :
    ∃ s : ℕ, s ≤ (Fintype.card α)^(Fintype.card ι) ∧
      S ≤ ∑ j : Fin s, Fintype.card ι * (j:ℕ) := by
  classical
  let M := Internal.TensorCertificate.tensorMatrix U
  let W := fun j => Internal.TensorCertificate.tensorVector (v j)
  let e : (ι → α) → K[X] := fun a => if a = fun _ => a0 then 1 else 0
  have hMapFrac : M.map (algebraMap K[X] (Frac K)) =
      Internal.TensorCertificate.tensorMatrix (fun i => (U i).map (algebraMap K[X] (Frac K))) := by
    ext a b
    change (algebraMap K[X] (Frac K)) (∏ i, U i (a i) (b i)) = _
    exact map_prod _ _ _
  have hMapEval (L : ℕ) : M.map (Polynomial.evalRingHom (L:K)) =
      Internal.TensorCertificate.tensorMatrix (fun i => (U i).map (Polynomial.evalRingHom (L:K))) := by
    ext a b
    change (Polynomial.evalRingHom (L:K)) (∏ i, U i (a i) (b i)) = _
    exact map_prod _ _ _
  have hdeg : ∀ a b, (M a b).natDegree ≤ Fintype.card ι := by
    intro a b
    change (∏ i, U i (a i) (b i)).natDegree ≤ _
    calc
      _ ≤ ∑ i, (U i (a i) (b i)).natDegree := Polynomial.natDegree_prod_le _ _
      _ ≤ ∑ _ : ι, 1 := Finset.sum_le_sum (fun i _ => hU i (a i) (b i))
      _ = _ := by simp
  have he : ∀ a, (e a).natDegree = 0 := by
    intro a
    by_cases h : a = fun _ => a0 <;> simp [e,h]
  have hInv' : ∃ V : Matrix (ι → α) (ι → α) (Frac K),
      M.map (algebraMap K[X] (Frac K)) * V = 1 := by
    choose V hV using hInv
    refine ⟨Internal.TensorCertificate.tensorMatrix V, ?_⟩
    rw [hMapFrac]
    exact Internal.TensorCertificate.tensor_mul_right_inverse _ _ hV
  have hdet : ∀ L : ℕ, L<S → (M.map (Polynomial.evalRingHom (L:K))).det ≠ 0 := by
    intro L hL
    choose V hV using hInv_eval L hL
    have hprod := Internal.TensorCertificate.tensor_mul_right_inverse _ _ hV
    rw [← hMapEval L] at hprod
    have hd := congrArg Matrix.det hprod
    rw [Matrix.det_mul, Matrix.det_one] at hd
    exact left_ne_zero_of_mul_eq_one hd
  have hstep' : ∀ L : ℕ,
      M.map (Polynomial.evalRingHom (L:K)) *ᵥ W L =
        c L ^ Fintype.card ι • W (L+1) := by
    intro L
    rw [hMapEval L]
    exact Internal.TensorCertificate.tensor_mulVec_common_scalar _ _ _ _ (hstep L)
  have hobs (L : ℕ) :
      (fun i => (e i).eval (L:K)) ⬝ᵥ W L = ∏ i, v L i a0 := by
    change (∑ a, (e a).eval (L:K) * W L a) = _
    rw [Finset.sum_eq_single (fun _ => a0)]
    · simp [e,W,Internal.TensorCertificate.tensorVector]
    · intro a ha hne
      simp [e,hne]
    · simp
  have hobs0 : (fun i => (e i).eval 0) ⬝ᵥ W 0 ≠ 0 := by
    have hz := hobs 0
    simp only [Nat.cast_zero] at hz
    rw [hz]
    exact h0
  obtain ⟨s,hs,hbound⟩ := zero_tail_bound M e W (fun L => c L ^ Fintype.card ι)
    (Fintype.card ι) S hdeg he hInv' hstep' hdet hobs0
    (fun L hL => by rw [hobs]; exact hzero L hL)
  exact ⟨s, by simpa [Fintype.card_fun] using hs, hbound⟩

#print axioms tensor_zero_tail_bound
end CasasAlvero.CACompanionStateBound.Internal.PolynomialRecurrenceBound
open scoped BigOperators
open Matrix
namespace CasasAlvero.CACompanionStateBound.Internal.CompanionInvertibility
variable {K : Type*} [Field K]

/-- First row arbitrary; subdiagonal constant c, all other rows zero. -/
def companion (d : ℕ) (a : Fin (d+1) → K) (c : K) :
    Matrix (Fin (d+1)) (Fin (d+1)) K :=
  fun i j => Fin.cases (a j) (fun k : Fin d => if j = k.castSucc then c else 0) i

theorem companion_first {d : ℕ} (a : Fin (d+1) → K) (c : K) (v : Fin (d+1) → K) :
    (companion d a c *ᵥ v) 0 = ∑ j, a j * v j := by
  simp [companion, Matrix.mulVec, dotProduct]

theorem companion_succ {d : ℕ} (a : Fin (d+1) → K) (c : K)
    (v : Fin (d+1) → K) (i : Fin d) :
    (companion d a c *ᵥ v) i.succ = c * v i.castSucc := by
  classical
  simp [companion, Matrix.mulVec, dotProduct, apply_ite]

theorem companion_ker_zero {d : ℕ} (a : Fin (d+1) → K) (c : K)
    (ha : a (Fin.last d) ≠ 0) (hc : c ≠ 0) (v : Fin (d+1) → K)
    (h : companion d a c *ᵥ v = 0) : v = 0 := by
  have hprev : ∀ i : Fin d, v i.castSucc = 0 := by
    intro i
    have hi := congrFun h i.succ
    rw [companion_succ] at hi
    exact (mul_eq_zero.mp hi).resolve_left hc
  have ht := congrFun h (0 : Fin (d+1))
  rw [companion_first, Fin.sum_univ_castSucc] at ht
  simp [hprev] at ht
  have hl := ht.resolve_left ha
  funext i
  refine Fin.lastCases hl (fun j => hprev j) i

theorem companion_isUnit {d : ℕ} (a : Fin (d+1) → K) (c : K)
    (ha : a (Fin.last d) ≠ 0) (hc : c ≠ 0) :
    IsUnit (companion d a c) := by
  apply Matrix.mulVec_injective_iff_isUnit.mp
  intro x y h
  have hz : companion d a c *ᵥ (x-y) = 0 := by
    rw [Matrix.mulVec_sub, h, sub_self]
  exact sub_eq_zero.mp (companion_ker_zero a c ha hc (x-y) hz)

#print axioms companion_first
#print axioms companion_succ
#print axioms companion_ker_zero
#print axioms companion_isUnit
end CasasAlvero.CACompanionStateBound.Internal.CompanionInvertibility
namespace CasasAlvero.CACompanionStateBound
open scoped BigOperators
open Polynomial Matrix
variable {K : Type*} [Field K] [CharZero K]
abbrev Frac (K : Type*) [Field K] := FractionRing K[X]

/-- Numerator of the companion matrix for the rational coefficient recurrence. -/
noncomputable def polyComp (d : ℕ) (a b : Fin (d+1) → K) :
    Matrix (Fin (d+1)) (Fin (d+1)) K[X] :=
  fun i j => Fin.cases
    (C (b j + (j.val : K)*a j) - X*C (a j))
    (fun k : Fin d => if j=k.castSucc then X+1 else 0) i

theorem polyComp_map {L : Type*} [Field L] (f : K[X] →+* L)
    (d : ℕ) (a b : Fin (d+1) → K) :
    (polyComp d a b).map f =
      Internal.CompanionInvertibility.companion d
        (fun j => f (C (b j + (j.val:K)*a j) - X*C (a j))) (f (X+1)) := by
  classical
  ext i j
  refine Fin.cases ?_ (fun k => ?_) i
  · rfl
  · simp [polyComp, Internal.CompanionInvertibility.companion]
    split <;> simp_all

theorem polyComp_degree (d : ℕ) (a b : Fin (d+1) → K) (i j : Fin (d+1)) :
    ((polyComp d a b) i j).natDegree ≤ 1 := by
  classical
  refine Fin.cases ?_ (fun k => ?_) i
  · change (C (b j + (j.val:K)*a j) - X*C (a j)).natDegree ≤ 1
    calc
      _ ≤ max (C (b j + (j.val:K)*a j)).natDegree (X*C (a j)).natDegree :=
        Polynomial.natDegree_sub_le _ _
      _ ≤ 1 := by
        apply max_le
        · rw [Polynomial.natDegree_C]; omega
        · exact (Polynomial.natDegree_mul_le).trans (by rw [Polynomial.natDegree_X, Polynomial.natDegree_C])
  · change (if j=k.castSucc then (X+1:K[X]) else 0).natDegree ≤ 1
    split
    · exact (Polynomial.natDegree_add_le _ _).trans (by simp)
    · simp

theorem polyComp_generic_unit (d : ℕ) (a b : Fin (d+1) → K)
    (ha : a (Fin.last d) ≠ 0) :
    IsUnit ((polyComp d a b).map (algebraMap K[X] (Frac K))) := by
  rw [polyComp_map]
  apply Internal.CompanionInvertibility.companion_isUnit
  · apply (map_ne_zero_iff _ (IsFractionRing.injective _ _)).2
    intro h
    have hc := congrArg (fun P : K[X] => P.coeff 1) h
    simp [Polynomial.coeff_X_mul] at hc
    exact ha hc
  · apply (map_ne_zero_iff _ (IsFractionRing.injective _ _)).2
    simpa only [Polynomial.C_1] using (Polynomial.X_add_C_ne_zero (1:K))

theorem polyComp_eval_unit (d N k : ℕ) (a b : Fin (d+1) → K)
    (ha : a (Fin.last d) ≠ 0) (hb : b (Fin.last d)=(N:K)*a (Fin.last d))
    (hk : k<N+d) :
    IsUnit ((polyComp d a b).map (Polynomial.evalRingHom (k:K))) := by
  rw [polyComp_map]
  apply Internal.CompanionInvertibility.companion_isUnit
  · have he : (Polynomial.evalRingHom (k:K))
        (C (b (Fin.last d) + ((Fin.last d).val:K)*a (Fin.last d)) - X*C (a (Fin.last d))) =
        ((N:K)+(d:K)-(k:K))*a (Fin.last d) := by
      simp [hb]
      ring
    rw [he]
    apply mul_ne_zero _ ha
    have hk' : (k:K) ≠ ((N+d:ℕ):K) := by
      intro h
      exact (by omega : k ≠ N+d) (Nat.cast_injective h)
    push_cast at hk'
    exact sub_ne_zero.mpr (Ne.symm hk')
  · simp
    exact_mod_cast Nat.succ_ne_zero k

/-- Shifted coefficient state with zero padding for negative indices. -/
def coeffState (d : ℕ) (g : ℕ → K) (k : ℕ) (j : Fin (d+1)) : K :=
  if j.val ≤ k then g (k-j.val) else 0

theorem coeffState_first (d : ℕ) (g : ℕ → K) (k : ℕ) :
    coeffState d g k 0 = g k := by simp [coeffState]

theorem coeffState_succ (d : ℕ) (g : ℕ → K) (k : ℕ) (j : Fin d) :
    coeffState d g (k+1) j.succ = coeffState d g k j.castSucc := by
  unfold coeffState
  simp only [Fin.val_succ, Fin.val_castSucc]
  by_cases h : j.val≤k
  · rw [if_pos (by omega : j.val+1≤k+1), if_pos h]
    congr 1
    omega
  · rw [if_neg (by omega : ¬ j.val+1≤k+1), if_neg h]

theorem polyComp_state_step (d : ℕ) (a b : Fin (d+1) → K) (g : ℕ → K) (k : ℕ)
    (hr : ((k+1:ℕ):K)*g (k+1) =
      ∑ j, (b j-((k:K)-(j.val:K))*a j)*coeffState d g k j) :
    (polyComp d a b).map (Polynomial.evalRingHom (k:K)) *ᵥ coeffState d g k =
      ((k+1:ℕ):K) • coeffState d g (k+1) := by
  rw [polyComp_map]
  funext i
  refine Fin.cases ?_ (fun j => ?_) i
  · rw [Internal.CompanionInvertibility.companion_first]
    change (∑ j, _ * coeffState d g k j) = ((k+1:ℕ):K) * coeffState d g (k+1) 0
    rw [coeffState_first, hr]
    apply Finset.sum_congr rfl
    intro j _
    congr 1
    change (C (b j + (j.val:K)*a j) - X*C (a j)).eval (k:K) =
      b j-((k:K)-(j.val:K))*a j
    rw [Polynomial.eval_sub, Polynomial.eval_C, Polynomial.eval_mul, Polynomial.eval_X,
      Polynomial.eval_C]
    ring
  · rw [Internal.CompanionInvertibility.companion_succ]
    change _ * coeffState d g k j.castSucc =
      ((k+1:ℕ):K) * coeffState d g (k+1) j.succ
    rw [coeffState_succ]
    simp

/-- The exact coefficient recurrence, invertible prefix, and product
zero-cover give the finite-dimensional deficiency estimate. This is
the application-ready form of the observability theorem. -/
theorem coefficient_zero_cover_bound {ι : Type*} [Fintype ι] [DecidableEq ι]
    (d S : ℕ) (a b : ι → Fin (d+1) → K) (N : ι → ℕ) (g : ι → ℕ → K)
    (ha : ∀ i, a i (Fin.last d) ≠ 0)
    (hb : ∀ i, b i (Fin.last d) = (N i : K)*a i (Fin.last d))
    (hS : ∀ i, S≤N i+d)
    (hr : ∀ i k, ((k+1:ℕ):K)*g i (k+1) =
      ∑ j, (b i j-((k:K)-(j.val:K))*a i j)*coeffState d (g i) k j)
    (h0 : ∀ i, g i 0 = 1)
    (hzero : ∀ k : ℕ, 1≤k → (∏ i, g i k)=0) :
    ∃ s : ℕ, s≤(d+1)^(Fintype.card ι) ∧
      S ≤ ∑ j : Fin s, Fintype.card ι*(j:ℕ) := by
  classical
  let U := fun i => polyComp d (a i) (b i)
  let v := fun k i => coeffState d (g i) k
  obtain ⟨s,hs,hbound⟩ :=
    Internal.PolynomialRecurrenceBound.tensor_zero_tail_bound (0 : Fin (d+1))
      U v (fun k => ((k+1:ℕ):K)) S
      (fun i l j => polyComp_degree d (a i) (b i) l j)
      (fun i => (polyComp_generic_unit d (a i) (b i) (ha i)).exists_right_inv)
      (fun k hk i => (polyComp_eval_unit d (N i) k (a i) (b i) (ha i) (hb i) (lt_of_lt_of_le hk (hS i))).exists_right_inv)
      (fun k i => polyComp_state_step d (a i) (b i) (g i) k (hr i k))
      (by simp [v,coeffState_first,h0])
      (fun k hk => by simpa [v,coeffState_first] using hzero k hk)
  exact ⟨s,by simpa using hs,hbound⟩

#print axioms coefficient_zero_cover_bound
end CasasAlvero.CACompanionStateBound
open scoped BigOperators
open Polynomial
namespace CasasAlvero.CACompanionStateBound.Internal.LogRecurrenceToState
variable {K : Type*} [Field K]

/-- Convert a logarithmic derivative identity to the companion recurrence
with natural-index zero padding and finite memory. -/
theorem recurrence_from_log (A B G : K[X]) (d k : ℕ)
    (h : A*G.derivative=B*G) (hA0 : A.coeff 0=1)
    (hA : A.natDegree≤d+1) (hB : B.natDegree≤d) :
    ((k+1:ℕ):K)*G.coeff (k+1) =
      ∑ j : Fin (d+1), (B.coeff j.val - ((k:K)-(j.val:K))*A.coeff (j.val+1)) *
        (if j.val≤k then G.coeff (k-j.val) else 0) := by
  classical
  have hc := congrArg (fun P : K[X] => P.coeff k) h
  simp only [Polynomial.coeff_mul, Polynomial.coeff_derivative, Nat.cast_add, Nat.cast_one] at hc
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ
    (fun j l => A.coeff j * (G.coeff (l+1) * ((l:K)+1))) k,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ
    (fun j l => B.coeff j * G.coeff l) k] at hc
  rw [Finset.sum_range_succ'] at hc
  have hp : (∑ j ∈ Finset.range k,
      A.coeff (j+1) * (G.coeff (k-(j+1)+1) * (((k-(j+1):ℕ):K)+1))) =
      ∑ j ∈ Finset.range k, ((k:K)-(j:K))*A.coeff (j+1)*G.coeff (k-j) := by
    apply Finset.sum_congr rfl
    intro j hj
    have hj' := Finset.mem_range.mp hj
    have hnat : k-(j+1)+1=k-j := by omega
    have hcst : (((k-(j+1):ℕ):K)+1)=(k:K)-(j:K) := by
      calc
        _ = ((k-(j+1)+1:ℕ):K) := by simp only [Nat.cast_add, Nat.cast_one]
        _ = _ := by rw [hnat, Nat.cast_sub (by omega)]
    rw [hnat,hcst]
    ring
  rw [hp] at hc
  simp only [Nat.sub_zero,hA0,one_mul] at hc
  have hsum :
      ((k+1:ℕ):K)*G.coeff (k+1) =
        ∑ j ∈ Finset.range (k+1),
          (B.coeff j - ((k:K)-(j:K))*A.coeff (j+1))*G.coeff (k-j) := by
    have hT : (∑ j ∈ Finset.range (k+1), ((k:K)-(j:K))*A.coeff (j+1)*G.coeff (k-j)) =
        ∑ j ∈ Finset.range k, ((k:K)-(j:K))*A.coeff (j+1)*G.coeff (k-j) := by
      rw [Finset.sum_range_succ]; simp
    have hsub : (∑ j ∈ Finset.range (k+1), (B.coeff j-((k:K)-(j:K))*A.coeff (j+1))*G.coeff (k-j)) =
        (∑ j ∈ Finset.range (k+1), B.coeff j*G.coeff (k-j)) -
        ∑ j ∈ Finset.range (k+1), ((k:K)-(j:K))*A.coeff (j+1)*G.coeff (k-j) := by
      rw [← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro j _
      ring
    rw [hsub,hT,Nat.cast_add,Nat.cast_one]
    linear_combination hc
  rw [hsum]
  let F : ℕ → K := fun j =>
    (B.coeff j - ((k:K)-(j:K))*A.coeff (j+1))*(if j≤k then G.coeff (k-j) else 0)
  change _ = ∑ j : Fin (d+1), F j.val
  rw [Fin.sum_univ_eq_sum_range]
  have hF (j : ℕ) (hj : k+1≤j ∨ d+1≤j) : F j=0 := by
    rcases hj with hj|hj
    · simp [F, show ¬j≤k by omega]
    · have hBj := Polynomial.coeff_eq_zero_of_natDegree_lt (p := B) (n := j) (by omega)
      have hAj := Polynomial.coeff_eq_zero_of_natDegree_lt (p := A) (n := j+1) (by omega)
      simp [F,hBj,hAj]
  calc
    _ = ∑ j ∈ Finset.range (k+1), F j := by
      apply Finset.sum_congr rfl
      intro j hj
      simp [F,show j≤k by exact Nat.le_of_lt_succ (Finset.mem_range.mp hj)]
    _ = ∑ j ∈ Finset.range (max (k+1) (d+1)), F j := by
      exact Finset.sum_subset (Finset.range_mono (le_max_left _ _))
        (fun j _ hj => hF j (Or.inl (Nat.le_of_not_gt (fun hlt => hj (Finset.mem_range.mpr hlt)))))
    _ = ∑ j ∈ Finset.range (d+1), F j := by
      symm
      exact Finset.sum_subset (Finset.range_mono (le_max_right _ _))
        (fun j _ hj => hF j (Or.inr (Nat.le_of_not_gt (fun hlt => hj (Finset.mem_range.mpr hlt)))))
    _ = _ := rfl

#print axioms recurrence_from_log
end CasasAlvero.CACompanionStateBound.Internal.LogRecurrenceToState

namespace CasasAlvero.CACompanionStateBound
open scoped BigOperators
open Polynomial
variable {K : Type*} [Field K] [CharZero K]

/-- The logarithmic derivative identities for the individual translated
root products imply the explicit zero-cover bound. The remaining
application input consists of the elementary degrees and leading terms
of the product/logarithmic numerator. -/
theorem logarithmic_zero_cover_bound {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A B G : ι → K[X]) (N : ι → ℕ) (d S : ℕ)
    (hlog : ∀ i, A i * (G i).derivative = B i * G i)
    (hA0 : ∀ i, (A i).coeff 0=1)
    (hA : ∀ i, (A i).natDegree≤d+1)
    (hB : ∀ i, (B i).natDegree≤d)
    (ha : ∀ i, (A i).coeff (d+1) ≠ 0)
    (hb : ∀ i, (B i).coeff d = (N i:K)*(A i).coeff (d+1))
    (hS : ∀ i, S≤N i+d)
    (hG0 : ∀ i, (G i).coeff 0=1)
    (hzero : ∀ k : ℕ, 1≤k → (∏ i, (G i).coeff k)=0) :
    S ≤ Fintype.card ι * (((d+1)^(Fintype.card ι))*((d+1)^(Fintype.card ι)-1)/2) := by
  classical
  obtain ⟨s,hs,hbound⟩ :=
    coefficient_zero_cover_bound d S
      (fun i j => (A i).coeff (j.val+1))
      (fun i j => (B i).coeff j.val) N
      (fun i k => (G i).coeff k)
      (by simpa using ha) (by simpa using hb) hS
      (fun i k => Internal.LogRecurrenceToState.recurrence_from_log (A i) (B i) (G i) d k
        (hlog i) (hA0 i) (hA i) (hB i))
      hG0 hzero
  let D := (d+1)^(Fintype.card ι)
  calc
    S ≤ ∑ j : Fin s, Fintype.card ι * (j:ℕ) := hbound
    _ = ∑ j ∈ Finset.range s, Fintype.card ι*j := Fin.sum_univ_eq_sum_range _ _
    _ ≤ ∑ j ∈ Finset.range D, Fintype.card ι*j :=
      Finset.sum_le_sum_of_subset (Finset.range_mono hs)
    _ = Fintype.card ι * (D*(D-1)/2) := by
      rw [← Finset.mul_sum, Finset.sum_range_id]
    _ = _ := rfl

#print axioms logarithmic_zero_cover_bound
end CasasAlvero.CACompanionStateBound


open scoped BigOperators
open Polynomial
namespace CasasAlvero.ProductData
variable {K : Type*} [Field K] [CharZero K]
variable {ι : Type*} [DecidableEq ι]

noncomputable def L (c : ι → K) (j : ι) : K[X] := 1+C (c j)*X
noncomputable def A (s : Finset ι) (c : ι → K) : K[X] := ∏ j ∈ s, L c j
noncomputable def G (s : Finset ι) (c : ι → K) (m : ι → ℕ) : K[X] := ∏ j ∈ s, (L c j)^(m j)
noncomputable def B (s : Finset ι) (c : ι → K) (m : ι → ℕ) : K[X] :=
  ∑ j ∈ s, C ((m j:K)*c j) * A (s.erase j) c

theorem L_deg (c : ι → K) (j : ι) (hc : c j ≠ 0) : (L c j).natDegree=1 := by
  unfold L
  rw [add_comm, natDegree_add_one, natDegree_C_mul_X _ hc]

theorem L_ne (c : ι → K) (j : ι) : L c j ≠ 0 := by
  have H : (L c j).coeff 0=1 := by simp [L]
  intro h
  rw [h, coeff_zero] at H
  exact zero_ne_one H

theorem A_deg (s : Finset ι) (c : ι → K) (hc : ∀ j ∈ s, c j ≠ 0) :
    (A s c).natDegree=s.card := by
  unfold A
  rw [natDegree_prod _ _ (fun j _ => L_ne c j)]
  calc
    _ = ∑ j ∈ s, (1:ℕ) := Finset.sum_congr rfl (fun j hj => L_deg c j (hc j hj))
    _ = _ := by simp

theorem G_deg (s : Finset ι) (c : ι → K) (m : ι → ℕ) (hc : ∀ j ∈ s, c j ≠ 0) :
    (G s c m).natDegree=∑ j ∈ s, m j := by
  unfold G
  rw [natDegree_prod _ _ (fun j _ => pow_ne_zero _ (L_ne c j))]
  apply Finset.sum_congr rfl
  intro j hj
  rw [natDegree_pow, L_deg c j (hc j hj), mul_one]

theorem A0 (s : Finset ι) (c : ι → K) : (A s c).coeff 0=1 := by
  simp [A, coeff_zero_prod, L]

theorem G0 (s : Finset ι) (c : ι → K) (m : ι → ℕ) : (G s c m).coeff 0=1 := by
  unfold G L
  simp only [coeff_zero_eq_eval_zero, eval_prod, eval_pow, eval_add, eval_one, eval_mul, eval_C, eval_X, mul_zero, add_zero, one_pow, Finset.prod_const_one]

theorem B_deg (s : Finset ι) (c : ι → K) (m : ι → ℕ) (hc : ∀ j ∈ s, c j ≠ 0) :
    (B s c m).natDegree ≤ s.card-1 := by
  unfold B
  apply natDegree_sum_le_of_forall_le
  intro j hj
  calc
    _ ≤ (C ((m j:K)*c j)).natDegree + (A (s.erase j) c).natDegree := natDegree_mul_le
    _ = s.card-1 := by
      rw [natDegree_C, zero_add, A_deg _ _ (fun b hb => hc b (Finset.mem_of_mem_erase hb)), Finset.card_erase_of_mem hj]

theorem linear_log (c : ι → K) (j : ι) (m : ℕ) :
    L c j * ((L c j)^m).derivative = C ((m:K)*c j)*(L c j)^m := by
  cases m with
  | zero => simp
  | succ m =>
    rw [derivative_pow_succ, show (L c j).derivative=C (c j) by simp [L]]
    rw [pow_succ, C_mul]
    push_cast
    ring

theorem log_identity (s : Finset ι) (c : ι → K) (m : ι → ℕ) :
    A s c * (G s c m).derivative=B s c m * G s c m := by
  unfold G B
  rw [derivative_prod_finset, Finset.mul_sum, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro j hj
  have ha : A s c = A (s.erase j) c * L c j := by
    unfold A
    exact (Finset.prod_erase_mul _ _ hj).symm
  have hg : (∏ b ∈ s, (L c b)^(m b)) =
      (∏ b ∈ s.erase j, (L c b)^(m b)) * (L c j)^(m j) :=
      (Finset.prod_erase_mul _ _ hj).symm
  rw [ha, hg]
  calc
    _ = A (s.erase j) c * (∏ b ∈ s.erase j, (L c b)^(m b)) *
        (L c j * ((L c j)^(m j)).derivative) := by ring
    _ = _ := by rw [linear_log]; ring

theorem B_top (s : Finset ι) (c : ι → K) (m : ι → ℕ)
    (hc : ∀ j ∈ s, c j ≠ 0) (hs : 0<s.card) (hN : 0<∑ j ∈ s, m j) :
    (B s c m).coeff (s.card-1) = ((∑ j ∈ s, m j:ℕ):K)*(A s c).coeff s.card := by
  let N := ∑ j ∈ s, m j
  let aa := A s c
  let bb := B s c m
  let gg := G s c m
  have ha : aa.natDegree=s.card := A_deg s c hc
  have hg : gg.natDegree=N := G_deg s c m hc
  have hb : bb.natDegree ≤ s.card-1 := B_deg s c m hc
  have hd : gg.derivative.natDegree ≤ N-1 := by rw [← hg]; exact natDegree_derivative_le _
  have hlog : aa * gg.derivative=bb*gg := log_identity s c m
  have H := congrArg (fun p : K[X] => p.coeff (s.card + (N-1))) hlog
  change (aa*gg.derivative).coeff (s.card+(N-1))=(bb*gg).coeff (s.card+(N-1)) at H
  rw [coeff_mul_add_eq_of_natDegree_le ha.le hd,
      show s.card+(N-1) = (s.card-1)+N by omega,
      coeff_mul_add_eq_of_natDegree_le hb hg.le, coeff_derivative,
      show N-1+1=N by omega] at H
  have hcast : ((N-1:ℕ):K)+1=(N:K) := by
    calc
      _ = ((N-1+1:ℕ):K) := by rw [Nat.cast_add, Nat.cast_one]
      _ = _ := by rw [show N-1+1=N by omega]
  rw [hcast] at H
  have hgc : gg.coeff N ≠ 0 := by
    rw [← hg, coeff_natDegree]
    apply leadingCoeff_ne_zero.mpr
    intro h
    have hh := G0 s c m
    change gg.coeff 0=1 at hh
    rw [h, coeff_zero] at hh
    exact zero_ne_one hh
  change bb.coeff (s.card-1)=(N:K)*aa.coeff s.card
  apply mul_right_cancel₀ hgc
  calc
    _ = aa.coeff s.card * (gg.coeff N * (N:K)) := H.symm
    _ = _ := by ring

#print axioms B_top
#print axioms log_identity
end CasasAlvero.ProductData


open scoped BigOperators
open Polynomial
namespace CasasAlvero.TaylorCoeff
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

end CasasAlvero.TaylorCoeff

namespace CasasAlvero.CACompanionStateBound
open scoped BigOperators
open Polynomial
variable {K : Type*} [Field K] [CharZero K]

/-- The fixed-root-count deficiency bound, directly for a monic factorized
polynomial and genuine Hasse derivative witness conditions. No observability
or recurrence hypotheses are imposed on the root configuration. -/
theorem factorized_CA_deficiency_bound {ι : Type*} [Fintype ι] [DecidableEq ι]
    (a : ι → K) (m : ι → ℕ) (imax : ι)
    (ha : Function.Injective a) (hm : ∀ i, 0 < m i)
    (hr : 2 ≤ Fintype.card ι) (hmax : ∀ i, m i ≤ m imax)
    (hCA : ∀ j : ℕ, 0 < j → j < ∑ i, m i → ∃ i,
      (Polynomial.hasseDeriv j (∏ i, (X-C (a i))^(m i))).eval (a i)=0) :
    (∑ i, m i)-m imax+(Fintype.card ι-2) ≤
      Fintype.card ι * (((Fintype.card ι-1)^(Fintype.card ι))*
        ((Fintype.card ι-1)^(Fintype.card ι)-1)/2) := by
  classical
  let d := Fintype.card ι-2
  let n := ∑ i, m i
  let s (i : ι) := (Finset.univ : Finset ι).erase i
  let c (i j : ι) := a i-a j
  let N (i : ι) := ∑ j ∈ s i, m j
  let AA (i : ι) := ProductData.A (s i) (c i)
  let BB (i : ι) := ProductData.B (s i) (c i) m
  let GG (i : ι) := ProductData.G (s i) (c i) m
  have hs (i : ι) : (s i).card=d+1 := by
    simp [s,d]
    omega
  have hc (i j : ι) (hj : j ∈ s i) : c i j ≠ 0 := by
    have hji := Finset.ne_of_mem_erase hj
    exact sub_ne_zero.mpr (fun h => hji ((ha h).symm))
  have hN (i : ι) : N i=n-m i := by
    dsimp [N,n,s]
    have he := Finset.sum_erase_add Finset.univ m (Finset.mem_univ i)
    omega
  have hNp (i : ι) : 0<N i := by
    have hh : 0<(s i).card := by rw [hs]; omega
    obtain ⟨j,hj⟩ := Finset.card_pos.mp hh
    have hle : m j ≤ N i := Finset.single_le_sum (fun _ _ => Nat.zero_le _) hj
    exact (hm j).trans_le hle
  have hAA (i : ι) : (AA i).natDegree=d+1 := by
    exact (ProductData.A_deg _ _ (hc i)).trans (hs i)
  have hGG (i : ι) : GG i=∏ j, (1+C (a i-a j)*X)^(m j) := by
    change (∏ j ∈ (Finset.univ : Finset ι).erase i, (1+C (a i-a j)*X)^(m j)) = _
    rw [← Finset.prod_erase_mul Finset.univ (fun j => (1+C (a i-a j)*X)^(m j))
      (Finset.mem_univ i)]
    simp
  have h := logarithmic_zero_cover_bound AA BB GG N d (n-m imax+d)
      (fun i => ProductData.log_identity _ _ _)
      (fun i => ProductData.A0 _ _)
      (fun i => (hAA i).le)
      (fun i => by
        have ht := ProductData.B_deg (s i) (c i) m (hc i)
        rw [hs] at ht
        simpa only [Nat.add_sub_cancel] using ht)
      (fun i => by
        rw [← hAA i, coeff_natDegree]
        exact leadingCoeff_ne_zero.mpr (fun hzero =>
          zero_ne_one (by
            have h0 := ProductData.A0 (s i) (c i)
            change (AA i).coeff 0=1 at h0
            rwa [hzero, coeff_zero] at h0)))
      (fun i => by
        have ht := ProductData.B_top (s i) (c i) m (hc i)
          (by rw [hs]; omega) (hNp i)
        rw [hs] at ht
        simpa only [Nat.add_sub_cancel] using ht)
      (fun i => by rw [hN]; have hm' := hmax i; omega)
      (fun i => ProductData.G0 _ _ _)
      (fun k hk => by
        by_cases hkn : k<n
        · have hkn' : k≤n := hkn.le
          obtain ⟨i,hi⟩ := hCA (n-k) (by omega) (by omega)
          apply Finset.prod_eq_zero (Finset.mem_univ i)
          rw [hGG, TaylorCoeff.factor_coeff_eq_hasse _ _ _ _ hkn']
          exact hi
        · apply Finset.prod_eq_zero (Finset.mem_univ imax)
          apply coeff_eq_zero_of_natDegree_lt
          have hdeg : (GG imax).natDegree=N imax :=
            ProductData.G_deg _ _ _ (hc imax)
          rw [hdeg, hN]
          have hp := hm imax
          have hn : m imax≤n := Finset.single_le_sum (fun _ _ => Nat.zero_le _) (Finset.mem_univ imax)
          omega)
  have hd : d+1=Fintype.card ι-1 := by dsimp [d]; omega
  rw [hd] at h
  exact h

#print axioms factorized_CA_deficiency_bound
end CasasAlvero.CACompanionStateBound

namespace CasasAlvero.CACompanionStateBound
open scoped BigOperators
open Polynomial
variable {K : Type*} [Field K] [CharZero K]

/-- A coordinate-free formulation for a split monic polynomial. The
only assumptions beyond splitting and at least two roots are the actual
Casas–Alvero common-root condition and choice of a largest-multiplicity root. -/
theorem split_CA_deficiency_bound (f : K[X]) (hm : f.Monic) (hs : f.Splits)
    (aMax : K) (haMax : aMax ∈ f.roots)
    (hmax : ∀ a ∈ f.roots, rootMultiplicity a f ≤ rootMultiplicity aMax f)
    [DecidableEq K]
    (hr : 2 ≤ f.roots.toFinset.card)
    (hCA : ∀ j : ℕ, 0 < j → j < f.natDegree → ∃ a : K,
      f.eval a=0 ∧ (Polynomial.hasseDeriv j f).eval a=0) :
    f.natDegree - rootMultiplicity aMax f + (f.roots.toFinset.card-2) ≤
      f.roots.toFinset.card *
        (((f.roots.toFinset.card-1)^f.roots.toFinset.card)*
         ((f.roots.toFinset.card-1)^f.roots.toFinset.card-1)/2) := by
  let s := f.roots.toFinset
  let ι := ↥s
  let a : ι → K := fun i => i.val
  let m : ι → ℕ := fun i => rootMultiplicity (a i) f
  have hmem (i : ι) : a i ∈ f.roots := Multiset.mem_toFinset.mp i.property
  let imax : ι := ⟨aMax, Multiset.mem_toFinset.mpr haMax⟩
  have hprod : (∏ i : ι, (X-C (a i))^(m i))=f := by
    change (∏ i : ↥s, (X-C (i:K))^(rootMultiplicity (i:K) f))=f
    calc
      _ = ∏ i ∈ s, (X-C i)^(rootMultiplicity i f) :=
        Finset.prod_coe_sort s (fun i : K => (X-C i)^(rootMultiplicity i f))
      _ = f := ((hs.eq_prod_roots_of_monic hm).trans
        (Polynomial.prod_multiset_root_eq_finset_root (p := f))).symm
  have hn : (∑ i : ι, m i)=f.natDegree := by
    have hd : (∏ i : ι, (X-C (a i))^(m i)).natDegree=∑ i : ι, m i := by
      rw [natDegree_prod_of_monic]
      · simp
      · intro i _
        exact (monic_X_sub_C (a i)).pow _
    rw [hprod] at hd
    exact hd.symm
  have hcard : Fintype.card ι = s.card := Fintype.card_coe _
  have h := factorized_CA_deficiency_bound a m imax
      (fun i j hij => Subtype.ext hij)
      (fun i => by
        change 0 < rootMultiplicity (a i) f
        rw [← count_roots]
        exact Multiset.count_pos.mpr (hmem i))
      (by rw [hcard]; exact hr)
      (fun i => hmax (a i) (hmem i))
      (fun j hj hjn => by
        rw [hprod]
        obtain ⟨b,hb,hder⟩ := hCA j hj (hn ▸ hjn)
        have hbr : b ∈ f.roots := (mem_roots hm.ne_zero).mpr hb
        exact ⟨⟨b, Multiset.mem_toFinset.mpr hbr⟩,hder⟩)
  rw [hn,hcard] at h
  exact h

#print axioms split_CA_deficiency_bound
end CasasAlvero.CACompanionStateBound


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
    (hm : ∀ i : ι, (0 : ℕ) < m i) (hne : ∃ i, a i≠a iMax)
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


namespace CasasAlvero.PrimePowerDegreeBound

/-- Number-theoretic final step: a bound on all exact or nonexact
prime-power divisors yields the explicit least-common-multiple bound. -/
theorem dvd_lcm_of_prime_power_bound (n δ : ℕ)
    (h : ∀ p k : ℕ, p.Prime → p^k ∣ n → p^k ≤ δ) :
    n ∣ (Finset.Icc 1 δ).lcm id := by
  rw [Nat.dvd_iff_prime_pow_dvd_dvd]
  intro p k hp hd
  exact Finset.dvd_lcm (s := Finset.Icc 1 δ) (f := id)
    (Finset.mem_Icc.mpr ⟨Nat.one_le_pow k p hp.pos, h p k hp hd⟩)

#print axioms dvd_lcm_of_prime_power_bound
end CasasAlvero.PrimePowerDegreeBound


namespace CasasAlvero.EffectiveFixedRootDegreeBound
open Polynomial
open scoped BigOperators
variable {K : Type*} [Field K] [CharZero K]

/-- Explicit deficiency cap for r distinct roots. -/
def cap (r : ℕ) : ℕ :=
  r * (((r-1)^r)*((r-1)^r-1)/2) - (r-2)

/-- A fully combined characteristic-zero effective finite-degree theorem:
the degree of a nontrivial factorized Casas–Alvero polynomial with r
distinct roots divides the lcm of the integers from 1 to the explicit
deficiency cap depending only on r. -/
theorem factorized_CA_effective_degree_dvd {ι : Type*} [Fintype ι] [DecidableEq ι]
    (a : ι → K) (m : ι → ℕ) (imax : ι)
    (ha : Function.Injective a) (hm : ∀ i, 0 < m i)
    (hr : 2 ≤ Fintype.card ι) (hmax : ∀ i, m i ≤ m imax)
    (hCA : ∀ j : ℕ, 0 < j → j < ∑ i, m i → ∃ i,
      (Polynomial.hasseDeriv j (∏ i, (X-C (a i))^(m i))).eval (a i)=0) :
    (∑ i,m i) ∣ (Finset.Icc 1 (cap (Fintype.card ι))).lcm id := by
  classical
  have hne : ∃ i, a i≠a imax := by
    by_contra h
    push_neg at h
    have hsub : Subsingleton ι := ⟨fun i j => ha ((h i).trans (h j).symm)⟩
    have hh : Fintype.card ι≤1 := Fintype.card_le_one_iff_subsingleton.mpr hsub
    omega
  have hd := CACompanionStateBound.factorized_CA_deficiency_bound a m imax ha hm hr hmax hCA
  have hcap : (∑ i,m i)-m imax≤cap (Fintype.card ι) := by
    unfold cap
    omega
  apply PrimePowerDegreeBound.dvd_lcm_of_prime_power_bound
  intro p e hp hdiv
  exact (PrimePowerResidue.factorized_CA_prime_power_bound a m imax hm hne p e hp hdiv hCA).trans hcap

theorem factorized_CA_effective_degree_bound {ι : Type*} [Fintype ι] [DecidableEq ι]
    (a : ι → K) (m : ι → ℕ) (imax : ι)
    (ha : Function.Injective a) (hm : ∀ i, 0 < m i)
    (hr : 2 ≤ Fintype.card ι) (hmax : ∀ i, m i ≤ m imax)
    (hCA : ∀ j : ℕ, 0 < j → j < ∑ i, m i → ∃ i,
      (Polynomial.hasseDeriv j (∏ i, (X-C (a i))^(m i))).eval (a i)=0) :
    (∑ i,m i) ≤ (Finset.Icc 1 (cap (Fintype.card ι))).lcm id := by
  have hdiv := factorized_CA_effective_degree_dvd a m imax ha hm hr hmax hCA
  apply Nat.le_of_dvd _ hdiv
  apply Nat.pos_of_ne_zero
  apply Finset.lcm_ne_zero_iff.mpr
  intro x hx
  have hx' := (Finset.mem_Icc.mp hx).1
  change x≠0
  omega

#print axioms factorized_CA_effective_degree_dvd
#print axioms factorized_CA_effective_degree_bound
end CasasAlvero.EffectiveFixedRootDegreeBound
