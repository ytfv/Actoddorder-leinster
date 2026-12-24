import Leinster.CyclicP4Blocks

/-!
# Congruence obstruction for the mixed-conductor lattice

All profile-dependent terms in the mixed-conductor formula carry a factor
of p^2. Consequently every profile, and every multi-block product built
from such profiles, has a fixed residue modulo p^2. This is a necessary
congruence condition for any exact correction equation; it is not a
lattice-coverage theorem.
-/

namespace Leinster

/-- The mixed-conductor subgroup sum is independent of the profile modulo p². -/
theorem cyclicP4MixedBlockSum_mod_p_sq (p q c2 c3 : ℕ) :
    Nat.ModEq (p ^ 2)
      (cyclicP4MixedBlockSum p q c2 c3)
      ((1 + p) * (1 + q) ^ (p + 1)) := by
  unfold Nat.ModEq
  simp [cyclicP4MixedBlockSum, Nat.add_mod, Nat.mul_mod,
    Nat.pow_succ, Nat.mod_mod_of_dvd]
  

/--
In an exact cyclic-correction equation for one mixed block, the cyclic
correction's divisor sum must be divisible by p⁴.  The mixed-block sum is
a p-adic unit: modulo p it is 2^(p+1).
-/
theorem cyclicP4Correction_sigma_dvd_p4
    (p q c2 c3 u s : ℕ)
    (hp : p.Prime) (hpne2 : p ≠ 2)
    (hq : q % p = 1)
    (hEq :
      cyclicP4MixedBlockSum p q c2 c3 * s =
        2 * p ^ 4 * q ^ (p + 1) * u) :
    p ^ 4 ∣ s := by
  have hpgt2 : 2 < p := by omega
  have hmodp :
      cyclicP4MixedBlockSum p q c2 c3 % p =
        2 ^ (p + 1) % p := by
    simp [cyclicP4MixedBlockSum, Nat.add_mod, Nat.mul_mod,
      Nat.pow_mod, hq, hpgt2]
  have hnotD : ¬ p ∣ cyclicP4MixedBlockSum p q c2 c3 := by
    intro hD
    have hDmod :
        cyclicP4MixedBlockSum p q c2 c3 % p = 0 :=
      Nat.dvd_iff_mod_eq_zero.mp hD
    have hpowmod : 2 ^ (p + 1) % p = 0 := by
      simpa [hmodp] using hDmod
    have hpowdiv : p ∣ 2 ^ (p + 1) :=
      Nat.dvd_iff_mod_eq_zero.mpr hpowmod
    have h2div : p ∣ 2 := hp.dvd_of_dvd_pow hpowdiv
    have hle : p ≤ 2 := Nat.le_of_dvd (by norm_num) h2div
    omega
  have hcop :
      Nat.Coprime p (cyclicP4MixedBlockSum p q c2 c3) :=
    hp.coprime_iff_not_dvd.mpr hnotD
  have hcop4 :
      Nat.Coprime (p ^ 4) (cyclicP4MixedBlockSum p q c2 c3) :=
    hcop.pow_left 4
  have hdiv :
      p ^ 4 ∣ cyclicP4MixedBlockSum p q c2 c3 * s := by
    refine ⟨2 * q ^ (p + 1) * u, ?_⟩
    rw [hEq]
    ring
  exact (hcop4.dvd_mul_left).mp hdiv

end Leinster
