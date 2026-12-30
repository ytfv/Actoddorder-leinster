import Mathlib

/-!
# Arithmetic pivot of the split primitive-torsion obstruction

These lemmas verify the elementary square/trace identities and parity
obstruction, not the group-theoretic reduction to them or the Springer theorem.
-/

namespace Springer.SplitTorsionArithmetic

private theorem square_mod_four (x : ℕ) :
    x ^ 2 % 4 = 0 ∨ x ^ 2 % 4 = 1 := by
  have hx : x % 4 < 4 := Nat.mod_lt _ (by decide)
  have hc : x % 4 = 0 ∨ x % 4 = 1 ∨ x % 4 = 2 ∨ x % 4 = 3 := by omega
  rw [pow_two, Nat.mul_mod]
  rcases hc with h | h | h | h <;> norm_num [h]

private theorem odd_square_mod_four (x : ℕ) (hx : x % 2 = 1) :
    x ^ 2 % 4 = 1 := by
  have hlt : x % 4 < 4 := Nat.mod_lt _ (by decide)
  have hc : x % 4 = 1 ∨ x % 4 = 3 := by omega
  rw [pow_two, Nat.mul_mod]
  rcases hc with h | h <;> norm_num [h]

private theorem even_square_mod_four (x : ℕ) (hx : x % 2 = 0) :
    x ^ 2 % 4 = 0 := by
  have hlt : x % 4 < 4 := Nat.mod_lt _ (by decide)
  have hc : x % 4 = 0 ∨ x % 4 = 2 := by omega
  rw [pow_two, Nat.mul_mod]
  rcases hc with h | h <;> norm_num [h]

private theorem odd_pow_mod_two (b : ℕ) (hb : b % 2 = 1) (n : ℕ) :
    b ^ n % 2 = 1 := by
  induction n with
  | zero => norm_num
  | succ n ih => rw [pow_succ, Nat.mul_mod, ih, hb] <;> norm_num

/-- A power of two coprime to the denominator in the Pell identity is 1. -/
theorem power_two_pell_obstruction (A b k n : ℕ)
    (hcop : Nat.Coprime (2 ^ k) b)
    (h : A ^ 2 = (2 ^ k) ^ 2 + 3 * b ^ (2 * n)) : k = 0 := by
  cases k with
  | zero => rfl
  | succ k =>
    exfalso
    have hdiv : 2 ∣ (2 ^ (k + 1) : ℕ) := by
      refine ⟨2 ^ k, ?_⟩
      rw [pow_succ]
      ring
    have hnb : ¬ 2 ∣ b := by
      intro hdb
      have hg := Nat.dvd_gcd hdiv hdb
      change Nat.gcd (2 ^ (k + 1)) b = 1 at hcop
      rw [hcop] at hg
      norm_num at hg
    have hb : b % 2 = 1 := by
      have hnz : b % 2 ≠ 0 := fun h0 =>
        hnb (Nat.dvd_iff_mod_eq_zero.mpr h0)
      have hlt : b % 2 < 2 := Nat.mod_lt _ (by decide)
      omega
    have he : (2 ^ (k + 1) : ℕ) % 2 = 0 :=
      Nat.dvd_iff_mod_eq_zero.mp hdiv
    have hE : (2 ^ (k + 1) : ℕ) ^ 2 % 4 = 0 :=
      even_square_mod_four _ he
    have hB : b ^ (2 * n) % 4 = 1 := by
      rw [mul_comm 2 n, pow_mul]
      exact odd_square_mod_four _ (odd_pow_mod_two b hb n)
    have hmod : A ^ 2 % 4 = 3 := by
      calc
        A ^ 2 % 4 = ((2 ^ (k + 1)) ^ 2 + 3 * b ^ (2 * n)) % 4 :=
          congrArg (fun x : ℕ => x % 4) h
        _ = 3 := by rw [Nat.add_mod, hE, Nat.mul_mod, hB] <;> norm_num
    rcases square_mod_four A with ha | ha <;> omega

/-- The split Fricke relation and the order-three trace relation combine
into the Pell-type identity. -/
theorem split_order_three_identity (y z d u P : ℚ)
    (hFricke : d ^ 2 = y ^ 2 + z ^ 2 - 4)
    (hrel : (z * u) ^ 2 = 1)
    (hCheb : P ^ 2 - 4 = (y ^ 2 - 4) * u ^ 2) :
    (d * u) ^ 2 = P ^ 2 - 3 := by
  linear_combination u ^ 2 * hFricke + hrel - hCheb

/-- The final strict inequality when the Chebyshev trace is hyperbolic. -/
theorem hyperbolic_pell_impossible (A b : ℚ)
    (h : A ^ 2 = 1 + 3 * b ^ 2)
    (hb : 1 ≤ b) (hA : 2 * b < A) : False := by
  have h1 : 0 ≤ (b - 1) * (b + 1) :=
    mul_nonneg (by linarith) (by linarith)
  have h2 : 0 < (A - 2 * b) * (A + 2 * b) :=
    mul_pos (by linarith) (by linarith)
  nlinarith

#print axioms power_two_pell_obstruction
#print axioms split_order_three_identity
#print axioms hyperbolic_pell_impossible

end Springer.SplitTorsionArithmetic
