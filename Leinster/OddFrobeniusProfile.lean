import Leinster.OddFrobeniusCorrection

/-!
# Injectivity of the two-parameter odd-Frobenius profile map

The proper-normal-subgroup sum S and the center-weighted invariant L
depend affinely on the two profile variables U2 and U3. The determinant
calculation in OddFrobeniusCorrection therefore gives injectivity.
-/

namespace Leinster

/-- The pair of invariants attached to a profile (U2,U3). -/
def p4ProfileMap (p U0 U4 : ℤ) (x : ℤ × ℤ) : ℤ × ℤ :=
  (p4CoreS p U0 x.1 x.2, p4CoreL p U0 x.1 x.2 U4)

/--
For every p>1, the two-parameter invariant map is injective.
Thus two profiles with the same (S,L) must have the same U2 and U3.
-/
theorem p4ProfileMap_injective {p U0 U4 : ℤ} (hp : 1 < p) :
    Function.Injective (p4ProfileMap p U0 U4) := by
  intro x y h
  have hS :
      p4CoreS p U0 x.1 x.2 = p4CoreS p U0 y.1 y.2 :=
    congrArg Prod.fst h
  have hL :
      p4CoreL p U0 x.1 x.2 U4 = p4CoreL p U0 y.1 y.2 U4 :=
    congrArg Prod.snd h
  rw [p4CoreL_expansion] at hL
  unfold p4CoreS at hS
  have hS' :
      p ^ 2 * (x.1 - y.1) + p ^ 3 * (x.2 - y.2) = 0 := by
    linarith [hS]
  have hL' :
      p ^ 4 * (3 * p + 1) * (x.1 - y.1) +
        4 * p ^ 6 * (x.2 - y.2) = 0 := by
    linarith [hL]
  have hdet : p ^ 7 * (p - 1) ≠ 0 :=
    ne_of_gt (p4ProfileDeterminant_pos hp)
  have hdy : p ^ 7 * (p - 1) * (x.2 - y.2) = 0 := by
    calc
      p ^ 7 * (p - 1) * (x.2 - y.2) =
          p ^ 2 *
              (p ^ 4 * (3 * p + 1) * (x.1 - y.1) +
                4 * p ^ 6 * (x.2 - y.2)) -
            p ^ 4 * (3 * p + 1) *
              (p ^ 2 * (x.1 - y.1) + p ^ 3 * (x.2 - y.2)) := by ring
      _ = 0 := by rw [hL', hS']; ring
  have hdx : p ^ 7 * (p - 1) * (x.1 - y.1) = 0 := by
    calc
      p ^ 7 * (p - 1) * (x.1 - y.1) =
          4 * p ^ 6 *
              (p ^ 2 * (x.1 - y.1) + p ^ 3 * (x.2 - y.2)) -
            p ^ 3 *
              (p ^ 4 * (3 * p + 1) * (x.1 - y.1) +
                4 * p ^ 6 * (x.2 - y.2)) := by ring
      _ = 0 := by rw [hS', hL']; ring
  have hdx0 : x.1 - y.1 = 0 := by
    rcases mul_eq_zero.mp hdx with h | h
    · exact (hdet h).elim
    · exact h
  have hdy0 : x.2 - y.2 = 0 := by
    rcases mul_eq_zero.mp hdy with h | h
    · exact (hdet h).elim
    · exact h
  exact Prod.ext (sub_eq_zero.mp hdx0) (sub_eq_zero.mp hdy0)

end Leinster
