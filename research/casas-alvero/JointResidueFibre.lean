import Mathlib

/-!
The final integer-matrix step in the degree-20 joint p=2/p=5
residue-fibre argument.

Rows have sums 4 and 16 (in either order), columns have sums 5, 10, 5.
If there are at most four nonzero cells, every cell is a distinct root
multiplicity in a hypothetical four-root example. The p=19
prime-plus-one obstruction makes one of those multiplicities equal to 1,
while the cited December 2026 degree-20 multiplicity bound (an arXiv preprint) makes every entry at most 6.
This finite arithmetic configuration is impossible.

The p-adic residue-fibre construction and the cited multiplicity bound
are not formalized here.
-/

namespace CasasAlvero

def jointPositiveCells (a b c d e f : Nat) : Nat :=
  (if a = 0 then 0 else 1) +
  (if b = 0 then 0 else 1) +
  (if c = 0 then 0 else 1) +
  (if d = 0 then 0 else 1) +
  (if e = 0 then 0 else 1) +
  (if f = 0 then 0 else 1)

theorem no_four_joint_fibres_with_simple_centroid
    (a b c d e f : Nat)
    (hrows :
      (a + b + c = 4 ∧ d + e + f = 16) ∨
      (a + b + c = 16 ∧ d + e + f = 4))
    (hcol₁ : a + d = 5)
    (hcol₂ : b + e = 10)
    (hcol₃ : c + f = 5)
    (hmax : a ≤ 6 ∧ b ≤ 6 ∧ c ≤ 6 ∧ d ≤ 6 ∧ e ≤ 6 ∧ f ≤ 6)
    (hsimple : a = 1 ∨ b = 1 ∨ c = 1 ∨ d = 1 ∨ e = 1 ∨ f = 1)
    (hcount : jointPositiveCells a b c d e f ≤ 4) : False := by
  rcases hrows with ⟨hrow₁, hrow₂⟩ | ⟨hrow₁, hrow₂⟩
  all_goals
    by_cases ha : a = 0 <;>
    by_cases hb : b = 0 <;>
    by_cases hc : c = 0 <;>
    by_cases hd : d = 0 <;>
    by_cases he : e = 0 <;>
    by_cases hf : f = 0
    all_goals
      simp [jointPositiveCells, ha, hb, hc, hd, he, hf] at hcount
      omega

#print axioms CasasAlvero.no_four_joint_fibres_with_simple_centroid

end CasasAlvero
