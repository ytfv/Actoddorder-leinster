import Mathlib

/-!
# Exact characteristic-three centroid-fibre sieve for the seven degree-20 profiles

This file formalizes the finite partition calculation in
degree20_six_root_p3_centroid_sieve.py.  It proves only the finite residue
arithmetic, conditional on the p=17 survivor list and the p-adic transfer.
It does not prove the degree-20 or unrestricted Casas-Alvero conjecture.
-/

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace CasasAlvero

/-- All set partitions of a list, represented by ordered block lists. -/
def insertIntoOneBlock (x : Nat) : List (List Nat) → List (List (List Nat))
  | [] => []
  | block :: rest =>
      ((x :: block) :: rest) ::
        (insertIntoOneBlock x rest).map (fun partition => block :: partition)

/-- Each partition is obtained by putting the first element in a new block
or inserting it into exactly one block of a partition of the tail. -/
def allSetPartitions : List Nat → List (List (List Nat))
  | [] => [[]]
  | x :: xs =>
      let tailPartitions := allSetPartitions xs
      tailPartitions.map (fun partition => [ [x] ] ++ partition) ++
        tailPartitions.flatMap (insertIntoOneBlock x)

def p17SixRootProfiles : List (List Nat) :=
  [ [1, 1, 2, 5, 5, 6],
    [1, 2, 2, 4, 5, 6],
    [1, 2, 2, 5, 5, 5],
    [1, 2, 3, 3, 5, 6],
    [1, 2, 3, 4, 4, 6],
    [1, 2, 3, 4, 5, 5],
    [1, 2, 4, 4, 4, 5] ]

def p3AllowedWeight (w : Nat) : Bool :=
  [1, 2, 9, 10, 11, 18, 19, 20].contains w

def p3BlockMass (profile block : List Nat) : Nat :=
  block.foldl (fun total i => total + profile.getD i 0) 0

def p3BlockWeights (profile : List Nat) (partition : List (List Nat)) : List Nat :=
  partition.map (p3BlockMass profile)

def p3CentroidWeight (profile : List Nat) (partition : List (List Nat)) : Nat :=
  match partition.find? (fun block => block.contains 0) with
  | none => 0
  | some block => p3BlockMass profile block

def p3RawAdmissible (profile : List Nat) (partition : List (List Nat)) : Bool :=
  decide (2 ≤ partition.length) &&
    (p3BlockWeights profile partition).all p3AllowedWeight

/-- Nonzero coefficients in the centroid relation
    sum_{blocks other than the centroid block} mass(block) * root(block) = 0. -/
def p3OtherNonzeroWeights (profile : List Nat)
    (partition : List (List Nat)) : List Nat :=
  ((partition.filter (fun block => !(block.contains 0))).map
    (fun block => p3BlockMass profile block % 3)).filter (fun residue => residue != 0)

/-- Over an infinite field of characteristic three:
zero or two equal nonzero coefficients are feasible; one nonzero coefficient
is impossible.  For the seven profiles below, the exact enumeration shows
that no raw admissible partition has three or more such coefficients. -/
def p3CentroidFeasible (profile : List Nat)
    (partition : List (List Nat)) : Bool :=
  match p3OtherNonzeroWeights profile partition with
  | [] => true
  | [_] => false
  | [a, b] => a == b
  | _ => false

def insertNatOrdered (x : Nat) : List Nat → List Nat
  | [] => [x]
  | y :: ys => if x ≤ y then x :: y :: ys else y :: insertNatOrdered x ys

def sortNats : List Nat → List Nat
  | [] => []
  | x :: xs => insertNatOrdered x (sortNats xs)

/-- A generated object is a genuine set partition of the six labels. -/
def p3PartitionValid (partition : List (List Nat)) : Bool :=
  partition.all (fun block => decide (0 < block.length)) &&
    (sortNats partition.flatten == List.range 6)

/-- The recursive generator produces the Bell number B_6 = 203 objects. -/
theorem p3_six_partition_count :
    (allSetPartitions (List.range 6)).length = 203 := by
  decide +kernel

/-- No two objects produced by the recursive generator are the same. -/
theorem p3_six_partitions_nodup :
    (allSetPartitions (List.range 6)).Nodup := by
  decide +kernel

/-- Every generated object partitions the six labels exactly once. -/
theorem p3_six_partitions_valid :
    (allSetPartitions (List.range 6)).all p3PartitionValid = true := by
  decide +kernel

def p3Pattern (profile : List Nat) (partition : List (List Nat)) :
    List Nat × Nat :=
  (sortNats (p3BlockWeights profile partition), p3CentroidWeight profile partition)

def p3Patterns (profile : List Nat) : List (List Nat × Nat) :=
  ((allSetPartitions (List.range 6)).filterMap (fun partition =>
    if p3RawAdmissible profile partition &&
        p3CentroidFeasible profile partition then
      some (p3Pattern profile partition)
    else none)).eraseDups

def p3ExpectedPattern (profile : List Nat) (pattern : List Nat × Nat) : Bool :=
  if profile == [1, 1, 2, 5, 5, 6] then
    pattern == ([2, 18], 2) ||
      pattern == ([1, 9, 10], 9) ||
      pattern == ([9, 11], 11)
  else
    pattern == ([9, 11], 11)

/-- The exact block-partition enumeration has no admissible partition with
three or more nonzero non-centroid coefficients.  This avoids needing a
generic existence lemma for hyperplanes over infinite fields. -/
theorem p3_no_three_nonzero_coefficients :
    ∀ profile ∈ p17SixRootProfiles,
      ∀ partition ∈ allSetPartitions (List.range 6),
        p3RawAdmissible profile partition = true →
        (p3OtherNonzeroWeights profile partition).length ≤ 2 := by
  decide +kernel

/-- Every feasible p=3 block pattern is one of the listed patterns. -/
theorem p3_patterns_are_classified :
    ∀ profile ∈ p17SixRootProfiles,
      ∀ pattern ∈ p3Patterns profile,
        p3ExpectedPattern profile pattern = true := by
  decide +kernel

/-- Each of the first six p=17 profiles forces block masses (9,11),
with the centroid in the mass-11 block. -/
theorem p3_first_six_force_9_11 :
    ∀ profile ∈
      [ [1, 2, 2, 4, 5, 6],
        [1, 2, 2, 5, 5, 5],
        [1, 2, 3, 3, 5, 6],
        [1, 2, 3, 4, 4, 6],
        [1, 2, 3, 4, 5, 5],
        [1, 2, 4, 4, 4, 5] ],
      ([9, 11], 11) ∈ p3Patterns profile := by
  decide +kernel

/-- The last p=17 profile admits exactly the three p=3-compatible
centroid/block-mass patterns (2,18), (1,9,10), and (9,11). -/
theorem p3_last_profile_patterns :
    ([2, 18], 2) ∈ p3Patterns [1, 1, 2, 5, 5, 6] ∧
    ([1, 9, 10], 9) ∈ p3Patterns [1, 1, 2, 5, 5, 6] ∧
    ([9, 11], 11) ∈ p3Patterns [1, 1, 2, 5, 5, 6] := by
  decide +kernel

/-- For X^11 (X-1)^9, the order-11 Hasse derivative is nonzero at both
roots: the endpoint coefficients are binom(9,9) and binom(11,9). -/
theorem p3_two_block_11_9_fails :
    Nat.choose 9 9 % 3 ≠ 0 ∧ Nat.choose 11 9 % 3 ≠ 0 := by
  norm_num

/-- For X^2 (X-1)^18, every proper Hasse derivative has a common root
among 0 and 1.  This is a finite endpoint check using the two-block
Hasse-derivative criterion. -/
def p3TwoBlockEndpointOK (a b : Nat) : Bool :=
  (List.range (a + b - 1)).all (fun i =>
    Nat.choose a (i + 1) % 3 == 0 ||
      Nat.choose b (i + 1) % 3 == 0)

theorem p3_two_block_2_18_is_hasseCA_at_endpoints :
    p3TwoBlockEndpointOK 2 18 = true := by
  decide +kernel

/-- The additional three-block residue pattern (1,9,10), with
roots 1, 0, -1 respectively, is also Hasse-Casas--Alvero over F_3. -/
def p3ThreeBlockPolynomial : Polynomial (ZMod 3) :=
  X ^ 9 * (X - C 1) * (X + C 1) ^ 10

/-- Every proper positive Hasse derivative has a common root among
0, 1, and -1 for the three-block polynomial. -/
def p3ThreeBlockHasseCompatible : Bool :=
  (List.range 19).all (fun i =>
    ([0, 1, 2] : List (ZMod 3)).any (fun x =>
      (Polynomial.hasseDeriv (i + 1) p3ThreeBlockPolynomial).eval x == 0))

theorem p3_three_block_1_9_10_is_hasseCA :
    p3ThreeBlockHasseCompatible = true := by
  decide +kernel

#print axioms p3_six_partition_count
#print axioms p3_six_partitions_nodup
#print axioms p3_six_partitions_valid
#print axioms p3_no_three_nonzero_coefficients
#print axioms p3_patterns_are_classified
#print axioms p3_first_six_force_9_11
#print axioms p3_last_profile_patterns
#print axioms p3_two_block_11_9_fails
#print axioms p3_two_block_2_18_is_hasseCA_at_endpoints
#print axioms p3_three_block_1_9_10_is_hasseCA

end CasasAlvero
