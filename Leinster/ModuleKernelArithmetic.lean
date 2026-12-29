import Mathlib

/-!
Exact arithmetic for the mixed elementary-abelian kernel
(C_7)^2 × C_13 × C_19.  The common order-three scalar is 653 modulo
1729 = 7·13·19.
-/

namespace Leinster

private theorem zmod_nat_eq {n a b : ℕ} (h : a % n = b % n) :
    (a : ZMod n) = b := by
  rw [ZMod.natCast_eq_natCast_iff']
  exact h

private theorem zmod_nat_pow_eq {n a k b : ℕ}
    (h : a ^ k % n = b % n) :
    (a : ZMod n) ^ k = b := by
  simpa only [Nat.cast_pow] using
    (zmod_nat_eq (n := n) (a := a ^ k) (b := b) h)

/-- The scalar 653 has exact order three modulo 1729, and 652 is a unit. -/
theorem moduleKernel_scalar_modulus_order_three :
    (653 : ZMod 1729) ^ 3 = 1 ∧
    (653 : ZMod 1729) ≠ 1 ∧
    IsUnit ((653 : ZMod 1729) - 1) := by
  refine ⟨?_, ?_, ?_⟩
  · exact zmod_nat_pow_eq (by norm_num)
  · intro h
    have hh : 653 % 1729 = 1 % 1729 :=
      (ZMod.natCast_eq_natCast_iff' 653 1 1729).mp h
    norm_num at hh
  · have hunit : IsUnit (652 : ZMod 1729) :=
      (ZMod.isUnit_iff_coprime 652 1729).2 (by norm_num [Nat.Coprime])
    have hsub : (653 : ZMod 1729) - 1 = (652 : ZMod 1729) := by
      norm_num
    rw [hsub]
    exact hunit

/-- An explicit inverse for the common scalar modulo 1729. -/
theorem moduleKernel_scalar_inverse :
    (653 : ZMod 1729) * 1075 = 1 := by
  norm_num

/-- The scalar-minus-one inverse used in the commutator calculation. -/
theorem moduleKernel_commutator_scalar_inverse :
    ((653 : ZMod 1729) - 1) * 358 = 1 := by
  have h : (652 : ZMod 1729) * 358 = 1 := by
    norm_num
  have hsub : (653 : ZMod 1729) - 1 = (652 : ZMod 1729) := by
    norm_num
  rw [hsub]
  exact h

/-- The scalar 653 reduces to 2, 3, and 7 on the three prime components. -/
theorem moduleKernel_common_scalar :
    (653 : ZMod 7) = 2 ∧
    (653 : ZMod 13) = 3 ∧
    (653 : ZMod 19) = 7 := by
  exact ⟨zmod_nat_eq (n := 7) (a := 653) (b := 2) (by norm_num),
    zmod_nat_eq (n := 13) (a := 653) (b := 3) (by norm_num),
    zmod_nat_eq (n := 19) (a := 653) (b := 7) (by norm_num)⟩

/-- The scalar-minus-one elements are units on all three components. -/
theorem moduleKernel_common_scalar_minus_one_units :
    IsUnit ((653 : ZMod 7) - 1) ∧
    IsUnit ((653 : ZMod 13) - 1) ∧
    IsUnit ((653 : ZMod 19) - 1) := by
  have h7 : IsUnit (1 : ZMod 7) :=
    (ZMod.isUnit_iff_coprime 1 7).2 (by norm_num [Nat.Coprime])
  have h13 : IsUnit (2 : ZMod 13) :=
    (ZMod.isUnit_iff_coprime 2 13).2 (by norm_num [Nat.Coprime])
  have h19 : IsUnit (6 : ZMod 19) :=
    (ZMod.isUnit_iff_coprime 6 19).2 (by norm_num [Nat.Coprime])
  have h7eq : (653 : ZMod 7) - 1 = (1 : ZMod 7) := by norm_num
  have h13eq : (653 : ZMod 13) - 1 = (2 : ZMod 13) := by norm_num
  have h19eq : (653 : ZMod 19) - 1 = (6 : ZMod 19) := by norm_num
  exact ⟨h7eq ▸ h7, h13eq ▸ h13, h19eq ▸ h19⟩

/-- The common scalar has order three on every prime component. -/
theorem moduleKernel_common_scalar_order_three :
    (653 : ZMod 7) ^ 3 = 1 ∧
    (653 : ZMod 13) ^ 3 = 1 ∧
    (653 : ZMod 19) ^ 3 = 1 ∧
    (653 : ZMod 7) ≠ 1 ∧
    (653 : ZMod 13) ≠ 1 ∧
    (653 : ZMod 19) ≠ 1 := by
  refine ⟨zmod_nat_pow_eq (n := 7) (a := 653) (k := 3) (b := 1) (by norm_num),
    zmod_nat_pow_eq (n := 13) (a := 653) (k := 3) (b := 1) (by norm_num),
    zmod_nat_pow_eq (n := 19) (a := 653) (k := 3) (b := 1) (by norm_num),
    ?_, ?_, ?_⟩
  · intro h
    have hh : 653 % 7 = 1 % 7 :=
      (ZMod.natCast_eq_natCast_iff' 653 1 7).mp h
    norm_num at hh
  · intro h
    have hh : 653 % 13 = 1 % 13 :=
      (ZMod.natCast_eq_natCast_iff' 653 1 13).mp h
    norm_num at hh
  · intro h
    have hh : 653 % 19 = 1 % 19 :=
      (ZMod.natCast_eq_natCast_iff' 653 1 19).mp h
    norm_num at hh

/-- The component scalars are respectively 2, 3, and 7. -/
theorem moduleKernel_scalar_cube :
    (2 : ZMod 7) ^ 3 = 1 ∧
    (3 : ZMod 13) ^ 3 = 1 ∧
    (7 : ZMod 19) ^ 3 = 1 := by
  exact ⟨zmod_nat_pow_eq (n := 7) (a := 2) (k := 3) (b := 1) (by norm_num),
    zmod_nat_pow_eq (n := 13) (a := 3) (k := 3) (b := 1) (by norm_num),
    zmod_nat_pow_eq (n := 19) (a := 7) (k := 3) (b := 1) (by norm_num)⟩

/-- None of the component scalars is the identity. -/
theorem moduleKernel_scalar_nontrivial :
    (2 : ZMod 7) ≠ 1 ∧
    (3 : ZMod 13) ≠ 1 ∧
    (7 : ZMod 19) ≠ 1 := by
  refine ⟨?_, ?_, ?_⟩
  · intro h
    have hh : 2 % 7 = 1 % 7 :=
      (ZMod.natCast_eq_natCast_iff' 2 1 7).mp h
    norm_num at hh
  · intro h
    have hh : 3 % 13 = 1 % 13 :=
      (ZMod.natCast_eq_natCast_iff' 3 1 13).mp h
    norm_num at hh
  · intro h
    have hh : 7 % 19 = 1 % 19 :=
      (ZMod.natCast_eq_natCast_iff' 7 1 19).mp h
    norm_num at hh

/-- Each scalar-minus-one is a unit, as required for the Frobenius action. -/
theorem moduleKernel_scalar_minus_one_units :
    IsUnit ((2 : ZMod 7) - 1) ∧
    IsUnit ((3 : ZMod 13) - 1) ∧
    IsUnit ((7 : ZMod 19) - 1) := by
  have h7 : IsUnit (1 : ZMod 7) :=
    (ZMod.isUnit_iff_coprime 1 7).2 (by norm_num [Nat.Coprime])
  have h13 : IsUnit (2 : ZMod 13) :=
    (ZMod.isUnit_iff_coprime 2 13).2 (by norm_num [Nat.Coprime])
  have h19 : IsUnit (6 : ZMod 19) :=
    (ZMod.isUnit_iff_coprime 6 19).2 (by norm_num [Nat.Coprime])
  have h7eq : (2 : ZMod 7) - 1 = (1 : ZMod 7) := by norm_num
  have h13eq : (3 : ZMod 13) - 1 = (2 : ZMod 13) := by norm_num
  have h19eq : (7 : ZMod 19) - 1 = (6 : ZMod 19) := by norm_num
  exact ⟨h7eq ▸ h7, h13eq ▸ h13, h19eq ▸ h19⟩

end Leinster
