import Mathlib

/-!
# Kernel-checked cross-prime witness-label sieve in degree 20

The six original root labels are C,A,B,D,E,F with multiplicities
(1,1,2,5,5,6).  For each prime p in {2,3,5,17,19}, the residue model
groups these same labels into residue roots.  A characteristic-zero
Hasse witness has one fixed original label, so it must occur in the
zero sets of the corresponding Hasse derivatives in every residue model.

This file proves the finite-field arithmetic of that necessary condition.
It does not formalize the algebraic-point / p-adic integral-model
transfer, nor the degree-20 maximum-multiplicity input.
-/

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace Leinster.CasasAlvero.CrossPrimeWitnessSieve

/-- The six original root multiplicities, in label order C,A,B,D,E,F. -/
def sixRootMultiplicities : List Nat := [1, 1, 2, 5, 5, 6]

/-- Residue positions for the p=2,5,19 reductions. -/
def degree20RootsP2 : List Nat := [1, 1, 1, 0, 0, 0]
def degree20RootsP5 : List Nat := [0, 0, 0, 1, 4, 0]
def degree20RootsP19 : List Nat := [1, 0, 0, 0, 0, 0]

/-- The two surviving p=3 partitions: block masses (2,18) and (9,1,10). -/
def degree20RootsP3A : List Nat := [0, 0, 1, 1, 1, 1]
def degree20RootsP3B : List Nat := [0, 1, 0, 2, 2, 0]

/-- The raw two-block (11,9) pattern, excluded at Hasse order 11. -/
def degree20RootsP3Rejected : List Nat := [0, 1, 1, 0, 0, 1]

/-- The two surviving p=17 partitions: block masses (3,17) and (17,2,1). -/
def degree20RootsP17A : List Nat := [0, 1, 0, 1, 1, 1]
def degree20RootsP17B : List Nat := [0, 15, 1, 0, 0, 0]

/-- The centroid-compatible p=17 (1,1,18) pattern retains C at order 19 but fails at order 18. -/
def degree20RootsP17Rejected : List Nat := [0, 1, 16, 16, 16, 16]

/-- Build the residue polynomial from its six labelled roots and multiplicities. -/
def degree20ResiduePolynomial (p : Nat) (roots : List Nat) :
    Polynomial (ZMod p) :=
  (List.range 6).foldl
    (fun f i =>
      f * (Polynomial.X -
        Polynomial.C ((roots.getD i 0 : Nat) : ZMod p)) ^
          (sixRootMultiplicities.getD i 0))
    1

/-- Whether label i is a root of the Hasse derivative of order k. -/
def degree20PrimeWitness (p : Nat) (roots : List Nat) (k i : Nat) : Bool :=
  (Polynomial.hasseDeriv k (degree20ResiduePolynomial p roots)).eval
    ((roots.getD i 0 : Nat) : ZMod p) == 0

/-- All original labels which can witness order k in one residue model. -/
def degree20PrimeWitnessLabels (p : Nat) (roots : List Nat) (k : Nat) :
    List Nat :=
  (List.range 6).filter (fun i => degree20PrimeWitness p roots k i)

/-- The orders for which a given residue polynomial has no root witness. -/
def degree20PrimeMissingOrders (p : Nat) (roots : List Nat) : List Nat :=
  (List.range 19).filterMap (fun j =>
    if (degree20PrimeWitnessLabels p roots (j + 1)).isEmpty then
      some (j + 1)
    else none)

/-- A label must witness the same derivative in all five residue models. -/
def degree20CommonWitnessLabelsWithP5
    (p3 p17 p5 : List Nat) (k : Nat) : List Nat :=
  (List.range 6).filter (fun i =>
    degree20PrimeWitness 2 degree20RootsP2 k i &&
    degree20PrimeWitness 5 p5 k i &&
    degree20PrimeWitness 19 degree20RootsP19 k i &&
    degree20PrimeWitness 3 p3 k i &&
    degree20PrimeWitness 17 p17 k i)

/-- The alternative ordering of the two equal-multiplicity p=5 blocks. -/
def degree20RootsP5Swapped : List Nat := [0, 0, 0, 4, 1, 0]

/-- Default p=5 block ordering used by the main witness-label interface. -/
def degree20CommonWitnessLabels (p3 p17 : List Nat) (k : Nat) : List Nat :=
  degree20CommonWitnessLabelsWithP5 p3 p17 degree20RootsP5 k

/-- Exact witness intersections are invariant under swapping the p=5
    residue roots of the two original multiplicity-five labels D and E. -/
theorem degree20_crossprime_p5_swap_invariant :
    (List.range 19).map (fun j =>
      degree20CommonWitnessLabelsWithP5
        degree20RootsP3A degree20RootsP17A degree20RootsP5 (j + 1)) =
    (List.range 19).map (fun j =>
      degree20CommonWitnessLabelsWithP5
        degree20RootsP3A degree20RootsP17A degree20RootsP5Swapped (j + 1)) := by
  decide +kernel

/-- Each of the seven listed residue models is Hasse-Casas--Alvero:
every proper positive Hasse derivative has a root among its residue roots. -/
theorem degree20_p2_model_hasse_compatible :
    degree20PrimeMissingOrders 2 degree20RootsP2 = [] := by
  decide +kernel

theorem degree20_p5_model_hasse_compatible :
    degree20PrimeMissingOrders 5 degree20RootsP5 = [] := by
  decide +kernel

theorem degree20_p19_model_hasse_compatible :
    degree20PrimeMissingOrders 19 degree20RootsP19 = [] := by
  decide +kernel

theorem degree20_p3A_model_hasse_compatible :
    degree20PrimeMissingOrders 3 degree20RootsP3A = [] := by
  decide +kernel

theorem degree20_p3B_model_hasse_compatible :
    degree20PrimeMissingOrders 3 degree20RootsP3B = [] := by
  decide +kernel

theorem degree20_p17A_model_hasse_compatible :
    degree20PrimeMissingOrders 17 degree20RootsP17A = [] := by
  decide +kernel

theorem degree20_p17B_model_hasse_compatible :
    degree20PrimeMissingOrders 17 degree20RootsP17B = [] := by
  decide +kernel

/-- The discarded p=3 (11,9) pattern has no order-11 Hasse witness. -/
theorem degree20_p3_rejected_pattern_missing_order :
    degree20PrimeMissingOrders 3 degree20RootsP3Rejected = [11] := by
  decide +kernel

/-- The discarded p=17 (1,1,18) pattern fails at Hasse order 18. -/
theorem degree20_p17_rejected_pattern_missing_orders :
    degree20PrimeMissingOrders 17 degree20RootsP17Rejected = [18] := by
  decide +kernel

/-- In the surviving p=3 and p=17 models, order 18 forces label C. -/
theorem degree20_crossprime_order18 :
    degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A 18 = [0] := by
  decide +kernel

/-- In the surviving p=3 and p=17 models, order 17 allows B or C. -/
theorem degree20_crossprime_order17 :
    degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A 17 = [0, 2] := by
  decide +kernel

/-- In the surviving p=3 and p=17 models, order 16 allows A, B or C. -/
theorem degree20_crossprime_order16 :
    degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A 16 =
      [0, 1, 2] := by
  decide +kernel

/-- Order 15 also allows F; omitting it would leave an incorrect 18-case census. -/
theorem degree20_crossprime_order15 :
    degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A 15 =
      [0, 1, 2, 5] := by
  decide +kernel

/-- The alternative p=17 pattern is incompatible with the p=3 (2,18) pattern. -/
theorem degree20_crossprime_p3A_p17B_impossible :
    degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17B 18 = [] := by
  decide +kernel

/-- The p=3 (9,1,10) pattern is incompatible with p=17 pattern A. -/
theorem degree20_crossprime_p3B_p17A_impossible :
    degree20CommonWitnessLabels degree20RootsP3B degree20RootsP17A 10 = [] ∧
    degree20CommonWitnessLabels degree20RootsP3B degree20RootsP17A 18 = [] := by
  decide +kernel

/-- The p=3 (9,1,10) pattern is incompatible with p=17 pattern B. -/
theorem degree20_crossprime_p3B_p17B_impossible :
    degree20CommonWitnessLabels degree20RootsP3B degree20RootsP17B 10 = [] ∧
    degree20CommonWitnessLabels degree20RootsP3B degree20RootsP17B 18 = [] := by
  decide +kernel

/-- The complete 19-order witness-label intersection table in the surviving
    p=3 / p=17 configuration. -/
theorem degree20_crossprime_all_orders :
    (List.range 19).map (fun j =>
      degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A (j + 1)) =
      [[1, 2, 3, 4, 5],
       [2, 3, 4, 5],
       [1, 3, 4, 5],
       [3, 4, 5],
       [0, 1, 2, 5],
       [0, 1, 2, 3, 4, 5],
       [0, 1, 2, 3, 4, 5],
       [0, 1, 2, 3, 4, 5],
       [0, 1, 2, 3, 4, 5],
       [3, 4],
       [2, 3, 4, 5],
       [0, 1, 2, 3, 4, 5],
       [0, 1, 2, 3, 4, 5],
       [0, 1, 2, 3, 4, 5],
       [0, 1, 2, 5],
       [0, 1, 2],
       [0, 2],
       [0],
       [0]] := by
  decide +kernel

/-- The four allowed witness sets give exactly 24 labelled assignments. -/
theorem degree20_crossprime_witness_assignment_count :
    (degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A 18).length *
    (degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A 17).length *
    (degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A 16).length *
    (degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A 15).length = 24 := by
  decide +kernel

#print axioms degree20_crossprime_p5_swap_invariant
#print axioms degree20_p2_model_hasse_compatible
#print axioms degree20_p5_model_hasse_compatible
#print axioms degree20_p19_model_hasse_compatible
#print axioms degree20_p3A_model_hasse_compatible
#print axioms degree20_p3B_model_hasse_compatible
#print axioms degree20_p17A_model_hasse_compatible
#print axioms degree20_p17B_model_hasse_compatible
#print axioms degree20_p3_rejected_pattern_missing_order
#print axioms degree20_p17_rejected_pattern_missing_orders
#print axioms degree20_crossprime_order18
#print axioms degree20_crossprime_order17
#print axioms degree20_crossprime_order16
#print axioms degree20_crossprime_order15
#print axioms degree20_crossprime_p3A_p17B_impossible
#print axioms degree20_crossprime_p3B_p17A_impossible
#print axioms degree20_crossprime_p3B_p17B_impossible
#print axioms degree20_crossprime_all_orders
#print axioms degree20_crossprime_witness_assignment_count


/-- Hasse derivatives commute with an affine change of variable, after
    evaluating at the corresponding point.  This is the exact identity
    needed when a labelled witness is transported through a p-adic
    translation and scaling; it is valid in every commutative semiring. -/
theorem hasseDeriv_comp_affine_eval
    {R : Type*} [CommSemiring R] (f : R[X]) (a b x : R) (k : ℕ) :
    (Polynomial.hasseDeriv k (f.comp (Polynomial.C a * Polynomial.X + Polynomial.C b))).eval x =
      a ^ k * (Polynomial.hasseDeriv k f).eval (a * x + b) := by
  have hAffine :
      (Polynomial.C a * Polynomial.X + Polynomial.C b).comp
          (Polynomial.X + Polynomial.C x) =
        (Polynomial.X + Polynomial.C (a * x + b)).comp
          (Polynomial.C a * Polynomial.X) := by
    simp only [Polynomial.add_comp, Polynomial.mul_comp,
      Polynomial.X_comp, Polynomial.C_comp]
    ring
  have hTaylor :
      Polynomial.taylor x
          (f.comp (Polynomial.C a * Polynomial.X + Polynomial.C b)) =
        (Polynomial.taylor (a * x + b) f).comp
          (Polynomial.C a * Polynomial.X) := by
    calc
      Polynomial.taylor x
          (f.comp (Polynomial.C a * Polynomial.X + Polynomial.C b)) =
          (f.comp (Polynomial.C a * Polynomial.X + Polynomial.C b)).comp
            (Polynomial.X + Polynomial.C x) := rfl
      _ = f.comp
          ((Polynomial.C a * Polynomial.X + Polynomial.C b).comp
            (Polynomial.X + Polynomial.C x)) :=
        Polynomial.comp_assoc f
          (Polynomial.C a * Polynomial.X + Polynomial.C b)
          (Polynomial.X + Polynomial.C x)
      _ = f.comp
          ((Polynomial.X + Polynomial.C (a * x + b)).comp
            (Polynomial.C a * Polynomial.X)) :=
        congrArg (fun q : R[X] => f.comp q) hAffine
      _ = (f.comp (Polynomial.X + Polynomial.C (a * x + b))).comp
          (Polynomial.C a * Polynomial.X) :=
        (Polynomial.comp_assoc f (Polynomial.X + Polynomial.C (a * x + b))
          (Polynomial.C a * Polynomial.X)).symm
      _ = (Polynomial.taylor (a * x + b) f).comp
          (Polynomial.C a * Polynomial.X) := rfl
  rw [← Polynomial.taylor_coeff x
      (f.comp (Polynomial.C a * Polynomial.X + Polynomial.C b)) k,
    hTaylor, Polynomial.comp_C_mul_X_coeff, Polynomial.taylor_coeff]
  ring


/-- Over a field, a nonzero affine scale preserves and reflects Hasse
    derivative zeroes at corresponding points. -/
theorem hasseDeriv_comp_affine_eval_eq_zero_iff
    {K : Type*} [Field K] (f : K[X]) (a b x : K) (k : ℕ)
    (ha : a ≠ 0) :
    (Polynomial.hasseDeriv k
      (f.comp (Polynomial.C a * Polynomial.X + Polynomial.C b))).eval x = 0
      ↔
    (Polynomial.hasseDeriv k f).eval (a * x + b) = 0 := by
  rw [hasseDeriv_comp_affine_eval]
  simp [ha]

#print axioms hasseDeriv_comp_affine_eval
#print axioms hasseDeriv_comp_affine_eval_eq_zero_iff


/-! ## Exhaustive labelled partition census at p = 17

The following finite definitions enumerate set partitions of the six original
root labels, not residue coordinates.  The Lucas coefficient condition then
leaves exactly nine nontrivial partitions.  The last theorem records the
structural fact used by the algebraic-closure argument: relative to the
centroid block, at most two block masses are nonzero modulo 17; if there are
two, there are no zero-mass blocks left, and if there are none, there is
exactly one non-centroid block.
-/

/-- Insert a new label into a specified existing block. -/
def degree20InsertIntoBlock (x : Nat) : Nat → List (List Nat) → List (List Nat)
  | _, [] => []
  | 0, block :: blocks => (x :: block) :: blocks
  | n + 1, block :: blocks => block :: degree20InsertIntoBlock x n blocks

/-- Generate each set partition exactly once, using the least remaining
    label to choose either a new singleton block or an existing block. -/
def degree20SetPartitions : List Nat → List (List (List Nat))
  | [] => [[]]
  | x :: xs =>
      let ps := degree20SetPartitions xs
      ps.map (fun part => [[x]] :: part) ++
        ps.flatMap (fun part =>
          (List.range part.length).map
            (fun i => degree20InsertIntoBlock x i part))

/-- Weight of a block of the labelled profile C,A,B,D,E,F = (1,1,2,5,5,6). -/
def degree20SixRootBlockMass (block : List Nat) : Nat :=
  block.foldl (fun total i => total + sixRootMultiplicities.getD i 0) 0

/-- A positive block mass is coefficient-allowed at p=17 exactly
    when the relevant degree-20 binomial coefficient is nonzero. -/
def degree20P17AllowedMass (mass : Nat) : Bool :=
  (mass > 0) && (Nat.choose 20 mass % 17 != 0)

/-- The complete list of positive degree-20 block masses allowed by the
    p=17 binomial coefficient condition. -/
def degree20P17AllowedMasses : List Nat :=
  ((List.range 20).map (fun i => i + 1)).filter degree20P17AllowedMass

/-- A nontrivial labelled partition all of whose blocks satisfy the
    necessary binomial coefficient condition at p=17. -/
def degree20P17AdmissiblePartition (part : List (List Nat)) : Bool :=
  (part.length > 1) &&
    part.all (fun block => degree20P17AllowedMass (degree20SixRootBlockMass block))

/-- All Lucas-admissible nontrivial partitions of the six labelled roots. -/
def degree20P17AdmissiblePartitions : List (List (List Nat)) :=
  (degree20SetPartitions [0, 1, 2, 3, 4, 5]).filter
    degree20P17AdmissiblePartition

/-- Non-centroid block weights, with label 0 = C in the first block. -/
def degree20P17NonCentroidMasses (part : List (List Nat)) : List Nat :=
  ((part.filter (fun block => !(block.contains 0))).map degree20SixRootBlockMass)

/-- Number of non-centroid blocks whose mass is nonzero modulo 17. -/
def degree20P17ActiveCount (part : List (List Nat)) : Nat :=
  ((degree20P17NonCentroidMasses part).filter
    (fun mass => mass % 17 != 0)).length

/-- Number of non-centroid blocks whose mass is zero modulo 17. -/
def degree20P17InactiveCount (part : List (List Nat)) : Nat :=
  ((degree20P17NonCentroidMasses part).filter
    (fun mass => mass % 17 == 0)).length

/-- The restricted-growth enumeration has the Bell number B_6 = 203 terms. -/
theorem degree20_six_root_set_partition_count :
    (degree20SetPartitions [0, 1, 2, 3, 4, 5]).length = 203 := by
  decide +kernel

/-- The finite binomial calculation gives precisely the Lucas-allowed
    masses {1,2,3,17,18,19,20}. -/
theorem degree20_p17_allowed_mass_census :
    degree20P17AllowedMasses = [1, 2, 3, 17, 18, 19, 20] := by
  decide +kernel

/-- Exactly nine nontrivial labelled partitions pass the Lucas mass filter. -/
theorem degree20_p17_admissible_partition_count :
    degree20P17AdmissiblePartitions.length = 9 := by
  decide +kernel

/-- The p=17 partition census has the active/inactive block structure
    required to classify centroid-compatible positions over any extension
    of F_17, rather than only over the prime field. -/
theorem degree20_p17_partition_active_block_structure :
    ∀ part ∈ degree20P17AdmissiblePartitions,
      degree20P17ActiveCount part ≤ 2 ∧
      (degree20P17ActiveCount part = 0 →
        (degree20P17NonCentroidMasses part).length = 1) ∧
      (degree20P17ActiveCount part = 2 →
        degree20P17InactiveCount part = 0) := by
  decide +kernel

end Leinster.CasasAlvero.CrossPrimeWitnessSieve
