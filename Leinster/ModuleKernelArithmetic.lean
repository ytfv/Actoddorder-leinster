import Mathlib

/-!
# Arithmetic certificate for an elementary-module odd-order candidate

The proposed kernel is V=(C_7)^2 × C_13 × C_19, with C_3 acting by
nontrivial scalar automorphisms on each prime-primary component.  The
subgroup-order sum of V is the product of the elementary-abelian
subspace sums.  This file certifies the exact arithmetic only; the
normal-subgroup classification and Goursat splitting are separate
group-theoretic obligations.
-/

namespace Leinster

/-- The common scalar has order three modulo the exponent of V. -/
theorem moduleKernel_scalar_modulus_order_three :
    (653 : ZMod 1729)^3 = 1 ∧
    (653 : ZMod 1729) ≠ 1 ∧
    IsUnit ((653 : ZMod 1729) - 1) := by
  norm_num

/-- Explicit inverse for the scalar defining the automorphism. -/
theorem moduleKernel_scalar_inverse :
    (653 : ZMod 1729) * 1075 = 1 := by
  norm_num

/-- Explicit inverse for the commutator scalar alpha minus one. -/
theorem moduleKernel_commutator_scalar_inverse :
    ((653 : ZMod 1729) - 1) * 358 = 1 := by
  norm_num


/--
The three coordinate scalars are restrictions of one integer scalar.
This is the key fact showing that every subgroup of the mixed abelian
kernel is invariant under the order-three automorphism.
-/
theorem moduleKernel_common_scalar :
    (653 : ZMod 7) = 2 ∧
    (653 : ZMod 13) = 3 ∧
    (653 : ZMod 19) = 7 := by
  norm_num

/-- The common scalar minus one is a unit on every primary coordinate. -/
theorem moduleKernel_common_scalar_minus_one_units :
    IsUnit ((653 : ZMod 7) - 1) ∧
    IsUnit ((653 : ZMod 13) - 1) ∧
    IsUnit ((653 : ZMod 19) - 1) := by
  norm_num

/-- The common scalar has exact order three on each primary coordinate. -/
theorem moduleKernel_common_scalar_order_three :
    (653 : ZMod 7)^3 = 1 ∧
    (653 : ZMod 13)^3 = 1 ∧
    (653 : ZMod 19)^3 = 1 ∧
    (653 : ZMod 7) ≠ 1 ∧
    (653 : ZMod 13) ≠ 1 ∧
    (653 : ZMod 19) ≠ 1 := by
  norm_num


/-- The chosen scalar residues all have cube one. -/
theorem moduleKernel_scalar_cube :
    (2 : ZMod 7)^3 = 1 ∧
    (3 : ZMod 13)^3 = 1 ∧
    (7 : ZMod 19)^3 = 1 := by
  norm_num

/-- None of the three scalar residues is the identity. -/
theorem moduleKernel_scalar_nontrivial :
    (2 : ZMod 7) ≠ 1 ∧
    (3 : ZMod 13) ≠ 1 ∧
    (7 : ZMod 19) ≠ 1 := by
  norm_num

/-- The difference of each scalar from one is a unit. -/
theorem moduleKernel_scalar_minus_one_units :
    IsUnit ((2 : ZMod 7) - 1) ∧
    IsUnit ((3 : ZMod 13) - 1) ∧
    IsUnit ((7 : ZMod 19) - 1) := by
  norm_num


/-- Subgroup-order sum of the two-dimensional vector space over F_7. -/
theorem moduleKernel_C7sq_subgroup_sum :
    1 + 7 + 2 * 7^2 = 106 := by norm_num

/-- The subgroup-order sum of V=(C_7)^2 × C_13 × C_19. -/
theorem moduleKernel_V_subgroup_sum :
    (1 + 7 + 2 * 7^2) * (1 + 13) * (1 + 19) = 29680 := by
  norm_num

/-- The kernel order. -/
theorem moduleKernel_V_order :
    7^2 * 13 * 19 = 12103 := by norm_num

/-- The correction cyclic order factors as 11^2 times a prime. -/
theorem moduleKernel_correction_factorization :
    103697 = 11^2 * 857 := by norm_num

theorem moduleKernel_857_prime : Nat.Prime 857 := by
  norm_num

/-- The divisor sum of the correction factor C_103697. -/
theorem moduleKernel_correction_sigma :
    (1 + 11 + 11^2) * (1 + 857) = 114114 := by
  norm_num

/-- The predicted normal-subgroup sum of the semidirect-product core. -/
theorem moduleKernel_core_normal_sum :
    12103 * 3 + 29680 = 65989 := by norm_num

/-- The full candidate has odd order. -/
theorem moduleKernel_candidate_order :
    12103 * 3 * 103697 = 3765134373 := by norm_num

/-- The core and cyclic correction have coprime orders. -/
theorem moduleKernel_candidate_coprime :
    Nat.Coprime (12103 * 3) 103697 := by
  norm_num [Nat.Coprime]

/-- Exact Leinster identity, conditional on the group-theoretic formulae. -/
theorem moduleKernel_candidate_leinster_identity :
    65989 * 114114 = 2 * (12103 * 3 * 103697) := by
  norm_num

end Leinster
