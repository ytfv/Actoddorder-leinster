import Mathlib

/-!
# Exact-divisibility obstruction for the one-prime correction

If the auxiliary factor t is coprime to every other factor on the right
side of the exact equation, then divisibility forces t to divide 2.
Together with 2 | t, this pins t to 2. The cyclic-p^4 research note applies
this to t = (r+1)/p^4 under its CRT conditions.
-/

namespace Leinster

/--
If t divides 2A and is coprime to A, then t divides 2. If in addition
t is even, then t is exactly 2.
-/
theorem coprime_auxiliary_factor_eq_two
    (t A : ℕ) (hcop : Nat.Coprime t A)
    (hdiv : t ∣ 2 * A) (heven : 2 ∣ t) :
    t = 2 := by
  have hdiv' : t ∣ A * 2 := by
    simpa [Nat.mul_comm] using hdiv
  have ht : t ∣ 2 := hcop.dvd_of_dvd_mul_left hdiv'
  exact Nat.dvd_antisymm ht heven

/--
Specialisation to the proposed square-free-prime correction shape:
if t=(r+1)/p⁴ is coprime to the remaining right-hand factor and divides
twice that factor, while t is even, then r is forced to be 2p⁴-1.
-/
theorem one_prime_correction_forces_r
    (p r Q v : ℕ)
    (hp4 : p ^ 4 ∣ r + 1)
    (hcop : Nat.Coprime ((r + 1) / p ^ 4) (Q ^ (p + 1) * r * v))
    (hdiv : (r + 1) / p ^ 4 ∣ 2 * (Q ^ (p + 1) * r * v))
    (heven : 2 ∣ (r + 1) / p ^ 4) :
    r + 1 = 2 * p ^ 4 := by
  have ht : (r + 1) / p ^ 4 = 2 :=
    coprime_auxiliary_factor_eq_two
      ((r + 1) / p ^ 4) (Q ^ (p + 1) * r * v) hcop hdiv heven
  calc
    r + 1 = p ^ 4 * ((r + 1) / p ^ 4) := by
      exact (Nat.mul_div_cancel' hp4).symm
    _ = p ^ 4 * 2 := by rw [ht]
    _ = 2 * p ^ 4 := by omega


/--
The forced value r+1=2p⁴ is incompatible with a module prime q>p⁴
that divides Q, when the CRT condition makes Q divide r-1.
This isolates the final contradiction in the one-prime correction no-go.
-/
theorem one_prime_correction_module_prime_contradiction
    (p r Q q : ℕ)
    (hqLarge : p ^ 4 < q)
    (hqCoprimeTwo : Nat.Coprime q 2)
    (hqQ : q ∣ Q)
    (hQ : Q ∣ r - 1)
    (hr : r + 1 = 2 * p ^ 4)
    (hpositive : 0 < p ^ 4 - 1) : False := by
  have hqr : q ∣ r - 1 := dvd_trans hqQ hQ
  have hfactor : r - 1 = 2 * (p ^ 4 - 1) := by omega
  rw [hfactor] at hqr
  have hsmall : q ∣ p ^ 4 - 1 :=
    hqCoprimeTwo.dvd_of_dvd_mul_left (by simpa [Nat.mul_comm] using hqr)
  have hle : q ≤ p ^ 4 - 1 := Nat.le_of_dvd hpositive hsmall
  omega

end Leinster
