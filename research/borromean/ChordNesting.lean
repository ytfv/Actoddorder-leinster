import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic
import Mathlib.Topology.Order.Basic

/-!
# Chord perturbation: verified algebraic and analytic components

These results formalize the scalar balancing, exact cyclic shift equations,
linear independence of the three nearly parallel lines, and the transfer
from strict first-order inequalities to positive small parameters.

The convex-body chord-existence lemma and the topological identification
of the resulting link are proved/referenced in the companion manuscript,
not asserted as axioms or packaged as a formalization of the full conjecture.
-/

namespace Borromean

/-- Choose a nondegenerate isosceles triangle whose signed weighted
midpoint drift is dominated by the positive width drift.
The index of the largest midpoint magnitude can be relabelled as 3. -/
theorem balance
    (m₁ m₂ m₃ d₁ d₂ d₃ : ℝ)
    (hm₁ : 0 < m₁) (hm₂ : 0 < m₂) (hm₃ : 0 < m₃)
    (h₁ : m₁ ≤ m₃) (h₂ : m₂ ≤ m₃)
    (hd₁ : 0 ≤ d₁) (hd₂ : 0 ≤ d₂) (hd₃ : 0 ≤ d₃)
    (hD : 0 < d₁+d₂+d₃) :
    ∃ c : ℝ, 0 < c ∧ c < 2 ∧
      -(d₁+d₂+c*d₃) < m₁+m₂-c*m₃ ∧
      m₁+m₂-c*m₃ < d₁+d₂+c*d₃ := by
  by_cases h : m₁+m₂ < 2*m₃
  · refine ⟨(m₁+m₂)/m₃, div_pos (by linarith) hm₃, ?_, ?_, ?_⟩
    · exact (div_lt_iff₀ hm₃).2 (by linarith)
    · have he : (m₁+m₂)/m₃*m₃ = m₁+m₂ := by field_simp
      have hp : 0 < d₁+d₂+((m₁+m₂)/m₃)*d₃ := by
        have hc : 0 < (m₁+m₂)/m₃ := div_pos (by linarith) hm₃
        by_cases hz : d₃ = 0
        · simp [hz]; linarith
        · have hp' := mul_pos hc (lt_of_le_of_ne hd₃ (Ne.symm hz))
          linarith
      linarith
    · have he : (m₁+m₂)/m₃*m₃ = m₁+m₂ := by field_simp
      have hp : 0 < d₁+d₂+((m₁+m₂)/m₃)*d₃ := by
        have hc : 0 < (m₁+m₂)/m₃ := div_pos (by linarith) hm₃
        by_cases hz : d₃ = 0
        · simp [hz]; linarith
        · have hp' := mul_pos hc (lt_of_le_of_ne hd₃ (Ne.symm hz))
          linarith
      linarith
  · have he : m₁+m₂ = 2*m₃ := by linarith
    let δ : ℝ := min 1 ((d₁+d₂+d₃)/(2*m₃))
    have hδ : 0 < δ := lt_min (by norm_num) (div_pos hD (by positivity))
    have hδ₁ : δ ≤ 1 := min_le_left _ _
    have hδ₂ : δ ≤ (d₁+d₂+d₃)/(2*m₃) := min_le_right _ _
    have hsmall : δ*(2*m₃) ≤ d₁+d₂+d₃ :=
      (le_div_iff₀ (by positivity : 0 < 2*m₃)).1 hδ₂
    have hc : 1 ≤ 2-δ := by linarith
    have hwidth : d₁+d₂+d₃ ≤ d₁+d₂+(2-δ)*d₃ := by
      have hh := mul_le_mul_of_nonneg_right hc hd₃
      linarith
    have hp := mul_pos hδ hm₃
    refine ⟨2-δ, by linarith, by linarith, ?_, ?_⟩
    · nlinarith
    · nlinarith

/-- A chord's two first-order endpoint changes can be prescribed
independently when the boundary graphs have unequal slopes. -/
theorem endpoint_translation (L R xminus xplus : ℝ) (h : R ≠ L) :
    ∃ u v : ℝ, u-L*v=xminus ∧ u-R*v=xplus := by
  let v := (xminus-xplus)/(R-L)
  have hRL : R-L ≠ 0 := sub_ne_zero.mpr h
  have he : (R-L)*v=xminus-xplus := by
    dsimp [v]
    field_simp
  exact ⟨xminus+L*v, v, by ring, by linarith [show (R-L)*v=xminus-xplus from he]⟩

/-- Endpoint sum conditions obtained from the signed midpoint/width balance. -/
theorem drift_signs (M D : ℝ) (h₁ : -D < M) (h₂ : M < D) :
    0 < M+D ∧ M-D < 0 := by constructor <;> linarith

/-- Distribute a strictly positive total drift into three equal
cyclic nesting margins. -/
theorem cyclic_positive (r₁ r₂ r₃ : ℝ) (h : 0 < r₁+r₂+r₃) :
    ∃ x₁ x₂ x₃ : ℝ,
      x₁+r₁ > x₂ ∧ x₂+r₂ > x₃ ∧ x₃+r₃ > x₁ := by
  let c := (r₁+r₂+r₃)/3
  have hc : 0 < c := by dsimp [c]; linarith
  refine ⟨0,r₁-c,r₁+r₂-2*c,?_,?_,?_⟩ <;> dsimp [c] at * <;> linarith

/-- Negative left-endpoint drift gives the opposite strict inclusions. -/
theorem cyclic_negative (l₁ l₂ l₃ : ℝ) (h : l₁+l₂+l₃ < 0) :
    ∃ x₁ x₂ x₃ : ℝ,
      x₁+l₁ < x₂ ∧ x₂+l₂ < x₃ ∧ x₃+l₃ < x₁ := by
  let c := -(l₁+l₂+l₃)/3
  have hc : 0 < c := by dsimp [c]; linarith
  refine ⟨0,l₁+c,l₁+l₂+2*c,?_,?_,?_⟩ <;> dsimp [c] at * <;> linarith

/-- Exact simultaneous cyclic nesting at first order. -/
theorem cyclic_nesting_coefficients
    (r₁ r₂ r₃ l₁ l₂ l₃ : ℝ)
    (hr : 0 < r₁+r₂+r₃) (hl : l₁+l₂+l₃ < 0) :
    ∃ p₁ p₂ p₃ q₁ q₂ q₃ : ℝ,
      p₂ < p₁+r₁ ∧ p₃ < p₂+r₂ ∧ p₁ < p₃+r₃ ∧
      q₁+l₁ < q₂ ∧ q₂+l₂ < q₃ ∧ q₃+l₃ < q₁ := by
  obtain ⟨p₁,p₂,p₃,h₁,h₂,h₃⟩ := cyclic_positive r₁ r₂ r₃ hr
  obtain ⟨q₁,q₂,q₃,h₄,h₅,h₆⟩ := cyclic_negative l₁ l₂ l₃ hl
  exact ⟨p₁,p₂,p₃,q₁,q₂,q₃,h₁,h₂,h₃,h₄,h₅,h₆⟩

/-- Nondegenerate triangle with side lengths 1, 1, c:
the squared height identity is exact. -/
theorem triangle_height (c : ℝ) (hc : 0 < c) (hc' : c < 2) :
    ∃ y : ℝ, 0 < y ∧ (c/2)^2+y^2=1 := by
  have h : 0 < 1-(c/2)^2 := by nlinarith
  refine ⟨Real.sqrt (1-(c/2)^2), Real.sqrt_pos.2 h, ?_⟩
  rw [Real.sq_sqrt h.le]
  ring

/-- The three line vectors (1, εc/2, εy), (1,0,0), (1,εc,0)
are independent: the only vanishing componentwise combination is zero. -/
theorem near_parallel_independence
    (ε c y a b d : ℝ) (he : ε ≠ 0) (hc : c ≠ 0) (hy : y ≠ 0)
    (h₁ : a+b+d=0) (h₂ : a*(ε*c/2)+d*(ε*c)=0)
    (h₃ : a*(ε*y)=0) : a=0 ∧ b=0 ∧ d=0 := by
  have ha : a=0 := (mul_eq_zero.mp h₃).resolve_right (mul_ne_zero he hy)
  have hd : d=0 := by
    apply (mul_eq_zero.mp ?_).resolve_right (mul_ne_zero he hc)
    simpa [ha] using h₂
  exact ⟨ha, by linarith, hd⟩

/-- Both endpoint reflections and the chord drift signs. -/
theorem reflected_drifts (r l : ℝ) :
    ((-r)+(-l))/2 = -((r+l)/2) ∧
    ((-r)-(-l))/2 = -((r-l)/2) ∧
    (l+r)/2=(r+l)/2 ∧ (l-r)/2= -((r-l)/2) := by
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

/-- If a difference divided by ε has a positive limit along ε>0,
then the difference really is positive for all sufficiently small ε>0. -/
theorem strict_from_first_order (f g : ℝ → ℝ) (d : ℝ) (hd : 0 < d)
    (h : Filter.Tendsto (fun ε => (f ε - g ε)/ε)
      (nhdsWithin 0 (Set.Ioi 0)) (nhds d)) :
    ∀ᶠ ε in nhdsWithin 0 (Set.Ioi 0), g ε < f ε := by
  have hq : ∀ᶠ ε in nhdsWithin 0 (Set.Ioi 0), 0 < (f ε-g ε)/ε :=
    h.eventually (lt_mem_nhds hd)
  have he : ∀ᶠ ε in nhdsWithin (0:ℝ) (Set.Ioi 0), 0 < ε :=
    self_mem_nhdsWithin
  filter_upwards [hq,he] with ε hq he
  exact sub_pos.mp ((div_pos_iff_of_pos_right he).mp hq)

/-- The positive-volume overlap bound in the similarity extension. -/
theorem overlap_positive (v s w overlap : ℝ)
    (hv : 0 < v) (hs : 1/2 < s^3) (hw : w < 3*v/2)
    (h : (1+s^3)*v-w ≤ overlap) : 0 < overlap := by
  have hh := mul_lt_mul_of_pos_right hs hv
  nlinarith

/-- Hausdorff errors of two moved copies with bounded ratio
fit inside the next separation threshold. -/
theorem scaled_error (A s err b : ℝ)
    (hA : 1 ≤ A) (hs : s ≤ A) (he : 0 ≤ err) (hb : 0 < b)
    (h : err < b/(3*(1+A))) : (1+s)*err < b := by
  have hden : 0 < 3*(1+A) := by linarith
  have hh := (lt_div_iff₀ hden).mp h
  have hle := mul_le_mul_of_nonneg_right hs he
  nlinarith

/-- Combine balancing and cyclic nesting into a single existential certificate. -/
theorem weighted_cyclic_nesting
    (m₁ m₂ m₃ d₁ d₂ d₃ : ℝ)
    (hm₁ : 0 < m₁) (hm₂ : 0 < m₂) (hm₃ : 0 < m₃)
    (h₁ : m₁ ≤ m₃) (h₂ : m₂ ≤ m₃)
    (hd₁ : 0 ≤ d₁) (hd₂ : 0 ≤ d₂) (hd₃ : 0 ≤ d₃)
    (hD : 0 < d₁+d₂+d₃) :
    ∃ c p₁ p₂ p₃ q₁ q₂ q₃ : ℝ, 0 < c ∧ c < 2 ∧
      p₂ < p₁+(m₁+d₁) ∧ p₃ < p₂+(m₂+d₂) ∧
      p₁ < p₃+c*(-m₃+d₃) ∧
      q₁+(m₁-d₁) < q₂ ∧ q₂+(m₂-d₂) < q₃ ∧
      q₃+c*(-m₃-d₃) < q₁ := by
  obtain ⟨c,hc,hc',hlo,hhi⟩ := balance m₁ m₂ m₃ d₁ d₂ d₃
    hm₁ hm₂ hm₃ h₁ h₂ hd₁ hd₂ hd₃ hD
  have hr : 0 < (m₁+d₁)+(m₂+d₂)+c*(-m₃+d₃) := by nlinarith
  have hl : (m₁-d₁)+(m₂-d₂)+c*(-m₃-d₃) < 0 := by nlinarith
  obtain ⟨p₁,p₂,p₃,q₁,q₂,q₃,hp₁,hp₂,hp₃,hq₁,hq₂,hq₃⟩ :=
    cyclic_nesting_coefficients _ _ _ _ _ _ hr hl
  exact ⟨c,p₁,p₂,p₃,q₁,q₂,q₃,hc,hc',hp₁,hp₂,hp₃,hq₁,hq₂,hq₃⟩

end Borromean

#print axioms Borromean.balance
#print axioms Borromean.endpoint_translation
#print axioms Borromean.cyclic_nesting_coefficients
#print axioms Borromean.triangle_height
#print axioms Borromean.near_parallel_independence
#print axioms Borromean.reflected_drifts
#print axioms Borromean.strict_from_first_order
#print axioms Borromean.overlap_positive
#print axioms Borromean.scaled_error


#print axioms Borromean.weighted_cyclic_nesting
