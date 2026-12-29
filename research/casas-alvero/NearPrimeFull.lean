import Mathlib

namespace CasasAlvero.NearPrime

/-- The reduced normalized polynomial has only the two proportional
coefficient forms whenever the three specified Hasse witnesses exist.
The characteristic-p support reduction is formalized separately. -/
theorem coefficient_classification {K : Type*} [Field K] (p : ℕ) (hp : p > 0)
    (b c d β γ η : K)
    (hb : β^2+b=0)
    (hfb : β^p*(β^2+b)+c*β^2+d*β=0)
    (hc : γ^p+c=0)
    (hfc : γ^p*(γ^2+b)+c*γ^2+d*γ=0)
    (hh : 2*η^p*η+2*c*η+d=0)
    (hfh : η^p*(η^2+b)+c*η^2+d*η=0) : d=0 ∧ b*c=0 := by
  by_cases hb0 : b=0
  · subst b
    have hdg : d*γ=0 := by linear_combination hfc - γ^2*hc
    by_contra! hfail
    have hd : d≠0 := by
      intro he
      exact hfail he (zero_mul c)
    have hg0 : γ=0 := (mul_eq_zero.mp hdg).resolve_left hd
    subst γ
    have hc0 : c=0 := by simpa [zero_pow (Nat.ne_of_gt hp)] using hc
    subst c
    have heta : η≠0 := by
      intro he
      subst η
      simp [zero_pow (Nat.ne_of_gt hp)] at hh
      exact hd hh
    have hfac : η*(η^p*η+d)=0 := by linear_combination hfh
    have hη : η^p*η+d=0 := (mul_eq_zero.mp hfac).resolve_left heta
    apply hd
    linear_combination 2*hη-hh
  · have hβ : β≠0 := by
      intro h
      subst β
      exact hb0 (by simpa using hb)
    have hb' : b = -β^2 := by linear_combination hb
    subst b
    have hdβ : β*(d+c*β)=0 := by linear_combination hfb
    have hd' : d = -(c*β) := by
      have hh' := (mul_eq_zero.mp hdβ).resolve_left hβ
      linear_combination hh'
    subst d
    by_cases hc0 : c=0
    · subst c
      simp
    · have hgfac : c*β*(β-γ)=0 := by
        linear_combination hfc - (γ^2-β^2)*hc
      have hg : γ=β := (sub_eq_zero.mp ((mul_eq_zero.mp hgfac).resolve_left (mul_ne_zero hc0 hβ))).symm
      subst γ
      have hc' : c= -β^p := by linear_combination hc
      subst c
      have hfac : (η-β)*(η^p*(η+β)-β^p*η)=0 := by linear_combination hfh
      have hη : η=β := by
        rcases mul_eq_zero.mp hfac with h | h
        · exact sub_eq_zero.mp h
        · have hn : β^p*β*(β-η)=0 := by
            linear_combination (η+β)*hh - 2*η*h
          exact (sub_eq_zero.mp ((mul_eq_zero.mp hn).resolve_left (mul_ne_zero (pow_ne_zero _ hβ) hβ))).symm
      subst η
      have hzero : β^p*β=0 := by linear_combination hh
      exact (mul_ne_zero (pow_ne_zero _ hβ) hβ hzero).elim

#print axioms coefficient_classification
end CasasAlvero.NearPrime
