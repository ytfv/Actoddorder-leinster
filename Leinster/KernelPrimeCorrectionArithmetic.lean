import Mathlib

/-!
# Denominator support for the kernel-prime correction equation

The exact correction-ratio identity forces the denominator of the core
normal-subgroup sum to be supported on the auxiliary correction primes,
provided it is coprime to the fixed core order factors. This isolates a
necessary arithmetic condition before any prime-search argument.
-/

namespace Leinster

/--
Euclid cancellation in the form needed for the kernel-prime correction:
if D is coprime to C and P, and D divides C * (R * U * P), then
D divides R * U.
-/
theorem kernelPrime_denominator_support
    (D C P R U : ℕ)
    (hDC : Nat.Coprime D C)
    (hDP : Nat.Coprime D P)
    (hdiv : D ∣ C * (R * U * P)) :
    D ∣ R * U := by
  have h₁ : D ∣ R * U * P :=
    hDC.dvd_of_dvd_mul_left hdiv
  exact hDP.dvd_of_dvd_mul_right h₁

/--
Cross-multiplying the prime-kernel correction equation gives the
denominator-support conclusion. Here T stands for the product of the
correction numerators, while U is the product of their kernel primes.
-/
theorem kernelPrime_denominator_support_of_identity
    (D C P R U T : ℕ)
    (hDC : Nat.Coprime D C)
    (hDP : Nat.Coprime D P)
    (h : D * T = C * (R * U * P)) :
    D ∣ R * U := by
  apply kernelPrime_denominator_support D C P R U hDC hDP
  refine ⟨T, ?_⟩
  simpa [Nat.mul_assoc] using h.symm

/--
In the intended application, C is 2*p^4*P and the right side contains
one further copy of P from the module-prime denominators.
-/
theorem kernelPrime_denominator_support_special
    (D p P R U T : ℕ)
    (hD : Nat.Coprime D (2 * p ^ 4 * P))
    (hP : Nat.Coprime D P)
    (h : D * T = (2 * p ^ 4 * P) * (R * U * P)) :
    D ∣ R * U := by
  exact kernelPrime_denominator_support_of_identity
    D (2 * p ^ 4 * P) P R U T hD hP h

end Leinster
