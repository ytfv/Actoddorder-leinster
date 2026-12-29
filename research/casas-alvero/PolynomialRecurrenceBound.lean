import Mathlib

open scoped BigOperators
open Polynomial Matrix
namespace CasasAlvero.PolynomialRecurrenceBound.Internal.BackwardRows.Internal.RationalObservationRows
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
end CasasAlvero.PolynomialRecurrenceBound.Internal.BackwardRows.Internal.RationalObservationRows
namespace CasasAlvero.PolynomialRecurrenceBound.Internal.BackwardRows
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
end CasasAlvero.PolynomialRecurrenceBound.Internal.BackwardRows
namespace CasasAlvero.PolynomialRecurrenceBound.Internal.BackwardRows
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
end CasasAlvero.PolynomialRecurrenceBound.Internal.BackwardRows

open scoped BigOperators
open Matrix
namespace CasasAlvero.PolynomialRecurrenceBound.Internal.ObservabilityBound.Internal.MinorCertificate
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
end CasasAlvero.PolynomialRecurrenceBound.Internal.ObservabilityBound.Internal.MinorCertificate

open scoped BigOperators
open Polynomial Matrix
namespace CasasAlvero.PolynomialRecurrenceBound.Internal.ObservabilityBound.Internal.SpecializationCertificate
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
end CasasAlvero.PolynomialRecurrenceBound.Internal.ObservabilityBound.Internal.SpecializationCertificate
open scoped BigOperators
open Matrix
namespace CasasAlvero.PolynomialRecurrenceBound.Internal.ObservabilityBound.Internal.ClearedMinorCertificate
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
end CasasAlvero.PolynomialRecurrenceBound.Internal.ObservabilityBound.Internal.ClearedMinorCertificate
namespace CasasAlvero.PolynomialRecurrenceBound.Internal.ObservabilityBound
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
end CasasAlvero.PolynomialRecurrenceBound.Internal.ObservabilityBound

namespace CasasAlvero.PolynomialRecurrenceBound.Internal.ObservabilityCertificate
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
end CasasAlvero.PolynomialRecurrenceBound.Internal.ObservabilityCertificate
namespace CasasAlvero.PolynomialRecurrenceBound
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
end CasasAlvero.PolynomialRecurrenceBound

open scoped BigOperators
namespace CasasAlvero.PolynomialRecurrenceBound.Internal.TensorCertificate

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
end CasasAlvero.PolynomialRecurrenceBound.Internal.TensorCertificate

namespace CasasAlvero.PolynomialRecurrenceBound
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
end CasasAlvero.PolynomialRecurrenceBound
