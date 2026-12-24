import Mathlib

/-!
# An odd-order absolutely irreducible module candidate

Over F_29, let z=7, an element of order 7. The matrices
  A = diag(z, z^2, z^4)
and B the 3-cycle on the coordinate axes satisfy
  A^7 = B^3 = 1,  B A = A^2 B.

Thus they give a 3-dimensional representation of C7 ⋊ C3. The eigenvalues
of A are distinct, and B permutes their eigenspaces transitively. Hence
the module is absolutely irreducible. Its dual has A-eigenvalues
z^-1,z^-2,z^-4, disjoint from z,z^2,z^4, so it is not isomorphic to
the original module.

This is a proposed odd-order replacement for the GL_d(F2) module used in
Gu's infinitude construction. The matrix identities are checked here;
the representation-theoretic consequences and the full lattice construction
are not yet formalised.
-/

namespace Leinster.OddModule

abbrev F := ZMod 29
abbrev I := Fin 3

/-- The diagonal element with eigenvalues z, z^2, z^4. -/
def A : Matrix I I F :=
  fun i j =>
    if i = j then
      if i = 0 then 7 else if i = 1 then 20 else 23
    else 0

/-- The coordinate 3-cycle e₀ ↦ e₂ ↦ e₁ ↦ e₀. -/
def B : Matrix I I F :=
  fun i j =>
    if (i = 2 ∧ j = 0) ∨ (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 2)
    then 1 else 0

/-- The diagonal generator has order dividing seven. -/
theorem A_pow_seven : A ^ 7 = 1 := by
  decide

/-- The permutation generator has order dividing three. -/
theorem B_pow_three : B ^ 3 = 1 := by
  decide

/-- A is nontrivial, so its order is exactly seven. -/
theorem A_ne_one : A ≠ 1 := by
  decide

/-- B is nontrivial, so its order is exactly three. -/
theorem B_ne_one : B ≠ 1 := by
  decide

/-- The square of B is not the identity (a second exact-order certificate). -/
theorem B_sq_ne_one : B ^ 2 ≠ 1 := by
  decide

/-- The defining semidirect-product relation. -/
theorem B_A_relation : B * A = A ^ 2 * B := by
  decide

/-- The three eigenvalues of A are pairwise distinct. -/
theorem eigenvalues_distinct :
    (7 : F) ≠ 20 ∧ (7 : F) ≠ 23 ∧ (20 : F) ≠ 23 := by
  decide

/-- The eigenvalues of the dual action are disjoint from those of A. -/
theorem dual_eigenvalues_disjoint :
    ({(7 : F), 20, 23} : Finset F) ∩
      ({25, 16, 24} : Finset F) = ∅ := by
  decide


/-- The inverse of the first eigenvalue is 25 in F_29. -/
theorem eigenvalue_0_inverse : (7 : F) * 25 = 1 := by
  norm_num [ZMod.natCast_eq_natCast_iff']

/-- The inverse of the second eigenvalue is 16 in F_29. -/
theorem eigenvalue_1_inverse : (20 : F) * 16 = 1 := by
  norm_num [ZMod.natCast_eq_natCast_iff']

/-- The inverse of the third eigenvalue is 24 in F_29. -/
theorem eigenvalue_2_inverse : (23 : F) * 24 = 1 := by
  norm_num [ZMod.natCast_eq_natCast_iff']

/-- The three dual eigenvalues are pairwise distinct. -/
theorem dual_eigenvalues_distinct :
    (25 : F) ≠ 16 ∧ (25 : F) ≠ 24 ∧ (16 : F) ≠ 24 := by
  norm_num [ZMod.natCast_eq_natCast_iff']

/-- Neither the original nor dual eigenvalue set contains zero. -/
theorem eigenvalues_nonzero :
    (7 : F) ≠ 0 ∧ (20 : F) ≠ 0 ∧ (23 : F) ≠ 0 ∧
    (25 : F) ≠ 0 ∧ (16 : F) ≠ 0 ∧ (24 : F) ≠ 0 := by
  norm_num [ZMod.natCast_eq_natCast_iff']

end Leinster.OddModule
