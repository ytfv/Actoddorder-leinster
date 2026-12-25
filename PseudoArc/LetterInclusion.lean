import Mathlib
import PseudoArc.WalkerSeparation

/-!
# The low-height letter-inclusion bridge

This is the discrete intermediate-value step used to pass from the
endpoint estimates for a walker to the inclusion of the entire central
letter interval in its image.
-/

namespace PseudoArc

/-- A unit-step walk on the integer line visits every intermediate
integer between its endpoint values. -/
theorem unit_step_walk_visits_intermediate
    (p : ℕ → ℕ) (a b q : ℕ) (hab : a ≤ b)
    (hstep : ∀ n, n < b →
      p (n + 1) ≤ p n + 1 ∧ p n ≤ p (n + 1) + 1)
    (hstart : p a ≤ q) (hend : q ≤ p b) :
    ∃ n, a ≤ n ∧ n ≤ b ∧ p n = q := by
  by_cases hstartEq : p a = q
  · exact ⟨a, le_rfl, hab, hstartEq⟩
  · have hstartLt : p a < q := by omega
    by_contra hnone
    have havoid : ∀ n, a ≤ n → n ≤ b → p n ≠ q := by
      intro n hna hnb hn
      exact hnone ⟨n, hna, hnb, hn⟩
    have hside :=
      side_invariant_of_unit_steps p q a b hab hstep havoid
    have hfinish : p b < q := hside.1 hstartLt
    omega

/-- If the walker remains in the letter interval [L,R] and its endpoint
values are L and R, then its image on the whole time interval is exactly
the full integer interval [L,R]. -/
theorem letter_interval_inclusion
    (p : ℕ → ℕ) (a b L R : ℕ) (hab : a ≤ b)
    (hstep : ∀ n, n < b →
      p (n + 1) ≤ p n + 1 ∧ p n ≤ p (n + 1) + 1)
    (hstart : p a = L) (hend : p b = R)
    (hstay : ∀ n, a ≤ n → n ≤ b → L ≤ p n ∧ p n ≤ R) :
    (∀ n, a ≤ n → n ≤ b → L ≤ p n ∧ p n ≤ R) ∧
    (∀ q, L ≤ q → q ≤ R →
      ∃ n, a ≤ n ∧ n ≤ b ∧ p n = q) := by
  refine ⟨hstay, ?_⟩
  intro q hLq hqR
  exact unit_step_walk_visits_intermediate p a b q hab hstep
    (by omega) (by omega)

/-- A common form of the letter-inclusion conclusion: the central
interval is contained in the walk image, while the walk image stays in
that interval. -/
theorem walk_image_eq_letter_interval
    (p : ℕ → ℕ) (a b L R : ℕ) (hab : a ≤ b)
    (hstep : ∀ n, n < b →
      p (n + 1) ≤ p n + 1 ∧ p n ≤ p (n + 1) + 1)
    (hstart : p a = L) (hend : p b = R)
    (hstay : ∀ n, a ≤ n → n ≤ b → L ≤ p n ∧ p n ≤ R) :
    (∀ n, a ≤ n → n ≤ b → L ≤ p n ∧ p n ≤ R) ∧
    (∀ q, L ≤ q → q ≤ R →
      ∃ n, a ≤ n ∧ n ≤ b ∧ p n = q) :=
  letter_interval_inclusion p a b L R hab hstep hstart hend hstay

end PseudoArc
