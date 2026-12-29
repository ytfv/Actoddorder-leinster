import Mathlib

/-!
# Critical-witness coefficient-lift identities

These are the exact finite binomial identities used in
critical_witness_coefficient_lift.md.  The p-adic valuation argument and
the Frobenius quotient application are recorded in the accompanying
mathematical note and are not claimed to be formalized by this file.
-/

namespace CasasAlvero.CriticalWitnessLift

/-- Split a choice of q+r objects into a q-block and an r-block. -/
theorem choose_high_factor_identity (n q r : ℕ) (hqr : q + r ≤ n) :
    n.choose (q + r) * (q + r).choose q =
      n.choose q * (n - q).choose r := by
  have h := Nat.choose_mul (show r + q ≤ n by omega)
  simpa [Nat.add_comm, Nat.add_sub_cancel_right] using h

/-- The coefficient identity used to factor the Hasse derivative of
order n-q in binomial-normalized Taylor coordinates. -/
theorem choose_derivative_split_identity (n q i : ℕ)
    (hi : i ≤ q) (hq : q ≤ n) :
    n.choose q * q.choose i =
      n.choose i * (n - i).choose (q - i) := by
  have h := Nat.choose_mul (show (q - i) + i ≤ n by omega)
  simpa [Nat.sub_add_cancel hi, Nat.add_sub_cancel_right] using h

#print axioms choose_high_factor_identity
#print axioms choose_derivative_split_identity

end CasasAlvero.CriticalWitnessLift
