import Mathlib

/-! Exact entrywise proposition from the revised Wang Challenge (pinned upstream
ec286a58f6e6c3807c46d1524f4f7ac3c52c6a59), used here only as an explicit
hypothesis. The external proof replay is separate. -/

namespace Springer.WangBridge
open scoped BigOperators

abbrev SL := Matrix.SpecialLinearGroup (Fin 2) ℚ
abbrev M := Matrix (Fin 2) (Fin 2) ℚ

def ambient (t : ℕ) : Subgroup SL :=
  let R := Subring.closure {(t : ℚ)⁻¹}
  (Matrix.SpecialLinearGroup.map (n := Fin 2) R.subtype).range

def allowed (S : Set ℕ) (x : ℚ) : Prop :=
  ∀ p : ℕ, p.Prime → p ∣ x.den → p ∈ S

def arithmetic (G : Subgroup SL) (S : Set ℕ) : Prop :=
  S.Nonempty ∧ (∀ p ∈ S, Nat.Prime p) ∧
  ∃ P : M, P.det ≠ 0 ∧ ∃ m : ℕ, 0 < m ∧
    (∀ g ∈ G, ∀ i j, allowed S ((P⁻¹ * g.val * P) i j)) ∧
    (∀ g : SL, (∀ i j, ∃ x : ℚ, allowed S x ∧
       (P⁻¹ * g.val * P - 1) i j = (m : ℚ) * x) → g ∈ G)

def realDenseUnipotent (G : Subgroup SL) : Prop :=
  Dense ((Matrix.SpecialLinearGroup.map (n := Fin 2) (Rat.castHom ℝ)) '' (G : Set SL)) ∧
    ∃ u ∈ G, u ≠ 1 ∧ IsNilpotent (u.val - 1)

def unboundedPrimes (G : Subgroup SL) : Set ℕ :=
  {p | p.Prime ∧ ∀ B : ℚ, ∃ g ∈ G, ∃ i j, B < padicNorm p (g.val i j)}

/-- Literal entrywise classification proposition of the upstream statement. -/
def WangEntrywise : Prop :=
  ∀ G : Subgroup SL,
    (realDenseUnipotent G ↔ ∃ S : Set ℕ, arithmetic G S) ∧
    ∀ S : Set ℕ, arithmetic G S →
      S = unboundedPrimes G ∧ (Group.FG G ↔ S.Finite) ∧
      ∀ h : S.Finite, G.Commensurable (ambient (∏ p ∈ h.toFinset, p))

/-- A principal level over all rational primes is the whole group. -/
theorem top_of_all_primes {G : Subgroup SL} {S : Set ℕ}
    (h : arithmetic G S) (hS : ∀ p : ℕ, p.Prime → p ∈ S) : G = ⊤ := by
  rcases h with ⟨hne, hs, P, hp, m, hm, hint, hlev⟩
  apply le_antisymm le_top
  intro g _
  apply hlev g
  intro i j
  let q : ℚ := (P⁻¹ * g.val * P - 1) i j
  refine ⟨q / (m : ℚ), ?_, ?_⟩
  · intro p hp _
    exact hS p hp
  · change q = (m : ℚ) * (q / (m : ℚ))
    have hm' : (m : ℚ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hm)
    field_simp [hm'] <;> ring

/-- The exact Wang entrywise theorem implies fullness for a real-dense
unipotent-containing subgroup unbounded at every prime. This is conditional
on the explicit theorem proposition, not a new axiom. -/
theorem top_of_wang (wang : WangEntrywise) (G : Subgroup SL)
    (hG : realDenseUnipotent G)
    (hp : ∀ p : ℕ, p.Prime → p ∈ unboundedPrimes G) : G = ⊤ := by
  have hW := wang G
  obtain ⟨S, hS⟩ := hW.1.mp hG
  have hEq : S = unboundedPrimes G := (hW.2 S hS).1
  apply top_of_all_primes hS
  intro p hp'
  rw [hEq]
  exact hp p hp'

#print axioms top_of_all_primes
#print axioms top_of_wang

end Springer.WangBridge
