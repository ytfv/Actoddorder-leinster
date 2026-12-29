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

namespace CasasAlvero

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

/-- The centroid-compatible large-block (1,1,18) pattern, excluded at order 18. -/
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

/-- The centroid-compatible p=17 (1,1,18) pattern retains C at order 19. -/
theorem degree20_p17_rejected_pattern_centroid_witness :
    degree20PrimeWitness 17 degree20RootsP17Rejected 19 0 = true := by
  decide +kernel

/-- The centroid-compatible p=17 (1,1,18) pattern has no order-18 witness. -/
theorem degree20_p17_rejected_pattern_missing_order :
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

/-- The four allowed witness sets give exactly 24 labelled assignments. -/
theorem degree20_crossprime_witness_assignment_count :
    (degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A 18).length *
    (degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A 17).length *
    (degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A 16).length *
    (degree20CommonWitnessLabels degree20RootsP3A degree20RootsP17A 15).length = 24 := by
  decide +kernel


/-!
## Exhaustive p=17 centroid census for the labelled six-root profile

The mass condition is the Lucas-allowed list for degree 20 in
characteristic 17.  The centroid equation is imposed only after the
centroid label C (index 0) has been placed at residue zero.  The final
partition codes record the exact labelled blocks, not just their masses.
-/

/-- In any field, the two-coefficient centroid equation
\(a x+b y=0\) has distinct nonzero solutions exactly when \(a+b\ne0\).
The constructive direction takes \(x=1\), \(y=-a/b\), so if \(a,b\)
come from the prime field then the forced ratio does too. -/
theorem degree20_two_mass_centroid_iff
    {K : Type*} [Field K] (a b : K)
    (ha : a ≠ 0) (hb : b ≠ 0) :
    (∃ x y : K, x ≠ 0 ∧ y ≠ 0 ∧ x ≠ y ∧ a * x + b * y = 0) ↔
      a + b ≠ 0 := by
  constructor
  · rintro ⟨x, y, hx, hy, hxy, hEq⟩ hsum
    have hbEq : b = -a := by
      calc
        b = (a + b) - a := by ring
        _ = 0 - a := by rw [hsum]
        _ = -a := by simp
    have hprod : a * (x - y) = 0 := by
      calc
        a * (x - y) = a * x + b * y := by rw [hbEq]; ring
        _ = 0 := hEq
    have hdiff : x - y = 0 := (mul_eq_zero.mp hprod).resolve_left ha
    exact hxy (sub_eq_zero.mp hdiff)
  · intro hab
    refine ⟨1, -(a / b), one_ne_zero, ?_, ?_, ?_⟩
    · exact neg_ne_zero.mpr (div_ne_zero ha hb)
    · intro hxy
      have hbEq : b = -a := by
        calc
          b = (1 : K) * b := by simp
          _ = (-(a / b)) * b := by rw [hxy]
          _ = -a := by field_simp [hb]
      apply hab
      calc
        a + b = a + (-a) := by rw [hbEq]
        _ = 0 := by ring
    · field_simp [hb]
      <;> ring

/-!
## Exhaustive p=17 centroid census for the labelled six-root profile

The mass condition is the Lucas-allowed list for degree 20 in
characteristic 17.  The centroid equation is imposed only after the
centroid label C (index 0) has been placed at residue zero.  The final
partition codes record the exact labelled blocks, not just their masses.
-/

/-- Insert a new label into each existing block of a partition. -/
/-- Insert a new label into each existing block of a partition. -/
def p17InsertIntoOneBlock (x : Nat) : List (List Nat) → List (List (List Nat))
  | [] => []
  | block :: rest =>
      ((x :: block) :: rest) ::
        (p17InsertIntoOneBlock x rest).map (fun partition => block :: partition)

/-- Generate all set partitions, once each. -/
def p17AllSetPartitions : List Nat → List (List (List Nat))
  | [] => [[]]
  | x :: xs =>
      let tailPartitions := p17AllSetPartitions xs
      tailPartitions.map (fun partition => [[x]] ++ partition) ++
        tailPartitions.flatMap (p17InsertIntoOneBlock x)

/-- The multiplicity sum of a block of the six fixed labels. -/
def p17BlockMass (block : List Nat) : Nat :=
  block.foldl (fun total i => total + sixRootMultiplicities.getD i 0) 0

def p17BlockMasses (partition : List (List Nat)) : List Nat :=
  partition.map p17BlockMass

/-- Positive cluster masses allowed by binom(20,s) != 0 in characteristic 17. -/
def p17AllowedClusterMass (mass : Nat) : Bool :=
  [1, 2, 3, 17, 18, 19, 20].contains mass

/-- A candidate has at least two distinct residue blocks, each with allowed mass. -/
def p17MassAdmissible (partition : List (List Nat)) : Bool :=
  decide (2 ≤ partition.length) &&
    (p17BlockMasses partition).all p17AllowedClusterMass

/-- Nonzero coefficients in the centroid equation from blocks other than C's. -/
def p17OtherNonzeroMasses (partition : List (List Nat)) : List Nat :=
  ((partition.filter (fun block => !(block.contains 0))).map
    (fun block => p17BlockMass block % 17)).filter (fun mass => mass != 0)

/-- Over any extension of F_17, the centroid equation is feasible for zero
coefficients, impossible for one, and for two coefficients a,b exactly when
a+b is nonzero (so the forced ratio gives distinct nonzero residues). -/
def p17CentroidFeasible (partition : List (List Nat)) : Bool :=
  match p17OtherNonzeroMasses partition with
  | [] => true
  | [_] => false
  | [a, b] => (a + b) % 17 != 0
  | _ => false

def p17MassAdmissiblePartitions : List (List (List Nat)) :=
  (p17AllSetPartitions (List.range 6)).filter p17MassAdmissible

def p17CentroidFeasiblePartitions : List (List (List Nat)) :=
  p17MassAdmissiblePartitions.filter p17CentroidFeasible

/-- Every generated partition consists of nonempty blocks and uses
each label in 0,...,5 exactly once. -/
def p17PartitionValid (partition : List (List Nat)) : Bool :=
  partition.all (fun block => decide (0 < block.length)) &&
    (p17SortNats partition.flatten == List.range 6)

/-- The recursive generator produces only genuine labelled partitions. -/
theorem degree20_p17_partitions_valid :
    (p17AllSetPartitions (List.range 6)).all p17PartitionValid = true := by
  decide +kernel

/-- Insert a natural number into a sorted list. -/
def p17InsertNatOrdered (x : Nat) : List Nat → List Nat
  | [] => [x]
  | y :: ys => if x ≤ y then x :: y :: ys else y :: p17InsertNatOrdered x ys

def p17SortNats : List Nat → List Nat
  | [] => []
  | x :: xs => p17InsertNatOrdered x (p17SortNats xs)

/-- Encode a labelled block by its bit mask, then sort the block codes. -/
def p17BlockMask (block : List Nat) : Nat :=
  block.foldl (fun mask i => mask + 2 ^ i) 0

def p17PartitionCode (partition : List (List Nat)) : List Nat :=
  p17SortNats (partition.map p17BlockMask)

def p17FeasiblePartitionCodes : List (List Nat) :=
  p17CentroidFeasiblePartitions.map p17PartitionCode

def p17ExpectedPartitionCode (code : List Nat) : Bool :=
  code == [2, 4, 57] || code == [5, 58] || code == [1, 2, 60]

def p17ContainsAllExpectedCodes (codes : List (List Nat)) : Bool :=
  codes.contains [2, 4, 57] &&
  codes.contains [5, 58] &&
  codes.contains [1, 2, 60]

/-- The recursive generator enumerates all 203 set partitions of six labels. -/
theorem degree20_p17_partition_count :
    (p17AllSetPartitions (List.range 6)).length = 203 := by
  decide +kernel

/-- The generated set partitions are pairwise distinct. -/
theorem degree20_p17_partitions_nodup :
    (p17AllSetPartitions (List.range 6)).Nodup := by
  decide +kernel

/-- Exactly nine labelled partitions satisfy the Lucas-allowed cluster masses. -/
theorem degree20_p17_mass_admissible_partition_count :
    p17MassAdmissiblePartitions.length = 9 := by
  decide +kernel

/-- No mass-admissible partition has three nonzero non-centroid coefficients. -/
theorem degree20_p17_no_three_nonzero_centroid_coefficients :
    ∀ partition ∈ p17MassAdmissiblePartitions,
      (p17OtherNonzeroMasses partition).length ≤ 2 := by
  decide +kernel

/-- Exactly three labelled partitions satisfy both cluster-mass and centroid
conditions. -/
theorem degree20_p17_centroid_feasible_partition_count :
    p17CentroidFeasiblePartitions.length = 3 := by
  decide +kernel

/-- Every feasible labelled partition is one of the three stated bit-mask
configurations: (CDEF)|A|B, (CB)|(ADEF), or C|A|(BDEF). -/
theorem degree20_p17_feasible_partition_codes_classified :
    (p17FeasiblePartitionCodes.all p17ExpectedPartitionCode) = true := by
  decide +kernel

/-- All three expected labelled configurations actually occur. -/
theorem degree20_p17_feasible_partition_codes_complete :
    p17ContainsAllExpectedCodes p17FeasiblePartitionCodes = true := by
  decide +kernel

/-- The exact bit-mask classification plus the count leaves no other
centroid-feasible labelled partition. -/
theorem degree20_p17_feasible_partition_codes_exact :
    p17FeasiblePartitionCodes.length = 3 ∧
    p17FeasiblePartitionCodes.all p17ExpectedPartitionCode = true ∧
    p17ContainsAllExpectedCodes p17FeasiblePartitionCodes = true := by
  decide +kernel

#print axioms degree20_two_mass_centroid_iff
#print axioms degree20_p17_partition_count
#print axioms degree20_p17_partitions_nodup
#print axioms degree20_p17_mass_admissible_partition_count
#print axioms degree20_p17_no_three_nonzero_centroid_coefficients
#print axioms degree20_p17_centroid_feasible_partition_count
#print axioms degree20_p17_feasible_partition_codes_exact

#print axioms degree20_crossprime_p5_swap_invariant
#print axioms degree20_p2_model_hasse_compatible
#print axioms degree20_p5_model_hasse_compatible
#print axioms degree20_p19_model_hasse_compatible
#print axioms degree20_p3A_model_hasse_compatible
#print axioms degree20_p3B_model_hasse_compatible
#print axioms degree20_p17A_model_hasse_compatible
#print axioms degree20_p17B_model_hasse_compatible
#print axioms degree20_p3_rejected_pattern_missing_order
#print axioms degree20_p17_rejected_pattern_centroid_witness
#print axioms degree20_p17_rejected_pattern_missing_order
#print axioms degree20_crossprime_order18
#print axioms degree20_crossprime_order17
#print axioms degree20_crossprime_order16
#print axioms degree20_crossprime_order15
#print axioms degree20_crossprime_p3A_p17B_impossible
#print axioms degree20_crossprime_p3B_p17A_impossible
#print axioms degree20_crossprime_p3B_p17B_impossible
#print axioms degree20_crossprime_witness_assignment_count

end CasasAlvero
