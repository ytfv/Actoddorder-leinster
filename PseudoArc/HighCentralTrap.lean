import Mathlib
import PseudoArc.WalkerSeparation

/-!
# High central letters and period doubling

This module records the high-central-height half of the sawtooth argument
using the actual height margins.  It is deliberately separate from the
Leinster group formalisation.
-/

namespace PseudoArc

/-- A letter whose height is strictly above the top of the enlarged tent
window cannot be occupied during that window: occupation would force the
letter height to be at most the tent level plus ε. -/
theorem high_letter_forbids_occupation
    (H c' ε level : ℝ)
    (hH : c' + 9 * ε < H)
    (hlevel : level ≤ c' + 8 * ε)
    (hoccupied : H ≤ level + ε) : False := by
  linarith

/-- Both high central letters are forbidden throughout the enlarged tent
window, provided the height estimate for crossing applies at each time. -/
theorem high_central_letters_forbidden
    (p : ℕ → ℕ) (qL qR : ℕ)
    (HL HR c' ε : ℝ) (level : ℕ → ℝ)
    (hHL : c' + 9 * ε < HL)
    (hHR : c' + 9 * ε < HR)
    (hlevel : ∀ k, level k ≤ c' + 8 * ε)
    (hcrossL : ∀ k, p k = qL → HL ≤ level k + ε)
    (hcrossR : ∀ k, p k = qR → HR ≤ level k + ε) :
    (∀ k, p k ≠ qL) ∧ (∀ k, p k ≠ qR) := by
  constructor
  · intro k hk
    exact (high_letter_forbids_occupation HL c' ε (level k)
      hHL (hlevel k) (hcrossL k hk)).elim
  · intro k hk
    exact (high_letter_forbids_occupation HR c' ε (level k)
      hHR (hlevel k) (hcrossR k hk)).elim

/-- High central letters trap a unit-step walker between them once its
initial position lies in the intervening component.  This is the exact
ordered-track consequence; the geometric identification of the lifted
path with at most two tree vertices remains a separate obligation. -/
theorem high_central_trapping
    (p : ℕ → ℕ) (qL qR a b : ℕ) (hab : a ≤ b)
    (hstep : ∀ n, n < b →
      p (n + 1) ≤ p n + 1 ∧ p n ≤ p (n + 1) + 1)
    (HL HR c' ε : ℝ) (level : ℕ → ℝ)
    (hHL : c' + 9 * ε < HL)
    (hHR : c' + 9 * ε < HR)
    (hlevel : ∀ k, a ≤ k → k ≤ b → level k ≤ c' + 8 * ε)
    (hcrossL : ∀ k, a ≤ k → k ≤ b → p k = qL →
      HL ≤ level k + ε)
    (hcrossR : ∀ k, a ≤ k → k ≤ b → p k = qR →
      HR ≤ level k + ε)
    (hinit : qL < p a ∧ p a < qR) :
    qL < p b ∧ p b < qR := by
  apply stays_between_two_forbidden_letters p qL qR a b hab hstep
  · intro k hak hkb hk
    exact (high_letter_forbids_occupation HL c' ε (level k)
      hHL (hlevel k hak hkb) (hcrossL k hak hkb hk)).elim
  · intro k hak hkb hk
    exact (high_letter_forbids_occupation HR c' ε (level k)
      hHR (hlevel k hak hkb) (hcrossR k hak hkb hk)).elim
  · exact hinit

/-- If a period-doubling argument produces a repeated point among
x, f x, f² x, then injectivity of f upgrades that repetition to
f² x = x. -/
theorem repeated_three_iterates_forces_square
    {α : Type*} (f : α → α) (x : α)
    (hinj : Function.Injective f)
    (hrepeat :
      x = f x ∨ x = f (f x) ∨ f x = f (f x)) :
    f (f x) = x := by
  rcases hrepeat with h | h | h
  · have hx : f x = f (f x) := congrArg f h
    calc
      f (f x) = f x := hx.symm
      _ = x := h.symm
  · exact h.symm
  · have hx : x = f x := hinj h
    calc
      f (f x) = f x := h.symm
      _ = x := hx.symm

end PseudoArc
