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
The reduced-denominator form of Euclid cancellation: if D is coprime to
the fixed numerator C and D divides C * (R * U * P), then D divides
the correction order R * U * P. This is the form needed when the
denominator has first been reduced by its gcd with the target numerator.
-/
theorem kernelPrime_denominator_support_general
    (D C P R U : ℕ)
    (hDC : Nat.Coprime D C)
    (hdiv : D ∣ C * (R * U * P)) :
    D ∣ R * U * P :=
  hDC.dvd_of_dvd_mul_left hdiv

/--
If D is also coprime to P, the module-prime part can be cancelled too.
-/
theorem kernelPrime_denominator_support
    (D C P R U : ℕ)
    (hDC : Nat.Coprime D C)
    (hDP : Nat.Coprime D P)
    (hdiv : D ∣ C * (R * U * P)) :
    D ∣ R * U := by
  have h₁ : D ∣ R * U * P :=
    kernelPrime_denominator_support_general D C P R U hDC hdiv
  exact hDP.dvd_of_dvd_mul_right h₁

/--
Cross-multiplying the prime-kernel correction equation gives the
reduced-denominator support conclusion. Here T stands for the product
of the correction numerators, while U is the product of their kernel
primes. The denominator D is assumed already coprime to the fixed
numerator C.
-/
theorem kernelPrime_denominator_support_general_of_identity
    (D C P R U T : ℕ)
    (hDC : Nat.Coprime D C)
    (h : D * T = C * (R * U * P)) :
    D ∣ R * U * P := by
  apply kernelPrime_denominator_support_general D C P R U hDC
  refine ⟨T, ?_⟩
  simpa [Nat.mul_assoc] using h.symm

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


/--
The reduced denominator of a rational target must divide the correction
group order. If D*T = C*X, then D/gcd(D,C) divides X.
-/
theorem kernelPrime_reduced_denominator_support
    (D C X T : ℕ)
    (hD : 0 < D)
    (h : D * T = C * X) :
    D / Nat.gcd D C ∣ X := by
  let g := Nat.gcd D C
  have hg : 0 < g := Nat.gcd_pos_of_pos_left C hD
  have hcop : Nat.Coprime (D / g) (C / g) :=
    Nat.coprime_div_gcd_div_gcd hg
  have hDmul : (D / g) * g = D :=
    Nat.div_mul_cancel (Nat.gcd_dvd_left D C)
  have hCmul : (C / g) * g = C :=
    Nat.div_mul_cancel (Nat.gcd_dvd_right D C)
  have hcancel : (D / g) * T = (C / g) * X := by
    apply Nat.mul_left_cancel hg
    calc
      g * ((D / g) * T) = (g * (D / g)) * T := by ac_rfl
      _ = D * T := by rw [Nat.mul_comm g (D / g), hDmul]
      _ = C * X := h
      _ = (g * (C / g)) * X := by rw [Nat.mul_comm g (C / g), hCmul]
      _ = g * ((C / g) * X) := by ac_rfl
  exact hcop.dvd_of_dvd_mul_left ⟨T, hcancel⟩


/--
A product of two odd normal-subgroup sums cannot satisfy the Leinster
equation, since the right side is even. This is the parity obstruction
for a correction made solely from odd-kernel Frobenius factors.
-/
theorem odd_normal_sum_product_not_leinster
    (Dcore Dcorr order : ℕ)
    (hcore : Odd Dcore)
    (hcorr : Odd Dcorr)
    (h : Dcore * Dcorr = 2 * order) :
    False := by
  rcases hcore with ⟨a, ha⟩
  rcases hcorr with ⟨b, hb⟩
  rw [ha, hb] at h
  omega

/--
The normal-subgroup sum 1+u(1+q) of a prime-kernel Frobenius factor
is odd when both kernel and complement orders are odd.
-/
theorem frobenius_prime_kernel_sum_odd
    (u q : ℕ) (hu : Odd u) (hq : Odd q) :
    Odd (1 + u * (1 + q)) := by
  rcases hu with ⟨a, ha⟩
  rcases hq with ⟨b, hb⟩
  refine ⟨a + (2 * a + 1) * b, ?_⟩
  rw [ha, hb]
  omega

/--
A cyclic prime correction of odd order has even normal-subgroup sum.
-/
theorem cyclic_odd_prime_correction_sum_even
    (ell : ℕ) (hell : Odd ell) :
    Even (ell + 1) := by
  rcases hell with ⟨k, hk⟩
  refine ⟨k + 1, ?_⟩
  omega

end Leinster
