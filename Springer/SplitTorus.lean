import Mathlib

/-! Explicit rational pivot on the quartic arising from two split tori.
This is a conditional algebraic step, not a proof of Springer 19.79. -/

namespace Springer.SplitTorus
open Matrix

def N (b q x : ℚ) : ℚ := 1 + b * (q - 1) * (x^2 - 1)
def D (a b q x : ℚ) : ℚ := 1 + (a*q-b) * (x^2 - 1)
def k (a b q : ℚ) : ℚ := (a+b)*(q-1)/2

theorem quartic_factor (a b q x : ℚ) (hab : a-b=1) :
    (x + k a b q * (x^2-1))^2 - N b q x * D a b q x =
      ((q-1)/4) * (x-1)^2 * (x+1) *
        ((q-4*b-1)*x+(q+4*a-1)) := by
  have ha : a=b+1 := by linarith
  subst a
  unfold k N D
  ring

def pivotS (a b q : ℚ) : ℚ := -(q+4*a-1)/(q-4*b-1)
def pivotU (a b q : ℚ) : ℚ :=
  (pivotS a b q + k a b q * ((pivotS a b q)^2-1))/D a b q (pivotS a b q)

theorem pivot_rational (a b q : ℚ) (hab : a-b=1)
    (hn : q-4*b-1 ≠ 0) (hd : D a b q (pivotS a b q) ≠ 0) :
    (pivotU a b q)^2 * D a b q (pivotS a b q) =
      N b q (pivotS a b q) := by
  have hs : (q-4*b-1)*pivotS a b q+(q+4*a-1)=0 := by
    unfold pivotS
    field_simp [hn]
    ring
  have h := quartic_factor a b q (pivotS a b q) hab
  rw [hs, mul_zero] at h
  have he := sub_eq_zero.mp h
  unfold pivotU
  field_simp [hd]
  linear_combination he

def low (a b q x y : ℚ) : ℚ :=
  (x-1)*q*(a*y-b)+(a-b*x)*(y-1)

def high (a b q x y : ℚ) : ℚ :=
  (a*x-b)*q*(y-1)+(x-1)*(a-b*y)

theorem low_zero_of_pivot (a b q s u : ℚ) (hab : a-b=1)
    (h : u^2 * D a b q s = N b q s) :
    low a b q (s^2) (u^2)=0 := by
  unfold low
  calc
    (s^2-1)*q*(a*u^2-b)+(a-b*s^2)*(u^2-1) =
      u^2*((a-b)+(a*q-b)*(s^2-1))-((a-b)+b*(q-1)*(s^2-1)) := by ring
    _ = 0 := by rw [hab]; exact sub_eq_zero.mpr h

theorem simultaneous_zero (a b q x y : ℚ) (hab : a-b=1)
    (hl : low a b q x y=0) (hh : high a b q x y=0) :
    y=x ∨ x*y=1 := by
  have e : low a b q x y*(a*x-b)*(y-1) -
      high a b q x y*(x-1)*(a*y-b) =
        (a-b)^2*(y-x)*(x*y-1) := by unfold low high; ring
  rw [hl, hh, hab] at e
  have hz : (y-x)*(x*y-1)=0 := by linarith
  rcases mul_eq_zero.mp hz with h | h
  · left; exact sub_eq_zero.mp h
  · right; exact sub_eq_zero.mp h

theorem reciprocal_excluded (a b q x y : ℚ)
    (hl : low a b q x y=0) (hq : q≠1) (hx : x≠1)
    (ha : a-b*x≠0) : x*y≠1 := by
  intro hxy
  have e : x*low a b q x y =
      (x-1)*q*(a*(x*y)-b*x)+(a-b*x)*(x*y-x) := by unfold low; ring
  rw [hl, hxy] at e
  have hz : (x-1)*(a-b*x)*(q-1)=0 := by linear_combination -e
  exact (mul_ne_zero (mul_ne_zero (sub_ne_zero.mpr hx) ha)
    (sub_ne_zero.mpr hq)) hz

def T (s : ℚ) : Matrix (Fin 2) (Fin 2) ℚ := !![s, 0; 0, s⁻¹]

def S (a b c d s : ℚ) : Matrix (Fin 2) (Fin 2) ℚ :=
  !![a*d*s-b*c/s, a*b*(1/s-s); c*d*(s-1/s), a*d/s-b*c*s]

theorem lower_left (a b c d s t u : ℚ)
    (hs : s≠0) (ht : t≠0) (hu : u≠0) :
    (s*u*t)*(S a b c d s * T t * S a b c d u) 1 0 =
      c*d*low (a*d) (b*c) (t^2) (s^2) (u^2) := by
  simp [S, T, low, Matrix.mul_apply, Fin.sum_univ_two]
  field_simp [hs, ht, hu] <;> ring

theorem upper_right (a b c d s t u : ℚ)
    (hs : s≠0) (ht : t≠0) (hu : u≠0) :
    (s*u*t)*(S a b c d s * T t * S a b c d u) 0 1 =
      -(a*b)*high (a*d) (b*c) (t^2) (s^2) (u^2) := by
  simp [S, T, high, Matrix.mul_apply, Fin.sum_univ_two]
  field_simp [hs, ht, hu]
  ring

/-- A rational pivot satisfying the nondegeneracy tests gives an upper
triangular, nondiagonal word in the two tori. -/
theorem triangular_pivot (a b c d s t u : ℚ) (hdet : a*d-b*c=1)
    (hs : s≠0) (ht : t≠0) (hu : u≠0) (ha : a≠0) (hb : b≠0)
    (hp : u^2 * D (a*d) (b*c) (t^2) s = N (b*c) (t^2) s)
    (hneq : u^2≠s^2) (hq : t^2≠1) (hx : s^2≠1)
    (hden : a*d-b*c*s^2≠0) :
    (S a b c d s * T t * S a b c d u) 1 0=0 ∧
      (S a b c d s * T t * S a b c d u) 0 1≠0 := by
  have hl := low_zero_of_pivot (a*d) (b*c) (t^2) s u hdet hp
  constructor
  · have e := lower_left a b c d s t u hs ht hu
    rw [hl, mul_zero] at e
    exact (mul_eq_zero.mp e).resolve_left (mul_ne_zero (mul_ne_zero hs hu) ht)
  · intro h
    have e := upper_right a b c d s t u hs ht hu
    rw [h, mul_zero] at e
    have hh : high (a*d) (b*c) (t^2) (s^2) (u^2)=0 :=
      (mul_eq_zero.mp e.symm).resolve_left (neg_ne_zero.mpr (mul_ne_zero ha hb))
    rcases simultaneous_zero (a*d) (b*c) (t^2) (s^2) (u^2) hdet hl hh with h | h
    · exact hneq h
    · exact reciprocal_excluded (a*d) (b*c) (t^2) (s^2) (u^2) hl hq hx hden h

#print axioms quartic_factor
#print axioms pivot_rational
#print axioms triangular_pivot
end Springer.SplitTorus
