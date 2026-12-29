import Mathlib

/-!
# Kernel-checked derivation of the seven degree-20 six-root profiles

The p=3 centroid sieve uses seven p=17 survivor profiles. This file
reconstructs that list from the p=5 residue masses (5,5,10), the p=17
Lucas block-mass condition, and the centroid equation, under the already
recorded hypotheses M <= 6 and a simple centroid root.

The finite enumeration is formalized here. The p-adic transfer lemmas and
the degree-20 multiplicity cap remain external inputs.
-/

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace CasasAlvero

open Polynomial

def insertIntoOneBlock (x : Nat) : List (List Nat) → List (List (List Nat))
  | [] => []
  | block :: rest =>
      ((x :: block) :: rest) ::
        (insertIntoOneBlock x rest).map (fun partition => block :: partition)

def allSetPartitions : List Nat → List (List (List Nat))
  | [] => [[]]
  | x :: xs =>
      let tailPartitions := allSetPartitions xs
      tailPartitions.map (fun partition => [[x]] ++ partition) ++
        tailPartitions.flatMap (insertIntoOneBlock x)

def insertNatOrdered (x : Nat) : List Nat → List Nat
  | [] => [x]
  | y :: ys => if x ≤ y then x :: y :: ys else y :: insertNatOrdered x ys

def sortNats : List Nat → List Nat
  | [] => []
  | x :: xs => insertNatOrdered x (sortNats xs)

def partitionsGE (total slots lower : Nat) : List (List Nat) :=
  match slots with
  | 0 => if total == 0 then [[]] else []
  | slots + 1 =>
      (List.range (total - (slots + 1) * lower + 1)).flatMap
        (fun offset =>
          let first := lower + offset
          (partitionsGE (total - first) slots first).map
            (fun tail => first :: tail))

def simpleSixRootProfiles : List (List Nat) :=
  (partitionsGE 20 6 1).filter
    (fun profile =>
      profile.all (fun mass => mass <= 6) && profile.contains 1)

def degree20BlockMass (profile block : List Nat) : Nat :=
  block.foldl (fun total label => total + profile.getD label 0) 0

def degree20BlockWeights (profile : List Nat)
    (partition : List (List Nat)) : List Nat :=
  partition.map (degree20BlockMass profile)

def p5PartitionCompatible (profile : List Nat)
    (partition : List (List Nat)) : Bool :=
  decide (partition.length = 3) &&
    (sortNats (degree20BlockWeights profile partition) == [5, 5, 10])

def p5ProfileCompatible (profile : List Nat) : Bool :=
  (allSetPartitions (List.range 6)).any
    (p5PartitionCompatible profile)

def p5CompatibleProfiles : List (List Nat) :=
  simpleSixRootProfiles.filter p5ProfileCompatible

def p17BlockAllowed (w : Nat) : Bool :=
  Nat.choose 20 w % 17 != 0

def p17RawAdmissible (profile : List Nat)
    (partition : List (List Nat)) : Bool :=
  decide (2 ≤ partition.length) &&
    (degree20BlockWeights profile partition).all p17BlockAllowed

def p17CentroidBlock (partition : List (List Nat)) : List Nat :=
  (partition.find? (fun block => block.contains 0)).getD []

def p17OtherBlocks (partition : List (List Nat)) : List (List Nat) :=
  partition.filter (fun block => !(block.contains 0))

def p17CentroidMass (profile : List Nat)
    (partition : List (List Nat)) : Nat :=
  degree20BlockMass profile (p17CentroidBlock partition)

def p17OtherMasses (profile : List Nat)
    (partition : List (List Nat)) : List Nat :=
  (p17OtherBlocks partition).map (degree20BlockMass profile)

def p17OtherNonzeroMasses (profile : List Nat)
    (partition : List (List Nat)) : List Nat :=
  (p17OtherMasses profile partition).map (fun mass => mass % 17)
    |>.filter (fun residue => residue != 0)

def p17OtherZeroMasses (profile : List Nat)
    (partition : List (List Nat)) : List Nat :=
  (p17OtherMasses profile partition).filter
    (fun mass => mass % 17 == 0)

def p17CentroidFeasible (profile : List Nat)
    (partition : List (List Nat)) : Bool :=
  let active := p17OtherNonzeroMasses profile partition
  let inactive := p17OtherZeroMasses profile partition
  match active with
  | [] => decide ((p17OtherMasses profile partition).length = 1)
  | [_] => false
  | [a, b] => decide ((a + b) % 17 != 0) && decide (inactive.length = 0)
  | _ => false

def p17Pattern (profile : List Nat)
    (partition : List (List Nat)) : List Nat × Nat :=
  (sortNats (degree20BlockWeights profile partition),
    p17CentroidMass profile partition)

def p17Patterns (profile : List Nat) : List (List Nat × Nat) :=
  ((allSetPartitions (List.range 6)).filterMap
    (fun partition =>
      if p17RawAdmissible profile partition &&
          p17CentroidFeasible profile partition then
        some (p17Pattern profile partition)
      else none)).eraseDups

def p17PatternIsClassified (pattern : List Nat × Nat) : Bool :=
  pattern == ([3, 17], 3) ||
    pattern == ([1, 2, 17], 17) ||
    pattern == ([1, 1, 18], 1)

def p17ModelA : Polynomial (ZMod 17) :=
  X ^ 3 * (X - C (1 : ZMod 17)) ^ 17

def p17ModelB : Polynomial (ZMod 17) :=
  X ^ 17 * (X - C (15 : ZMod 17)) * (X - C (1 : ZMod 17)) ^ 2

def p17ModelC : Polynomial (ZMod 17) :=
  X * (X - C (1 : ZMod 17)) ^ 18 * (X - C (16 : ZMod 17))

def p17HasseCompatible (polynomial : Polynomial (ZMod 17))
    (roots : List (ZMod 17)) : Bool :=
  (List.range 19).all
    (fun index =>
      roots.any
        (fun root =>
          (Polynomial.hasseDeriv (index + 1) polynomial).eval root == 0))

def p17MissingHasseOrders (polynomial : Polynomial (ZMod 17))
    (roots : List (ZMod 17)) : List Nat :=
  (List.range 19).filter
    (fun index =>
      !(roots.any
        (fun root =>
          (Polynomial.hasseDeriv (index + 1) polynomial).eval root == 0)))
    |>.map (fun index => index + 1)

/-- With two nonzero block masses, the centroid equation determines
    the ratio of their nonzero residue positions.  This is valid over any
    field, so the classification does not assume the residue field is F_17. -/
theorem two_block_centroid_position_ratio
    {K : Type*} [Field K] {a b x y : K}
    (ha : a ≠ 0) (hy : y ≠ 0)
    (hcentroid : a * x + b * y = 0) :
    x / y = -b / a := by
  have hax : a * x = -b * y := by
    linear_combination hcentroid
  calc
    x / y = (a * x) / (a * y) := by
      field_simp [ha, hy]
      ring
    _ = (-b * y) / (a * y) := by rw [hax]
    _ = -b / a := by
      field_simp [ha, hy]
      ring

/-- The two two-active p=17 mass ratios, after setting the second
    residue position to 1, are exactly 15 and 16. -/
theorem p17_mass_1_to_2_ratio :
    -(2 : ZMod 17) / (1 : ZMod 17) = 15 := by
  decide +kernel

theorem p17_mass_18_to_1_ratio :
    -(1 : ZMod 17) / (18 : ZMod 17) = 16 := by
  decide +kernel

/-- The exact normalized residue polynomials determined by the three
    centroid-feasible block-mass patterns.  For one inactive block, scale
    its nonzero root to 1.  For two active blocks, the centroid equation
    fixes the ratio: the (1,2,17) pattern has coordinates (0,15,1), and
    the (1,1,18) pattern has coordinates (0,1,16). -/
def p17PatternHasseCompatible (pattern : List Nat × Nat) : Bool :=
  if pattern == ([3, 17], 3) then
    p17HasseCompatible p17ModelA [0, 1]
  else if pattern == ([1, 2, 17], 17) then
    p17HasseCompatible p17ModelB [0, 15, 1]
  else if pattern == ([1, 1, 18], 1) then
    p17HasseCompatible p17ModelC [0, 1, 16]
  else
    false

/-- The three canonical coordinate choices satisfy the centroid equation
    in F_17; the coordinates within each model are pairwise distinct. -/
theorem p17_canonical_centroid_equations :
    ((3 : ZMod 17) * 0 + (17 : ZMod 17) * 1 = 0) ∧
    ((17 : ZMod 17) * 0 + (1 : ZMod 17) * 15 +
      (2 : ZMod 17) * 1 = 0) ∧
    ((1 : ZMod 17) * 0 + (1 : ZMod 17) * 1 +
      (18 : ZMod 17) * 16 = 0) := by
  decide +kernel

theorem p17_canonical_roots_distinct :
    (0 : ZMod 17) ≠ 1 ∧
    (0 : ZMod 17) ≠ 15 ∧
    (15 : ZMod 17) ≠ 1 ∧
    (1 : ZMod 17) ≠ 16 ∧
    (0 : ZMod 17) ≠ 16 := by
  decide +kernel

theorem p17_pattern_A_is_hasse_compatible :
    p17PatternHasseCompatible ([3, 17], 3) = true := by
  decide +kernel

theorem p17_pattern_B_is_hasse_compatible :
    p17PatternHasseCompatible ([1, 2, 17], 17) = true := by
  decide +kernel

theorem p17_pattern_C_is_rejected :
    p17PatternHasseCompatible ([1, 1, 18], 1) = false := by
  decide +kernel

def reconstructedP17SixRootProfiles : List (List Nat) :=
  simpleSixRootProfiles.filter
    (fun profile =>
      p5ProfileCompatible profile &&
        (p17Patterns profile).any p17PatternHasseCompatible)

def p17SixRootProfiles : List (List Nat) :=
  [ [1, 1, 2, 5, 5, 6],
    [1, 2, 2, 4, 5, 6],
    [1, 2, 2, 5, 5, 5],
    [1, 2, 3, 3, 5, 6],
    [1, 2, 3, 4, 4, 6],
    [1, 2, 3, 4, 5, 5],
    [1, 2, 4, 4, 4, 5] ]

def p17LucasAllowedMasses : List Nat :=
  (List.range 20).filterMap
    (fun index =>
      let mass := index + 1
      if p17BlockAllowed mass then some mass else none)

theorem six_label_partition_count :
    (allSetPartitions (List.range 6)).length = 203 := by
  decide +kernel

theorem six_label_partitions_nodup :
    (allSetPartitions (List.range 6)).Nodup := by
  decide +kernel

theorem simple_six_root_profile_count :
    simpleSixRootProfiles.length = 19 := by
  decide +kernel

theorem p5_compatible_profile_count :
    p5CompatibleProfiles.length = 13 := by
  decide +kernel

theorem p17_lucas_allowed_masses :
    p17LucasAllowedMasses = [1, 2, 3, 17, 18, 19, 20] := by
  decide +kernel

theorem p17_no_three_active_coefficients :
    ∀ profile ∈ p5CompatibleProfiles,
      ∀ partition ∈ allSetPartitions (List.range 6),
        p17RawAdmissible profile partition = true →
        (p17OtherNonzeroMasses profile partition).length ≤ 2 := by
  decide +kernel

theorem p17_all_zero_has_one_other_block :
    ∀ profile ∈ p5CompatibleProfiles,
      ∀ partition ∈ allSetPartitions (List.range 6),
        p17RawAdmissible profile partition = true →
        (p17OtherNonzeroMasses profile partition).length = 0 →
        (p17OtherMasses profile partition).length = 1 := by
  decide +kernel

theorem p17_two_active_no_free_zero_block :
    ∀ profile ∈ p5CompatibleProfiles,
      ∀ partition ∈ allSetPartitions (List.range 6),
        p17RawAdmissible profile partition = true →
        (p17OtherNonzeroMasses profile partition).length = 2 →
        (p17OtherZeroMasses profile partition).length = 0 := by
  decide +kernel

theorem p17_centroid_patterns_classified :
    ∀ profile ∈ p5CompatibleProfiles,
      ∀ pattern ∈ p17Patterns profile,
        p17PatternIsClassified pattern = true := by
  decide +kernel

theorem p17_seven_profiles_reconstructed :
    reconstructedP17SixRootProfiles = p17SixRootProfiles := by
  decide +kernel

theorem p17_seven_profiles_count :
    reconstructedP17SixRootProfiles.length = 7 := by
  decide +kernel


theorem p17_model_A_is_hasse_CA :
    p17HasseCompatible p17ModelA [0, 1] = true := by
  decide +kernel

theorem p17_model_B_is_hasse_CA :
    p17HasseCompatible p17ModelB [0, 15, 1] = true := by
  decide +kernel

theorem p17_model_C_fails_exactly_at_order_18 :
    p17MissingHasseOrders p17ModelC [0, 1, 16] = [18] := by
  decide +kernel

/-- Reinterpret the three classified block-mass patterns by their
canonical residue polynomials. This links the Hasse filter used to recover
the seven profiles to the actual Hasse derivative computations below. -/
def p17PatternHasseByPolynomial (pattern : List Nat × Nat) : Bool :=
  if pattern == ([3, 17], 3) then
    p17HasseCompatible p17ModelA [0, 1]
  else if pattern == ([1, 2, 17], 17) then
    p17HasseCompatible p17ModelB [0, 15, 1]
  else if pattern == ([1, 1, 18], 1) then
    p17HasseCompatible p17ModelC [0, 1, 16]
  else false

theorem p17_pattern_hasse_flag_matches_models :
    ∀ pattern ∈ [([3, 17], 3), ([1, 2, 17], 17), ([1, 1, 18], 1)],
      p17PatternHasseCompatible pattern =
        p17PatternHasseByPolynomial pattern := by
  decide +kernel

#print axioms six_label_partition_count
#print axioms simple_six_root_profile_count
#print axioms p5_compatible_profile_count
#print axioms p17_no_three_active_coefficients
#print axioms p17_all_zero_has_one_other_block
#print axioms p17_two_active_no_free_zero_block
#print axioms p17_centroid_patterns_classified
#print axioms p17_seven_profiles_reconstructed
#print axioms p17_model_A_is_hasse_CA
#print axioms p17_model_B_is_hasse_CA
#print axioms p17_model_C_fails_exactly_at_order_18
#print axioms p17_pattern_hasse_flag_matches_models

end CasasAlvero
