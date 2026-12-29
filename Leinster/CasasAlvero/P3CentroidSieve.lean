import Mathlib

/-!
# Exact characteristic-three centroid-fibre sieve for the seven degree-20 profiles

This file formalizes the finite partition calculation used in the degree-20
p=3 centroid sieve. It proves only finite residue arithmetic, conditional on
the p=17 survivor list and the characteristic-zero-to-p-adic transfer.
It does not prove the degree-20 or unrestricted Casas-Alvero conjecture.
-/

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace Leinster.CasasAlvero.P3
 
open Polynomial

/-- All set partitions of a list, with blocks ordered by their least element. -/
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
is impossible. For the seven profiles below, exact enumeration shows that
no raw admissible partition has three or more such coefficients. -/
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

def p3Pattern (profile : List Nat) (partition : List (List Nat)) :
    List Nat × Nat :=
  (sortNats (p3BlockWeights profile partition), p3CentroidWeight profile partition)

def p3Patterns (profile : List Nat) : List (List Nat × Nat) :=
  ((allSetPartitions (List.range 6)).filterMap (fun partition =>
    if p3RawAdmissible profile partition &&
        p3CentroidFeasible profile partition then
      some (p3Pattern profile partition)
    else none)).eraseDups

/-- The recursive generator produces all 203 partitions of a six-element set
without duplicating any partition. -/
theorem allSetPartitions_range6_length :
    (allSetPartitions (List.range 6)).length = 203 := by
  decide +kernel

theorem allSetPartitions_range6_nodup :
    (allSetPartitions (List.range 6)).Nodup := by
  decide +kernel

def p3ExpectedPattern (profile : List Nat) (pattern : List Nat × Nat) : Bool :=
  if profile == [1, 1, 2, 5, 5, 6] then
    pattern == ([2, 18], 2) ||
      pattern == ([1, 9, 10], 9) ||
      pattern == ([9, 11], 11)
  else
    pattern == ([9, 11], 11)

/-- The exact block-partition enumeration has no admissible partition with
three or more nonzero non-centroid coefficients. -/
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

/-- The last p=17 profile admits three p=3-compatible
centroid/block-mass patterns: (2,18), (1,9,10), and (9,11). -/
theorem p3_last_profile_patterns :
    ([2, 18], 2) ∈ p3Patterns [1, 1, 2, 5, 5, 6] ∧
    ([1, 9, 10], 9) ∈ p3Patterns [1, 1, 2, 5, 5, 6] ∧
    ([9, 11], 11) ∈ p3Patterns [1, 1, 2, 5, 5, 6] := by
  decide +kernel

/-- The coefficient of T^k in f(0+T)=T^a(T-1)^b, reduced modulo 3. -/
def p3AtZeroCoeff (a b k : Nat) : Nat :=
  if k < a then 0 else
    ((if (b - (k - a)) % 2 = 0 then 1 else 2) *
      Nat.choose b (k - a)) % 3

/-- The coefficient of T^k in f(1+T)=(1+T)^a T^b, reduced modulo 3. -/
def p3AtOneCoeff (a b k : Nat) : Nat :=
  if k < b then 0 else Nat.choose a (k - b) % 3

/-- f = X^a(X-1)^b is Hasse-CA at its two roots in characteristic 3
exactly when every proper positive Hasse order vanishes at at least one
of the two endpoints. -/
def p3TwoBlockEndpointOK (a b : Nat) : Bool :=
  (List.range (a + b - 1)).all (fun i =>
    let k := i + 1
    p3AtZeroCoeff a b k == 0 || p3AtOneCoeff a b k == 0)

/-- At order 11 for X^11(X-1)^9, the two endpoint values are 2 and 1. -/
theorem p3_two_block_11_9_order_11_values :
    p3AtZeroCoeff 11 9 11 = 2 ∧ p3AtOneCoeff 11 9 11 = 1 := by
  norm_num [p3AtZeroCoeff, p3AtOneCoeff]

/-- Consequently X^11(X-1)^9 fails the characteristic-three
two-endpoint Hasse-CA test. -/
theorem p3_two_block_11_9_fails :
    p3TwoBlockEndpointOK 11 9 = false := by
  decide +kernel

/-- The reduction X^2(X-1)^18 survives the exact characteristic-three
two-endpoint Hasse-CA test. -/
theorem p3_two_block_2_18_is_hasseCA_at_endpoints :
    p3TwoBlockEndpointOK 2 18 = true := by
  decide +kernel


/-- The three-block residue survivor with centroid multiplicity 9. -/
def p3ThreeBlockPolynomial : Polynomial (ZMod 3) :=
  X ^ 9 * (X - C 1) * (X - C 2) ^ 10

theorem p3_three_block_roots :
    eval 0 p3ThreeBlockPolynomial = 0 ∧
    eval 1 p3ThreeBlockPolynomial = 0 ∧
    eval 2 p3ThreeBlockPolynomial = 0 := by
  norm_num [p3ThreeBlockPolynomial]

/-- Every proper Hasse derivative of X^9(X-1)(X-2)^10 vanishes
at at least one of its three roots over F_3. -/
theorem p3_three_block_endpoint_hasseCA :
    ∀ k ∈ Finset.range 19,
      eval 0 (hasseDeriv (k + 1) p3ThreeBlockPolynomial) = 0 ∨
      eval 1 (hasseDeriv (k + 1) p3ThreeBlockPolynomial) = 0 ∨
      eval 2 (hasseDeriv (k + 1) p3ThreeBlockPolynomial) = 0 := by
  decide +kernel

/-- Thus this three-block reduction is itself a finite-field
Casas-Alvero polynomial. -/
theorem p3_three_block_is_hasseCA :
    ∀ k ∈ Finset.range 19,
      ∃ r : ZMod 3,
        eval r p3ThreeBlockPolynomial = 0 ∧
        eval r (hasseDeriv (k + 1) p3ThreeBlockPolynomial) = 0 := by
  intro k hk
  rcases p3_three_block_endpoint_hasseCA k hk with h0 | h1 | h2
  · exact ⟨0, p3_three_block_roots.1, h0⟩
  · exact ⟨1, p3_three_block_roots.2.1, h1⟩
  · exact ⟨2, p3_three_block_roots.2.2, h2⟩

#print axioms p3_three_block_roots
#print axioms p3_three_block_endpoint_hasseCA
#print axioms p3_three_block_is_hasseCA

#print axioms p3_no_three_nonzero_coefficients
#print axioms p3_patterns_are_classified
#print axioms p3_first_six_force_9_11
#print axioms p3_last_profile_patterns
#print axioms p3_two_block_11_9_order_11_values
#print axioms p3_two_block_11_9_fails
#print axioms p3_two_block_2_18_is_hasseCA_at_endpoints

end Leinster.CasasAlvero.P3
