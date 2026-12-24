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

/-- The defining semidirect-product relation. -/
theorem B_A_relation : B * A = A ^ 2 * B := by
  decide

/-- The three eigenvalues of A are pairwise distinct. -/
theorem eigenvalues_distinct :
    (7 : F) ≠ 20 ∧ (7 : F) ≠ 23 ∧ (20 : F) ≠ 23 := by
  norm_num

/-- The eigenvalues of the dual action are disjoint from those of A. -/
theorem dual_eigenvalues_disjoint :
    ({(7 : F), 20, 23} : Finset F) ∩
      ({25, 16, 24} : Finset F) = ∅ := by
  decide

end Leinster.OddModule


namespace Leinster.OddModule

/-! ## Exact nontriviality and dual-character certificates

The identities above show that the proposed generators have orders dividing
7 and 3.  The following certificates rule out the identity cases.  Together
with primality of 7 and 3, these are the elementary inputs needed to prove
that the generated cyclic subgroups have exact orders 7 and 3.
-/

/-- The diagonal generator is not the identity. -/
theorem A_ne_one : A ≠ 1 := by
  decide

/-- The coordinate permutation is not the identity. -/
theorem B_ne_one : B ≠ 1 := by
  decide

/-- The inverse of the first eigenvalue is 25 in F_29. -/
theorem eigenvalue_0_inverse : (7 : F) * 25 = 1 := by
  norm_num

/-- The inverse of the second eigenvalue is 16 in F_29. -/
theorem eigenvalue_1_inverse : (20 : F) * 16 = 1 := by
  norm_num

/-- The inverse of the third eigenvalue is 24 in F_29. -/
theorem eigenvalue_2_inverse : (23 : F) * 24 = 1 := by
  norm_num

/-- The proposed dual eigenvalues are exactly the coordinatewise inverses. -/
theorem dual_eigenvalues_are_inverses :
    (7 : F) * 25 = 1 ∧ (20 : F) * 16 = 1 ∧ (23 : F) * 24 = 1 := by
  exact ⟨eigenvalue_0_inverse, eigenvalue_1_inverse, eigenvalue_2_inverse⟩

/-- The three dual eigenvalues are pairwise distinct. -/
theorem dual_eigenvalues_distinct :
    (25 : F) ≠ 16 ∧ (25 : F) ≠ 24 ∧ (16 : F) ≠ 24 := by
  norm_num

/-- Neither the original nor dual eigenvalue set contains zero. -/
theorem eigenvalues_nonzero :
    (7 : F) ≠ 0 ∧ (20 : F) ≠ 0 ∧ (23 : F) ≠ 0 ∧
    (25 : F) ≠ 0 ∧ (16 : F) ≠ 0 ∧ (24 : F) ≠ 0 := by
  norm_num


end Leinster.OddModule
