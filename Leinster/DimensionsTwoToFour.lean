import Mathlib

/-!
# Equal-block theta obstructions in dimensions two, three and four.

The polynomials below are the Gaussian-binomial weighted subspace sums
Phi_d(s) = sum_j [d choose j]_s s^j for d = 2,3,4.
These are arithmetic obstructions for the two-block target equation.
-/

namespace Leinster

def thetaPhiTwo (s : ℤ) : ℤ := 2*s^2 + s + 1
def thetaPhiThree (s : ℤ) : ℤ := s^4 + 3*s^3 + 2*s^2 + s + 1
def thetaPhiFour (s : ℤ) : ℤ :=
  2*s^6 + 2*s^5 + 5*s^4 + 3*s^3 + 2*s^2 + s + 1

theorem thetaPhiTwo_gt_twice_sq (s : ℤ) (hs : 2 ≤ s) :
    2*s^2 < thetaPhiTwo s := by
  unfold thetaPhiTwo
  have hspos : 0 < s := by omega
  nlinarith

theorem thetaPhiThree_gt_fourth (s : ℤ) (hs : 2 ≤ s) :
    s^4 < thetaPhiThree s := by
  unfold thetaPhiThree
  have hspos : 0 < s := by omega
  have hpow : 0 < s^3 := by positivity
  positivity

theorem thetaPhiFour_gt_fifth (s : ℤ) (hs : 2 ≤ s) :
    s^5 < thetaPhiFour s := by
  unfold thetaPhiFour
  have hspos : 0 < s := by omega
  have hs5 : 0 < s^5 := by positivity
  nlinarith

/--
For equal dimension-three blocks, the theta identity is impossible
whenever 2 <= p < q and r >= 2.
-/
theorem twoBlock_dimensionThree_no_solution
    (p q r : ℤ) (hp : 2 ≤ p) (hpq : p < q) (hr : 2 ≤ r)
    (heq : thetaPhiThree q * (thetaPhiThree r + p*r^3) =
      p^2*q^3*r^3) : False := by
  have hqPhi := thetaPhiThree_gt_fourth q (by omega)
  have hrPhi := thetaPhiThree_gt_fourth r hr
  have hq0 : 0 < q := by omega
  have hr0 : 0 < r := by omega
  have hp0 : 0 < p := by omega
  have hq3 : 0 < q^3 := by positivity
  have hr3 : 0 < r^3 := by positivity
  have hr4pos : 0 < r^4 := by positivity
  have hq4pos : 0 < q^4 := by positivity
  have hsecond : 0 < thetaPhiThree r + p*r^3 := by
    have : 0 < thetaPhiThree r := lt_trans hr4pos hrPhi
    have hpterm : 0 < p*r^3 := by positivity
    linarith
  have hfirst : 0 < thetaPhiThree q := lt_trans hq4pos hqPhi
  have hA : p*r^3 < thetaPhiThree r + p*r^3 := by linarith
  have hB : q^4 * (p*r^3) < thetaPhiThree q * (p*r^3) := by
    exact mul_lt_mul_of_pos_right hqPhi (by positivity)
  have hC : thetaPhiThree q * (p*r^3) <
      thetaPhiThree q * (thetaPhiThree r + p*r^3) := by
    exact mul_lt_mul_of_pos_left hA hfirst
  have hD : p^2*q^3*r^3 < q^4*(p*r^3) := by
    calc
      p^2*q^3*r^3 = p * (p*q^3*r^3) := by ring
      _ < q * (p*q^3*r^3) := mul_lt_mul_of_pos_right hpq (by positivity)
      _ = q^4*(p*r^3) := by ring
  have hbig : p^2*q^3*r^3 <
      thetaPhiThree q * (thetaPhiThree r + p*r^3) :=
    lt_trans hD (lt_trans hB hC)
  linarith

/--
For equal dimension-four blocks, the theta identity is impossible
whenever 2 <= p < q and r >= 2.
-/
theorem twoBlock_dimensionFour_no_solution
    (p q r : ℤ) (hp : 2 ≤ p) (hpq : p < q) (hr : 2 ≤ r)
    (heq : thetaPhiFour q * (thetaPhiFour r + p*r^4) =
      p^2*q^4*r^4) : False := by
  have hqPhi := thetaPhiFour_gt_fifth q (by omega)
  have hrPhi := thetaPhiFour_gt_fifth r hr
  have hq0 : 0 < q := by omega
  have hq5pos : 0 < q^5 := by positivity
  have hfirst : 0 < thetaPhiFour q := lt_trans hq5pos hqPhi
  have hp0 : 0 < p := by omega
  have hr0 : 0 < r := by omega
  have hA : 0 < p*r^4 := by positivity
  have hrThetaPos : 0 < thetaPhiFour r := lt_trans (by positivity : 0 < r^5) hrPhi
  have hB : p*r^4 < thetaPhiFour r + p*r^4 := by linarith
  have hC : q^5*(p*r^4) < thetaPhiFour q*(p*r^4) := by
    exact mul_lt_mul_of_pos_right hqPhi hA
  have hD : thetaPhiFour q*(p*r^4) <
      thetaPhiFour q*(thetaPhiFour r+p*r^4) := by
    exact mul_lt_mul_of_pos_left hB hfirst
  have hE : p^2*q^4*r^4 < q^5*(p*r^4) := by
    calc
      p^2*q^4*r^4 = p * (p*q^4*r^4) := by ring
      _ < q * (p*q^4*r^4) := mul_lt_mul_of_pos_right hpq (by positivity)
      _ = q^5*(p*r^4) := by ring
  have hbig : p^2*q^4*r^4 <
      thetaPhiFour q*(thetaPhiFour r+p*r^4) :=
    lt_trans hE (lt_trans hC hD)
  linarith

/--
In dimension two the elementary theta bounds rule out p=3.
They do not, by themselves, rule out larger p.
-/
theorem twoBlock_dimensionTwo_p3_no_solution
    (q r : ℤ) (hq : 3 < q) (hr : 2 ≤ r)
    (heq : thetaPhiTwo q * (thetaPhiTwo r + 3*r^2) =
      9*q^2*r^2) : False := by
  have hqPhi := thetaPhiTwo_gt_twice_sq q (by omega)
  have hrpos : 0 < r := by omega
  have hqpos : 0 < q := by omega
  have hsecond : 5*r^2 < thetaPhiTwo r + 3*r^2 := by
    unfold thetaPhiTwo
    nlinarith
  have hA : 0 < 5*r^2 := by positivity
  have hB : 0 < thetaPhiTwo q := by
    unfold thetaPhiTwo
    positivity
  have hC : 10*q^2*r^2 < thetaPhiTwo q*(5*r^2) := by
    calc
      10*q^2*r^2 = (2*q^2)*(5*r^2) := by ring
      _ < thetaPhiTwo q*(5*r^2) :=
        mul_lt_mul_of_pos_right hqPhi hA
  have hD : thetaPhiTwo q*(5*r^2) <
      thetaPhiTwo q*(thetaPhiTwo r+3*r^2) :=
    mul_lt_mul_of_pos_left hsecond hB
  have hE : 9*q^2*r^2 < 10*q^2*r^2 := by
    have hpos : 0 < q^2*r^2 := by positivity
    nlinarith
  have hbig : 9*q^2*r^2 <
      thetaPhiTwo q*(thetaPhiTwo r+3*r^2) :=
    lt_trans hE (lt_trans hC hD)
  linarith

end Leinster
