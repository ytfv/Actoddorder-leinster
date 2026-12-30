import Springer.Quotient

/-!
# Rational descent for the two-dimensional representation

A trace argument and elementary descent on the two squares in a
quaternion basis. The nilpotent we seek here belongs to the rational
algebra. No membership in the image group is assumed.
-/

namespace Springer.Descent
noncomputable section

def Test (a b : ℤ) : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], ∃ x y z w : ℚ,
    x^2 - a*y^2 - b*(z^2 - a*w^2) = 1 ∧
    1 < ‖(p : ℚ_[p]) * ((2*x : ℚ) : ℚ_[p])‖

def Clears (x : ℚ) (d : ℕ) := ∃ i : ℤ, (d : ℚ)*x = i

lemma clears_mul {x : ℚ} {d : ℕ} (h : Clears x d) (n : ℕ) : Clears x (d*n) := by
  obtain ⟨i,hi⟩ := h
  exact ⟨i*n, by rw [Nat.cast_mul, mul_right_comm, hi]; push_cast <;> rfl⟩

lemma clears_den (x : ℚ) : Clears x x.den := by
  refine ⟨x.num, ?_⟩
  rw [mul_comm]
  exact ((div_eq_iff (show (x.den : ℚ) ≠ 0 by exact_mod_cast x.den_ne_zero)).mp
    (Rat.num_div_den x)).symm

lemma clear_down {p d : ℕ} (hp : 0 < p) {x : ℚ} {i : ℤ}
    (he : ((p*d : ℕ) : ℚ)*x = i) (hi : (p : ℤ) ∣ i) : Clears x d := by
  obtain ⟨i,rfl⟩ := hi
  refine ⟨i, mul_left_cancel₀ (show (p : ℚ) ≠ 0 by exact_mod_cast hp.ne') ?_⟩
  push_cast at he
  rw [← mul_assoc, he]

lemma large_den {p d : ℕ} [hp : Fact p.Prime] {x : ℚ} (hc : Clears x d)
    (hx : 1 < ‖(p : ℚ_[p]) * ((2*x : ℚ) : ℚ_[p])‖) : p*p ∣ d := by
  obtain ⟨i, he⟩ := hc
  have small (n : ℕ) (h : ¬ p ∣ n) {q : ℚ} {j : ℤ} (e : (n : ℚ)*q = j) :
      ‖(q : ℚ_[p])‖ ≤ 1 := by
    have hn : ‖(n : ℚ_[p])‖ = 1 :=
      Padic.norm_natCast_eq_one_iff.mpr (hp.out.coprime_iff_not_dvd.mpr h)
    have ee := congrArg (fun t : ℚ => (t : ℚ_[p])) e
    simp only [Rat.cast_mul, Rat.cast_natCast, Rat.cast_intCast] at ee
    rw [← one_mul ‖(q : ℚ_[p])‖, ← hn, ← norm_mul, ee]
    exact Padic.norm_int_le_one _
  have big : 1 < ‖(((p : ℚ) * (2*x) : ℚ) : ℚ_[p])‖ := by
    rwa [Rat.cast_mul, Rat.cast_natCast]
  have hd : p ∣ d := by
    by_contra h
    apply (not_le.mpr big)
    apply small d h (j := (p:ℤ)*(2*i))
    push_cast
    rw [← he]
    ring
  obtain ⟨d, rfl⟩ := hd
  apply mul_dvd_mul_left
  by_contra h
  apply (not_le.mpr big)
  apply small d h (j := 2*i)
  push_cast at he ⊢
  rw [← he]
  ring

set_option maxHeartbeats 600000 in
lemma primitive {a b : ℤ} (t : Test a b) (p : ℕ) [hp : Fact p.Prime] :
    ∃ d : ℕ, ∃ i j k l : ℤ, p*p ∣ d ∧
      i^2 - a*j^2 - b*(k^2 - a*l^2) = (d:ℤ)^2 ∧
      ¬ ((p:ℤ) ∣ i ∧ (p:ℤ) ∣ j ∧ (p:ℤ) ∣ k ∧ (p:ℤ) ∣ l) := by
  classical
  obtain ⟨x,y,z,w,e,hx⟩ := t p
  let P (d : ℕ) := 0 < d ∧ Clears x d ∧ Clears y d ∧ Clears z d ∧ Clears w d
  have ex : ∃ d, P d := by
    refine ⟨x.den*y.den*z.den*w.den, by positivity, ?_, ?_, ?_, ?_⟩
    · exact clears_mul (clears_mul (clears_mul (clears_den _) _) _) _
    · rw [Nat.mul_comm x.den]
      exact clears_mul (clears_mul (clears_mul (clears_den _) _) _) _
    · rw [Nat.mul_comm (x.den*y.den)]
      exact clears_mul (clears_mul (clears_den _) _) _
    · rw [Nat.mul_comm _ w.den]
      exact clears_mul (clears_den _) _
  let d := Nat.find ex
  obtain ⟨hd, hi,hj,hk,hl⟩ : P d := Nat.find_spec ex
  have dv := large_den hi hx
  obtain ⟨i,ei⟩ := hi
  obtain ⟨j,ej⟩ := hj
  obtain ⟨k,ek⟩ := hk
  obtain ⟨l,el⟩ := hl
  refine ⟨d,i,j,k,l,dv, ?_, ?_⟩
  · have q : (i:ℚ)^2 - a*(j:ℚ)^2 - b*((k:ℚ)^2 - a*(l:ℚ)^2) = (d:ℚ)^2 := by
      rw [← ei, ← ej, ← ek, ← el]
      linear_combination (d:ℚ)^2 * e
    exact_mod_cast q
  · rintro ⟨di,dj,dk,dl⟩
    obtain ⟨n,hn⟩ := dvd_trans (dvd_mul_right p p) dv
    have pn : 0 < n := Nat.pos_of_ne_zero (by intro ez; rw [hn,ez,mul_zero] at hd; omega)
    have sn : n < d := by rw [hn]; simpa using Nat.mul_lt_mul_of_pos_right hp.out.one_lt pn
    rw [hn] at ei ej ek el
    exact (Nat.find_min ex sn) ⟨pn, clear_down hp.out.pos ei di, clear_down hp.out.pos ej dj,
      clear_down hp.out.pos ek dk, clear_down hp.out.pos el dl⟩

lemma forces_zero {p : ℕ} [Fact p.Prime] {a i j : ℤ}
    (bad : ¬ ∃ r : ZMod p, r^2 = a) (e : (p:ℤ) ∣ i^2 - a*j^2) :
    (p:ℤ) ∣ i ∧ (p:ℤ) ∣ j := by
  have q := (ZMod.intCast_zmod_eq_zero_iff_dvd _ p).mpr e
  push_cast at q
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd, ← ZMod.intCast_zmod_eq_zero_iff_dvd]
  by_cases hj : (j : ZMod p) = 0
  · rw [hj] at q
    simp at q
    exact ⟨q,hj⟩
  · exfalso
    exact bad ⟨(i:ZMod p) / j, by rw [div_pow, div_eq_iff (pow_ne_zero 2 hj)]; exact sub_eq_zero.mp q⟩

lemma local_root {a b : ℤ} (t : Test a b) {p : ℕ} [hp : Fact p.Prime]
    (h : (p:ℤ) ∣ b) (hs : ¬ (p:ℤ)^2 ∣ b) : ∃ r : ZMod p, r^2 = a := by
  by_contra bad
  obtain ⟨d,i,j,k,l,hd,e,ne⟩ := primitive t p
  have dd : (p:ℤ) ∣ d := by exact_mod_cast dvd_trans (dvd_mul_right p p) hd
  have ij := forces_zero (i := i) (j := j) bad (by
    rw [sub_eq_iff_eq_add.mp e]
    exact dvd_add (dvd_pow dd (by decide)) (dvd_mul_of_dvd_left h _))
  apply ne
  refine ⟨ij.1,ij.2, forces_zero bad ?_⟩
  have div : (p:ℤ)^2 ∣ b * (k^2-a*l^2) := by
    rw [show b * (k^2-a*l^2) = i^2 - a*j^2 - (d:ℤ)^2 by linear_combination -e]
    exact dvd_sub (dvd_sub (pow_dvd_pow_of_dvd ij.1 2)
      (dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd ij.2 2) _)) (pow_dvd_pow_of_dvd dd 2)
  obtain ⟨c,rfl⟩ := h
  rw [pow_two, mul_assoc, mul_dvd_mul_iff_left (show (p:ℤ) ≠ 0 by exact_mod_cast hp.out.ne_zero)] at div
  rcases (Nat.prime_iff_prime_int.mp hp.out).dvd_or_dvd div with h'|h'
  · exact False.elim (hs (by rw [pow_two]; exact mul_dvd_mul_left _ h'))
  · exact h'

set_option maxHeartbeats 800000 in
lemma hamilton (t : Test (-1) (-1)) : False := by
  obtain ⟨d,i,j,k,l,hd,e,ne⟩ := primitive t 2
  obtain ⟨m,rfl⟩ := hd
  have em := congrArg (fun n : ℤ => (n : ZMod 8)) e
  simp only [Int.cast_sub, Int.cast_neg, Int.cast_one, Int.cast_mul, Int.cast_natCast,
    Nat.cast_mul, Nat.cast_ofNat, Int.cast_pow, mul_pow] at em
  rw [show ((2 : ZMod 8)^2 * 2^2) = 0 by decide, zero_mul] at em
  have sq : ∀ x : ZMod 8, x^2 = 0 ∨ x^2 = 1 ∨ x^2 = 4 := by decide
  have zero : (i:ZMod 8)^2+(j:ZMod 8)^2+(k:ZMod 8)^2+(l:ZMod 8)^2 = 0 := by
    linear_combination em
  have even (a b c d : ℤ) (z : (a:ZMod 8)^2+(b:ZMod 8)^2+(c:ZMod 8)^2+(d:ZMod 8)^2 = 0) :
      (2:ℤ) ∣ a := by
    by_contra h
    have ha : (a:ZMod 8)^2 = 1 := by
      obtain ⟨u,hu⟩ : ∃ u : ℤ, a = 2*u+1 := ⟨a/2, by omega⟩
      obtain ⟨v,hv⟩ : ∃ v : ℤ, u*(u+1) = 2*v := by
        rcases Int.even_or_odd u with ⟨r,hr⟩|⟨r,hr⟩
        · exact ⟨r*(u+1), by linear_combination (u+1)*hr⟩
        · exact ⟨u*(r+1), by linear_combination u*hr⟩
      have hh : a^2-1 = 8*v := by rw [hu]; linear_combination 4*hv
      exact sub_eq_zero.mp (by simpa using (ZMod.intCast_zmod_eq_zero_iff_dvd (a^2-1) 8).mpr ⟨v,hh⟩)
    rw [ha] at z
    rcases sq b with h|h|h <;> rw [h] at z <;>
      rcases sq c with h'|h'|h' <;> rw [h'] at z <;>
      rcases sq d with h''|h''|h'' <;> rw [h''] at z <;> exact absurd z (by decide)
  apply ne
  push_cast
  exact ⟨even i j k l zero, even j i k l (by linear_combination zero),
    even k i j l (by linear_combination zero), even l i j k (by linear_combination zero)⟩

end
end Springer.Descent
