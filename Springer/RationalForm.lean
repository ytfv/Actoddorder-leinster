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
  exact ⟨i*n, by rw [Nat.cast_mul, mul_right_comm, hi]; push_cast; rfl⟩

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

set_option maxHeartbeats 600000 in
lemma large_den {p d : ℕ} [hp : Fact p.Prime] {x : ℚ} (hc : Clears x d)
    (hx : 1 < ‖(p : ℚ_[p]) * ((2*x : ℚ) : ℚ_[p])‖) : p*p ∣ d := by
  obtain ⟨i, he⟩ := hc
  have small (n : ℕ) (h : ¬ p ∣ n) {q : ℚ} {j : ℤ} (e : (n : ℚ)*q = j) :
      ‖(q : ℚ_[p])‖ ≤ 1 := by
    have hn : ‖(n : ℚ_[p])‖ = 1 :=
      Padic.norm_natCast_eq_one_iff.mpr (hp.out.coprime_iff_not_dvd.mpr h)
    have ee := congrArg (fun t : ℚ => (t : ℚ_[p])) e
    simp only [Rat.cast_mul, Rat.cast_natCast, Rat.cast_intCast] at ee
    calc
      _ = ‖(n:ℚ_[p]) * (q:ℚ_[p])‖ := by rw [norm_mul, hn, one_mul]
      _ ≤ 1 := by rw [ee]; exact Padic.norm_int_le_one _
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
    Nat.cast_mul, Int.cast_ofNat, Nat.cast_ofNat, Int.cast_pow, mul_pow] at em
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
  norm_num only [Nat.cast_ofNat]
  exact ⟨even i j k l zero, even j i k l (by linear_combination zero),
    even k i j l (by linear_combination zero), even l i j k (by linear_combination zero)⟩

end
end Springer.Descent

namespace Springer.Descent
noncomputable section

lemma combine_roots (a : ℤ) (n : ℕ) (hn : 0 < n)
    (hs : ∀ p : ℕ, p.Prime → ¬ p*p ∣ n)
    (hr : ∀ p : ℕ, p.Prime → p ∣ n → ∃ r : ZMod p, r^2 = a) :
    ∃ r : ZMod n, r^2 = a := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases h1 : n = 1
    · subst n
      exact ⟨0,Subsingleton.elim _ _⟩
    obtain ⟨p,hp,d⟩ := Nat.exists_prime_and_dvd h1
    obtain ⟨m,rfl⟩ := d
    have hm : 0 < m := Nat.pos_of_ne_zero (by intro e; simp [e] at hn)
    have lt : m < p*m := by simpa using Nat.mul_lt_mul_of_pos_right hp.one_lt hm
    have co : p.Coprime m := hp.coprime_iff_not_dvd.mpr
      (fun e => hs p hp (mul_dvd_mul_left _ e))
    obtain ⟨u,hu⟩ := hr p hp (dvd_mul_right _ _)
    obtain ⟨v,hv⟩ := ih m lt hm
      (fun q hq e => hs q hq (dvd_mul_of_dvd_right e _))
      (fun q hq e => hr q hq (dvd_mul_of_dvd_right e _))
    let f := ZMod.chineseRemainder co
    refine ⟨f.symm (u,v),f.injective ?_⟩
    rw [map_pow, map_intCast, f.apply_symm_apply]
    exact Prod.ext hu hv

lemma small_root {a b : ℤ} (t : Test a b) (hb : b ≠ 0)
    (hs : ∀ p : ℕ, p.Prime → ¬ (p:ℤ)^2 ∣ b) :
    ∃ x : ℤ, 2*|x| ≤ |b| ∧ b ∣ x^2-a := by
  have sq (p : ℕ) (hp : p.Prime) : ¬ p*p ∣ b.natAbs := by
    intro e
    have h : (p:ℤ)*(p:ℤ) ∣ (b.natAbs:ℤ) := by exact_mod_cast e
    rw [Int.natCast_natAbs, dvd_abs, ← pow_two] at h
    exact hs p hp h
  have root (p : ℕ) (hp : p.Prime) (e : p ∣ b.natAbs) : ∃ r : ZMod p, r^2 = a := by
    have h : (p:ℤ) ∣ (b.natAbs:ℤ) := by exact_mod_cast e
    rw [Int.natCast_natAbs, dvd_abs] at h
    let _ : Fact p.Prime := ⟨hp⟩
    exact local_root t h (hs p hp)
  have hn := Int.natAbs_pos.mpr hb
  let _ : NeZero b.natAbs := ⟨hn.ne'⟩
  obtain ⟨r,hr⟩ := combine_roots a _ hn sq root
  let y : ℤ := r.val
  have h : (b.natAbs:ℤ) ∣ y^2 - a := by
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
    simp [y,hr]
  have le : 0 ≤ y ∧ y < |b| := by
    rw [← Int.natCast_natAbs]
    exact ⟨Int.natCast_nonneg _, Int.ofNat_lt.mpr r.val_lt⟩
  rw [Int.natCast_natAbs,abs_dvd] at h
  by_cases e : 2*y ≤ |b|
  · exact ⟨y, by rwa [abs_of_nonneg le.1], h⟩
  · refine ⟨y-|b|, by rw [abs_of_neg (by omega : y-|b| < 0)]; omega, ?_⟩
    rw [show (y-|b|)^2-a = y^2-a + |b| * (|b|-2*y) by ring]
    have db : b ∣ |b| := by
      rcases le_total 0 b with u|u
      · simp [abs_of_nonneg u]
      · simp [abs_of_nonpos u]
    exact dvd_add h (dvd_mul_of_dvd_left db _)

end
end Springer.Descent

namespace Springer.Descent

/-- Descent by reducing the larger of the two integral parameters.
The transformation uses the norm of r + I in the subalgebra generated by I. -/
theorem descent (P : ℤ → ℤ → Prop) (start : ∃ a b, P a b)
    (swap : ∀ {a b}, P a b → P b a)
    (excl : ∀ {a b}, P a b → b ≠ 0 ∧ b ≠ 1)
    (test : ∀ {a b}, P a b → Test a b)
    (scale : ∀ {a b c} (p : ℕ), 0 < p → P a b → b = (p:ℤ)^2*c → P a c)
    (step : ∀ {a b c} (r : ℤ), P a b → r^2-a = b*c → P a c) :
    False := by
  classical
  let Q (n : ℕ) := ∃ a b : ℤ, P a b ∧ a.natAbs + b.natAbs = n
  have h : ∃ n, Q n := by
    obtain ⟨a,b,e⟩ := start
    exact ⟨_,a,b,e,rfl⟩
  have ord : ∃ a b : ℤ, P a b ∧ a.natAbs + b.natAbs = Nat.find h ∧ |a| ≤ |b| := by
    obtain ⟨a,b,e,k⟩ := Nat.find_spec h
    rcases le_total |a| |b| with l|l
    · exact ⟨a,b,e,k,l⟩
    · exact ⟨b,a,swap e, by rw [add_comm,k], l⟩
  obtain ⟨a,b,e,k,l⟩ := ord
  have mn (c : ℤ) (ec : P a c) : |b| ≤ |c| := by
    have hm : Nat.find h ≤ a.natAbs + c.natAbs := Nat.find_min' h ⟨a,c,ec,rfl⟩
    rw [← k] at hm
    rw [← Int.natCast_natAbs, ← Int.natCast_natAbs]
    exact_mod_cast Nat.le_of_add_le_add_left hm
  obtain ⟨bn,b1⟩ := excl e
  obtain ⟨an,a1⟩ := excl (swap e)
  have big : 2 ≤ |b| := by
    by_contra bad
    have l₁ := le_abs_self a
    have l₂ := neg_le_abs a
    have l₃ := le_abs_self b
    have l₄ := neg_le_abs b
    have u : a = -1 := by omega
    have v : b = -1 := by omega
    subst a b
    exact hamilton (test e)
  have sq (p : ℕ) (hp : p.Prime) : ¬ (p:ℤ)^2 ∣ b := by
    rintro ⟨c,hc⟩
    have hle := mn c (scale p hp.pos e hc)
    have pp : 2 ≤ (p:ℤ) := by exact_mod_cast hp.two_le
    have pos : 0 < |c| := by omega
    rw [hc,abs_mul,abs_pow,abs_of_nonneg (by omega : 0 ≤ (p:ℤ))] at hle
    have pp' : (1:ℤ) < (p:ℤ)^2 := by nlinarith
    exact (not_lt.mpr hle) (by simpa using mul_lt_mul_of_pos_right pp' pos)
  obtain ⟨r,s,c,hc⟩ := small_root (test e) bn sq
  have lo : |b| * |b| ≤ |r^2-a| := by
    rw [hc,abs_mul]
    exact mul_le_mul_of_nonneg_left (mn c (step r e hc)) (abs_nonneg _)
  have up : |r^2-a| ≤ |r|^2 + |a| := by
    rw [← abs_pow]
    simpa only [sub_eq_add_neg,abs_neg] using abs_add_le (r^2) (-a)
  have bound := mul_self_le_mul_self (by positivity) s
  nlinarith

end Springer.Descent

namespace Springer.Descent
noncomputable section
open Matrix
variable {G : Type*} [Group G] {ρ : G →* CM 2}

def Good (ρ : G →* CM 2) (X : CM 2) :=
  ∀ g : G, ∃ q : ℚ, (q:ℂ) = (X*ρ g).trace

/-- Left multipliers preserving rational trace pairings. -/
def InAlg (ρ : G →* CM 2) (X : CM 2) :=
  ∀ Y, Good ρ Y → Good ρ (X*Y)

variable {X Y : CM 2}

lemma alg_one (ρ : G →* CM 2) : InAlg ρ 1 := fun Y h => by rwa [one_mul]

lemma alg_image (ρ : G →* CM 2) (x : G) : InAlg ρ (ρ x) := by
  intro A h y
  rw [mul_assoc, Matrix.trace_mul_comm, mul_assoc, ← map_mul]
  exact h _

lemma InAlg.mul (hx : InAlg ρ X) (hy : InAlg ρ Y) : InAlg ρ (X*Y) := by
  intro A h
  rw [mul_assoc]
  exact hx _ (hy _ h)

lemma InAlg.add (hx : InAlg ρ X) (hy : InAlg ρ Y) : InAlg ρ (X+Y) := by
  intro A h g
  obtain ⟨x,hx⟩ := hx A h g
  obtain ⟨y,hy⟩ := hy A h g
  exact ⟨x+y, by rw [Rat.cast_add,hx,hy,add_mul,add_mul,Matrix.trace_add]⟩

lemma InAlg.sub (hx : InAlg ρ X) (hy : InAlg ρ Y) : InAlg ρ (X-Y) := by
  intro A h g
  obtain ⟨x,hx⟩ := hx A h g
  obtain ⟨y,hy⟩ := hy A h g
  exact ⟨x-y, by rw [Rat.cast_sub,hx,hy,sub_mul,sub_mul,Matrix.trace_sub]⟩

lemma InAlg.scale (hx : InAlg ρ X) (q : ℚ) : InAlg ρ ((q:ℂ) • X) := by
  intro A h g
  obtain ⟨x,hx⟩ := hx A h g
  exact ⟨q*x, by rw [Rat.cast_mul,hx,smul_mul_assoc,smul_mul_assoc,Matrix.trace_smul,smul_eq_mul]⟩

lemma InAlg.rat (hx : InAlg ρ X) (h : SpringerProperty G) (hi : Irred ρ) :
    ∃ q : ℚ, (q:ℂ) = X.trace := by
  have g : Good ρ 1 := fun x => by rw [one_mul]; exact rational_trace h hi (by decide) x
  simpa using hx 1 g 1

def T (X : CM 2) : ℂ := X.trace / 2
def B (X Y : CM 2) : ℂ := T (X*Y)

lemma InAlg.half (hx : InAlg ρ X) (h : SpringerProperty G) (hi : Irred ρ) :
    ∃ q : ℚ, (q:ℂ) = T X := by
  obtain ⟨r,hr⟩ := hx.rat h hi
  exact ⟨r/2,by simp [T,hr]⟩

lemma shape {X : CM 2} (e : X.trace = 0) : X 1 1 = -X 0 0 := by
  simp [Matrix.trace, Matrix.diag, Fin.sum_univ_two] at e
  linear_combination e

lemma pure_sq (e : X.trace = 0) : X*X = B X X • (1:CM 2) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [B,T, Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two, shape e] <;> ring

lemma anti (e : X.trace = 0) (f : Y.trace = 0) (g : (X*Y).trace = 0) :
    Y*X = -(X*Y) := by
  simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two, shape e, shape f] at g
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply,Fin.sum_univ_two,shape e, shape f] <;>
      first | ring1 | linear_combination g

structure Pair (ρ : G →* CM 2) (a b : ℤ) (X Y : CM 2) : Prop where
  ax : InAlg ρ X
  ay : InAlg ρ Y
  tx : X.trace = 0
  ty : Y.trace = 0
  orth : (X*Y).trace = 0
  nx : X ≠ 0
  ny : Y ≠ 0
  sx : B X X = a
  sy : B Y Y = b

def Params (ρ : G →* CM 2) (a b : ℤ) := ∃ X Y, Pair ρ a b X Y

variable {a b : ℤ}

lemma Pair.swap (e : Pair ρ a b X Y) : Pair ρ b a Y X :=
  ⟨e.ay,e.ax,e.ty,e.tx, by rw [Matrix.trace_mul_comm,e.orth],e.ny,e.nx,e.sy,e.sx⟩

lemma Pair.sq (e : Pair ρ a b X Y) : X*X = (a:ℂ) • (1:CM 2) := by
  rw [pure_sq e.tx, e.sx]

end
end Springer.Descent

namespace Springer.Descent
open Matrix
noncomputable section
variable {G : Type*} [Group G] {ρ : G →* CM 2}
variable {X Y : CM 2} {a b : ℤ}

set_option maxHeartbeats 1200000 in
lemma gram (ex : X.trace = 0) (ey : Y.trace = 0) (U : CM 2) :
    ((T U)^2 - U.det) * (B X X * B Y Y - B X Y ^ 2) =
      B Y Y * B X U ^ 2 + B X X * B Y U ^ 2 - 2 * B X Y * B X U * B Y U -
      (B (X*Y) U - B X Y * T U)^2 := by
  simp [T,B,Matrix.trace,Matrix.diag,Matrix.mul_apply,Matrix.det_fin_two,
    Fin.sum_univ_two,shape ex,shape ey]
  ring

set_option maxHeartbeats 600000 in
lemma Pair.test (e : Pair ρ a b X Y) (h : SpringerProperty G) (hi : Irred ρ)
    (na : a ≠ 0) (nb : b ≠ 0) : Test a b := by
  intro p hp
  obtain ⟨u,q,hq,hb⟩ := unbounded_traces h hi p p hp.out.pos
  obtain ⟨y,hy⟩ := (e.ax.mul (alg_image ρ u)).half h hi
  obtain ⟨z,hz⟩ := (e.ay.mul (alg_image ρ u)).half h hi
  obtain ⟨w,hw⟩ := ((e.ax.mul e.ay).mul (alg_image ρ u)).half h hi
  refine ⟨q/2,y/a,z/b,w/((a:ℚ)*b), ?_, by rwa [mul_div_cancel₀ _ (by norm_num : (2:ℚ) ≠ 0)]⟩
  apply Rat.cast_injective (α := ℂ)
  have hxy : B X Y = 0 := by simp [B,T,e.orth]
  have gu := gram e.tx e.ty (ρ u)
  rw [det_one h ρ, e.sx, e.sy, hxy] at gu
  change (y:ℂ) = B X (ρ u) at hy
  change (z:ℂ) = B Y (ρ u) at hz
  change (w:ℂ) = B (X*Y) (ρ u) at hw
  have ht : ((q/2:ℚ):ℂ) = T (ρ u) := by simp [T,hq]
  have ha' : (a:ℂ) ≠ 0 := by exact_mod_cast na
  have hb' : (b:ℂ) ≠ 0 := by exact_mod_cast nb
  rw [Rat.cast_sub, Rat.cast_sub, Rat.cast_pow, ht]
  push_cast
  rw [hy,hz,hw]
  field_simp
  linear_combination gu

end
end Springer.Descent

namespace Springer.Descent
open Matrix
noncomputable section
variable {G : Type*} [Group G] {ρ : G →* CM 2}
variable {X Y : CM 2} {a b c : ℤ}

lemma B_scale (r : ℂ) (X : CM 2) : B (r • X) (r • X) = r^2 * B X X := by
  simp [T,B]
  ring

lemma Pair.replace (e : Pair ρ a b X Y) (nb : b ≠ 0)
    (q r : ℚ) (nn : q ≠ 0 ∨ r ≠ 0)
    (eq : (b:ℚ)*(q^2-a*r^2) = c) : Params ρ a c := by
  let V := (q:ℂ) • Y + (r:ℂ) • (X*Y)
  have bn : (b:ℂ) ≠ 0 := by exact_mod_cast nb
  have xx : X * (X*Y) = (a:ℂ) • Y := by rw [← mul_assoc,e.sq,smul_mul_assoc,one_mul]
  have yy : X * Y * Y = (b:ℂ) • X := by rw [mul_assoc,e.swap.sq,mul_smul_comm,mul_one]
  have yx : Y * (X * Y) = -((b:ℂ) • X) := by
    rw [← mul_assoc,anti e.tx e.ty e.orth,neg_mul,yy]
  have xy : X * Y * (X*Y) = -((b:ℂ) • ((a:ℂ) • (1:CM 2))) := by
    rw [mul_assoc,yx,mul_neg,mul_smul_comm,e.sq]
  refine ⟨X,V,e.ax,(e.ay.scale q).add ((e.ax.mul e.ay).scale r),e.tx,?_,?_,e.nx,?_,e.sx,?_⟩
  · simp [V,e.ty,e.orth]
  · simp only [V,mul_add,mul_smul_comm,xx,Matrix.trace_add,Matrix.trace_smul,e.ty,
      e.orth,smul_zero,add_zero]
  · intro ev
    have hv : V*Y = (q:ℂ) • ((b:ℂ) • (1:CM 2)) + (r:ℂ) • ((b:ℂ) • X) := by
      dsimp only [V]
      rw [add_mul,smul_mul_assoc,smul_mul_assoc,e.swap.sq,yy]
    rw [ev,zero_mul] at hv
    have hq := congrArg Matrix.trace hv
    have tr : (1:CM 2).trace = 2 := by norm_num [Matrix.trace,Matrix.diag,Fin.sum_univ_two]
    have z : (q:ℂ) = 0 := by simpa [e.tx,tr,bn, eq_comm] using hq
    rw [z, zero_smul,zero_add] at hv
    have t : (r:ℂ) = 0 := (smul_eq_zero.mp hv.symm).resolve_right (smul_ne_zero bn e.nx)
    exact nn.elim (fun h => h (by exact_mod_cast z)) (fun h => h (by exact_mod_cast t))
  · have tr : (1:CM 2).trace = 2 := by norm_num [Matrix.trace,Matrix.diag,Fin.sum_univ_two]
    have eq' : (b:ℂ)*((q:ℂ)^2-a*(r:ℂ)^2) = c := by exact_mod_cast eq
    simp only [B,T,V,add_mul,mul_add,smul_mul_assoc,mul_smul_comm,e.swap.sq,yy,yx,xy,
      Matrix.trace_add,Matrix.trace_smul,Matrix.trace_neg,e.tx,tr,smul_eq_mul]
    linear_combination eq'

end
end Springer.Descent

namespace Springer.Descent
open Matrix
noncomputable section
variable {G : Type*} [Group G] {ρ : G →* CM 2}

/-- Choose integral squares for the two generators without requiring them to be
    elements of the group. -/
lemma square_int {X : CM 2} (hx : InAlg ρ X) (h : SpringerProperty G) (hi : Irred ρ) :
    ∃ (d : ℂ) (a : ℤ), d ≠ 0 ∧ InAlg ρ (d • X) ∧ B (d • X) (d • X) = a := by
  obtain ⟨q,hq⟩ := (hx.mul hx).half h hi
  change (q:ℂ) = B X X at hq
  have hd : (q.den : ℂ) ≠ 0 := by exact_mod_cast q.den_ne_zero
  refine ⟨q.den,(q.den:ℤ)*q.num,hd, by simpa using hx.scale q.den,?_⟩
  rw [B_scale,← hq]
  have hh := congrArg (fun z : ℚ => (z : ℂ)) (Rat.num_div_den q)
  push_cast at hh ⊢
  rw [← hh]
  field_simp

lemma start (h : SpringerProperty G) (hi : Irred ρ) :
    ∃ a b, Params ρ a b := by
  have ne : ∃ g u, ρ g * ρ u ≠ ρ u * ρ g := by
    by_contra! comm
    let _ := perfect h
    obtain ⟨g,hg,_⟩ := Powers.mixed_column h hi
    let K : Subgroup G :=
      { carrier := {x | ρ x = 1}
        one_mem' := map_one ρ
        mul_mem' := by intro x y hx hy; exact (map_mul ρ x y).trans (by rw [show ρ x = 1 from hx,one_mul]; exact hy)
        inv_mem' := by
          intro x hx
          have eq : ρ x * ρ x⁻¹ = 1 := by rw [← map_mul,mul_inv_cancel,map_one]
          rwa [show ρ x = 1 from hx, one_mul] at eq }
    have eg : ρ g = 1 := by
      refine whole_of_commutators K ?_ g
      intro x y
      change ρ _ = 1
      rw [map_mul,map_mul,map_mul, comm x y, mul_assoc (ρ y), ← map_mul ρ x,
        mul_inv_cancel,map_one,mul_one,← map_mul,mul_inv_cancel,map_one]
    simp [eg] at hg
  obtain ⟨g,u,ng⟩ := ne
  let Y := ρ g * ρ u - ρ u * ρ g
  obtain ⟨q,hq⟩ := (alg_image ρ g).half h hi
  let X := ρ g - (q:ℂ) • (1:CM 2)
  have nx : X ≠ 0 := by
    intro ez
    have e := sub_eq_zero.mp ez
    apply ng
    rw [e,smul_mul_assoc,mul_smul_comm,one_mul,mul_one]
  have ny : Y ≠ 0 := sub_ne_zero.mpr ng
  have ex : InAlg ρ X := (alg_image ρ g).sub ((alg_one ρ).scale q)
  have ey : InAlg ρ Y := ((alg_image ρ g).mul (alg_image ρ u)).sub
    ((alg_image ρ u).mul (alg_image ρ g))
  have tx : X.trace = 0 := by
    simp [X,hq,T, Matrix.trace, Matrix.diag,Fin.sum_univ_two]
    ring
  have ty : Y.trace = 0 := by rw [show Y = ρ g * ρ u - ρ u * ρ g from rfl,
    Matrix.trace_sub, Matrix.trace_mul_comm, sub_self]
  have ort : (X*Y).trace = 0 := by
    dsimp only [X]
    rw [sub_mul,Matrix.trace_sub,smul_mul_assoc,one_mul,Matrix.trace_smul,
      ty,smul_zero, sub_zero]
    dsimp only [Y]
    rw [mul_sub,Matrix.trace_sub, ← mul_assoc _ (ρ u), Matrix.trace_mul_comm (ρ g * ρ u),sub_self]
  obtain ⟨d,a,nd,hd,ea⟩ := square_int ex h hi
  obtain ⟨f,b,nf,hf,eb⟩ := square_int ey h hi
  refine ⟨a,b,d • X, f • Y,hd,hf,?_,?_,?_,smul_ne_zero nd nx,smul_ne_zero nf ny,ea,eb⟩
  · simp [tx]
  · simp [ty]
  · simp [ort]

end
end Springer.Descent

namespace Springer.Descent
open Matrix
noncomputable section
variable {G : Type*} [Group G] {ρ : G →* CM 2}

/-- This matrix has rational trace pairings. It need not be the difference
    of a group element and the identity. -/
theorem square_zero (h : SpringerProperty G) (hi : Irred ρ) :
    ∃ X : CM 2, InAlg ρ X ∧ X ≠ 0 ∧ X*X = 0 := by
  by_contra no
  have nz {a b} (e : Params ρ a b) : a ≠ 0 := by
    obtain ⟨X,Y,p⟩ := e
    rintro rfl
    exact no ⟨X,p.ax,p.nx,by rw [p.sq,Int.cast_zero,zero_smul]⟩
  have sw {a b} (e : Params ρ a b) : Params ρ b a := by
    obtain ⟨X,Y,p⟩ := e
    exact ⟨Y,X,p.swap⟩
  apply descent (Params ρ) (start h hi) sw
  · intro a b e
    refine ⟨nz (sw e), ?_⟩
    rintro rfl
    obtain ⟨X,Y,p⟩ := e
    have z : Params ρ 1 0 := p.swap.replace (nz ⟨X,Y,p⟩) 1 1 (Or.inl one_ne_zero) (by norm_num)
    exact nz (sw z) rfl
  · intro a b e
    have na := nz e
    have nb := nz (sw e)
    obtain ⟨X,Y,p⟩ := e
    exact p.test h hi na nb
  · intro a b c p hp e eq
    have nb := nz (sw e)
    obtain ⟨X,Y,d⟩ := e
    have p0 : (p:ℚ) ≠ 0 := by exact_mod_cast hp.ne'
    apply d.replace nb (1/p) 0 (Or.inl (one_div_ne_zero p0))
    rw [eq]
    push_cast
    field_simp
    ring
  · intro a b c r e eq
    have nb := nz (sw e)
    obtain ⟨X,Y,d⟩ := e
    have b0 : (b:ℚ) ≠ 0 := by exact_mod_cast nb
    apply d.replace nb ((r:ℚ)/b) (1/b) (Or.inr (one_div_ne_zero b0))
    have eq' : (r:ℚ)^2 - a = (b:ℚ)*c := by exact_mod_cast eq
    field_simp
    linear_combination eq'

#print axioms square_zero

set_option maxHeartbeats 500000 in
lemma rational_entries (h : SpringerProperty G) (hi : Irred ρ)
    (X : CM 2) (hx : InAlg ρ X) (hn : X ≠ 0) (hz : X*X = 0) :
    ∃ τ : G →* CM 2, Equivalent ρ τ ∧ ∀ g i j, ∃ q : ℚ, (q:ℂ) = τ g i j := by
  have hc : ∃ j, (fun i => X i j) ≠ 0 := by
    by_contra! e
    apply hn
    ext i j
    exact congrFun (e j) i
  obtain ⟨j,hj⟩ := hc
  let v := fun i => X i j
  have hb : (![-v 1,v 0] : Fin 2 → ℂ) ≠ 0 := by
    intro e
    have e₀ := congrFun e 0
    have e₁ := congrFun e 1
    simp at e₀ e₁
    apply hj
    change v = 0
    funext i
    fin_cases i <;> simp [e₀,e₁]
  obtain ⟨a,ha⟩ := hi v _ hj hb
  let w := fun i => ρ a i 0 * v 0 + ρ a i 1 * v 1
  let P : CM 2 := !![v 0,w 0;v 1,w 1]
  have hp : IsUnit P.det := by
    apply isUnit_iff_ne_zero.mpr
    simp [Fin.sum_univ_two] at ha
    simp [P,w,Matrix.det_fin_two]
    intro he
    apply ha
    linear_combination he
  let τ := conjugated ρ P hp
  have he : Equivalent ρ τ :=
    ⟨P⁻¹,P, Matrix.nonsing_inv_mul _ hp, Matrix.mul_nonsing_inv _ hp, fun _ => rfl⟩
  let N := P⁻¹ * X * P
  have ncol (i : Fin 2) : N i 0 = 0 := by
    have hcol (k : Fin 2) : (X * P) k 0 = 0 := by
      simpa [Matrix.mul_apply, Fin.sum_univ_two, P, v] using
        congrArg (fun A : CM 2 => A k j) hz
    dsimp only [N]
    rw [mul_assoc,Matrix.mul_apply]
    simp only [hcol,mul_zero, Finset.sum_const_zero]
  have conj (A B : CM 2) :
      P⁻¹*A*P * (P⁻¹*B*P) = P⁻¹*(A*B)*P := by
    simp only [← mul_assoc]
    rw [mul_assoc (P⁻¹ * A) P P⁻¹,Matrix.mul_nonsing_inv P hp,mul_one]
  have nsq : N*N = 0 := by
    dsimp only [N]
    rw [conj,hz,mul_zero,zero_mul]
  have nd : N 1 1 = 0 := by
    have eq := congrArg (fun A : CM 2 => A 1 1) nsq
    simpa [Matrix.mul_apply,Fin.sum_univ_two,ncol] using eq
  have nc : N 0 1 ≠ 0 := by
    intro z
    have en : N = 0 := by
      ext k l
      fin_cases k <;> fin_cases l <;> simp [ncol,z,nd]
    apply hn
    dsimp only [N] at en
    have e := congrArg (fun A : CM 2 => P*A*P⁻¹) en
    simp only [← mul_assoc,Matrix.mul_nonsing_inv P hp,one_mul,mul_zero,zero_mul] at e
    rwa [mul_assoc,Matrix.mul_nonsing_inv P hp,mul_one] at e
  have act (g : G) (k : Fin 2) : τ (g*a) k 0 = τ g k 1 := by
    have hcol (l : Fin 2) : (ρ a * P) l 0 = P l 1 := by
      fin_cases l <;> simp [P, w, Matrix.mul_apply, Fin.sum_univ_two]
    change (P⁻¹ * ρ (g*a) * P) k 0 = (P⁻¹ * ρ g * P) k 1
    rw [map_mul,← mul_assoc P⁻¹, mul_assoc (P⁻¹ * ρ g)]
    change (∑ l, (P⁻¹ * ρ g) k l * (ρ a * P) l 0) = ∑ l, (P⁻¹ * ρ g) k l * P l 1
    simp only [hcol]
  have low (g : G) : ∃ q : ℚ, (q:ℂ) = N 0 1 * τ g 1 0 := by
    obtain ⟨q,hq⟩ := (hx.mul (alg_image ρ g)).rat h hi
    refine ⟨q,?_⟩
    have e : (N*τ g).trace = (X*ρ g).trace := by
      change (P⁻¹ * X * P * (P⁻¹ * ρ g * P)).trace = _
      rw [conj, Matrix.trace_mul_comm _ P, ← mul_assoc, Matrix.mul_nonsing_inv P hp, one_mul]
    rw [hq,← e]
    simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two, ncol,nd]
  obtain ⟨c,hc⟩ := low (1*a)
  rw [act,map_one,Matrix.one_apply_eq,mul_one] at hc
  have left (g : G) : ∃ q : ℚ, (q:ℂ) = τ g 1 0 := by
    obtain ⟨q,hq⟩ := low g
    exact ⟨q/c,by rw [Rat.cast_div,hq,hc,mul_div_cancel_left₀ _ nc]⟩
  have top (g : G) : ∃ q : ℚ, (q:ℂ) = τ g 0 0 := by
    obtain ⟨t,ht⟩ := rational_trace h hi (by decide) g
    obtain ⟨b,hb⟩ := left (g*a)
    refine ⟨t-b,?_⟩
    rw [Rat.cast_sub,ht,← he.trace_eq,hb,act]
    simp [Matrix.trace,Matrix.diag,Fin.sum_univ_two]
  refine ⟨τ,he,?_⟩
  intro g k l
  fin_cases k <;> fin_cases l
  · exact top g
  · exact ⟨(top (g*a)).choose, (top (g*a)).choose_spec.trans (act g 0)⟩
  · exact left g
  · exact ⟨(left (g*a)).choose, (left (g*a)).choose_spec.trans (act g 1)⟩

end
end Springer.Descent

namespace Springer
variable {G : Type*} [Group G]

/-- Under the original representation hypothesis the two-dimensional
representation has a rational form even before any unipotent has been found. -/
theorem rational_form (h : SpringerProperty G) {ρ : G →* CM 2} (hi : Irred ρ) :
    ∃ φ : G →* S, Equivalent ρ (complexify φ) := by
  obtain ⟨X,hx,hn,hz⟩ := Descent.square_zero h hi
  obtain ⟨τ,e,r⟩ := Descent.rational_entries h hi X hx hn hz
  obtain ⟨φ,rfl⟩ := descend_entries h τ r
  exact ⟨φ,e⟩

#print axioms rational_form
end Springer
