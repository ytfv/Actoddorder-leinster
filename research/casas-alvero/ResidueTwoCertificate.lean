import Mathlib

namespace CasasAlvero.ResidueTwoCertificate

def a3 (a b x : ℤ) : ℤ := -(x^3+3*a*x^2+3*b*x)
def a4 (a b c y : ℤ) : ℤ := -(y^4+4*a*y^3+6*b*y^2+4*c*y)
def a5 (a b c d z : ℤ) : ℤ := -(z^5+5*a*z^4+10*b*z^3+10*c*z^2+5*d*z)
def digit60 (a b x y z : ℤ) : ℤ :=
  let c := a3 a b x
  let d := a4 a b c y
  let e := a5 a b c d z
  60*a+90*b+20*c-5*d+2*e

def splitValue (i : Fin 3) : ℤ := (i.val : ℤ) - 1

/-- All eight double-residue and twenty-seven split-residue rational patterns
have their integer first digit nonzero, dividing the displayed fixed integer. -/
theorem doubleCertificate :
    ∀ x y z : Fin 2,
      digit60 (-1) 1 (x.val : ℤ) (y.val : ℤ) (z.val : ℤ) ≠ 0 ∧
      digit60 (-1) 1 (x.val : ℤ) (y.val : ℤ) (z.val : ℤ) ∣ 1030342085627400 := by
  decide

theorem splitCertificate :
    ∀ x y z : Fin 3,
      digit60 0 (-1) (splitValue x) (splitValue y) (splitValue z) ≠ 0 ∧
      digit60 0 (-1) (splitValue x) (splitValue y) (splitValue z) ∣ 1030342085627400 := by
  decide

/-- Prime factors of the common multiple are precisely covered by this
explicit integer factorization. -/
theorem commonMultiple_factorization :
    (1030342085627400 : ℕ) = 2^3 * 3^3 * 5^2 * 7^2 * 13 * 23 * 41 * 43 * 83 * 89 := by
  decide

#print axioms doubleCertificate
#print axioms splitCertificate
#print axioms commonMultiple_factorization
end CasasAlvero.ResidueTwoCertificate
