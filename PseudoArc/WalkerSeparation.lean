import Mathlib

/-!
# Walker separation by a forbidden letter

Letters are linearly ordered along the track. A walker whose letter index
changes by at most one at each step cannot pass from one side of a letter q
to the other without occupying q. This is the discrete separation fact
needed in the low-central-height case.
-/

namespace PseudoArc

/-- A unit-step walk cannot change sides of q on an interval on which it
never occupies q. -/
theorem side_invariant_of_unit_steps
    (p : ℕ → ℕ) (q a b : ℕ) (hab : a ≤ b)
    (hstep : ∀ n, n < b →
      p (n + 1) ≤ p n + 1 ∧ p n ≤ p (n + 1) + 1)
    (havoid : ∀ n, a ≤ n → n ≤ b → p n ≠ q) :
    (p a < q → p b < q) ∧ (p a > q → p b > q) := by
  have hside : ∀ n, a ≤ n → n ≤ b →
      (p a < q → p n < q) ∧ (p a > q → p n > q) := by
    intro n han
    induction n, han using Nat.le_induction with
    | base =>
        intro hnb
        exact ⟨fun h => h, fun h => h⟩
    | succ n hn ih =>
        intro hnb
        have hprev : n ≤ b := by omega
        have hprevSide := ih hprev
        have hstepn := hstep n (by omega)
        have havoidn := havoid (n + 1) (by omega) hnb
        constructor
        · intro hleft
          have hleft' := hprevSide.1 hleft
          omega
        · intro hright
          have hright' := hprevSide.2 hright
          omega
  exact hside b hab (by rfl)

/-- A walker initially between two letters cannot leave that interval if
neither boundary letter is ever occupied. This is the discrete form of the
high-central-height trapping step. -/
theorem stays_between_two_forbidden_letters
    (p : ℕ → ℕ) (qL qR a b : ℕ) (hab : a ≤ b)
    (hstep : ∀ n, n < b →
      p (n + 1) ≤ p n + 1 ∧ p n ≤ p (n + 1) + 1)
    (havoidL : ∀ n, a ≤ n → n ≤ b → p n ≠ qL)
    (havoidR : ∀ n, a ≤ n → n ≤ b → p n ≠ qR)
    (hinit : qL < p a ∧ p a < qR) :
    qL < p b ∧ p b < qR := by
  have hleft := side_invariant_of_unit_steps p qL a b hab hstep havoidL
  have hright := side_invariant_of_unit_steps p qR a b hab hstep havoidR
  exact ⟨hleft.2 hinit.1, hright.1 hinit.2⟩

/-- The low-height margin used in the enlarged tent window makes occupation
of the central letter impossible. -/
theorem low_height_forbids_occupation
    (H c ε level : ℝ)
    (hH : H < c - 9 * ε)
    (hlevel : c - 8 * ε ≤ level)
    (hoccupied : H ≥ level - ε) : False := by
  linarith

/-- Among finitely many walkers none of which occupies q, at least half
lie on one fixed side of q. The chosen side is represented by one of the
two filters in the disjunction. -/
theorem one_side_has_at_least_half
    {α : Type*} [Fintype α] (p : α → ℕ) (q : ℕ)
    (havoid : ∀ x, p x ≠ q) :
    Fintype.card α ≤
      2 * (Finset.univ.filter (fun x => p x < q)).card ∨
    Fintype.card α ≤
      2 * (Finset.univ.filter (fun x => q < p x)).card := by
  classical
  let L : Finset α := Finset.univ.filter (fun x => p x < q)
  let R : Finset α := Finset.univ.filter (fun x => q < p x)
  have hdisj : Disjoint L R := by
    apply Finset.disjoint_left.mpr
    intro x hx hy
    simp only [L, R, Finset.mem_filter, Finset.mem_univ, true_and] at hx hy
    omega
  have hcover : L ∪ R = Finset.univ := by
    ext x
    simp only [L, R, Finset.mem_union, Finset.mem_filter,
      Finset.mem_univ, true_and]
    constructor
    · intro _
      trivial
    · intro _
      have hx := havoid x
      by_cases hlt : p x < q
      · exact Or.inl hlt
      · right
        omega
  have hsum : Fintype.card α = L.card + R.card := by
    calc
      Fintype.card α = (Finset.univ : Finset α).card := by simp
      _ = (L ∪ R).card := by rw [hcover]
      _ = L.card + R.card := Finset.card_union_of_disjoint hdisj
  rcases le_total L.card R.card with hLR | hRL
  · right
    have hlarge : Fintype.card α ≤ 2 * R.card := by omega
    simpa [R] using hlarge
  · left
    have hlarge : Fintype.card α ≤ 2 * L.card := by omega
    simpa [L] using hlarge

end PseudoArc
