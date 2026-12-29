import Mathlib

/-!
# Affine invariance of Hasse-derivative witnesses

Coefficient extraction in a Taylor expansion shows that an affine
translation and nonzero scaling transport a Hasse-derivative witness
without changing its original root label. This is the algebraic part of the
label-preserving p-adic reduction used in the degree-20 Casas–Alvero work.
-/

namespace Leinster.CasasAlvero

open Polynomial

/-- Hasse derivatives commute with an affine change of variable after
evaluating at corresponding points. This is valid over any commutative
semiring. -/
theorem hasseDeriv_comp_affine_eval
    {R : Type*} [CommSemiring R] (f : R[X]) (a b x : R) (k : ℕ) :
    (Polynomial.hasseDeriv k
      (f.comp (Polynomial.C a * Polynomial.X + Polynomial.C b))).eval x =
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

end Leinster.CasasAlvero
