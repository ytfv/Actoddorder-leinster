import Leinster.OddFrobeniusCorrection

/-!
# Injectivity of the odd-Frobenius profile invariants

The proper-normal sum S and the center-weighted invariant L depend
affinely on the two profile variables U2 and U3. The determinant
p^7(p-1) proves injectivity. The same remains true after adjoining
the coprime factors C_r × C_5, since both profile-dependent coordinates
are scaled by 6(r+1).
-/

namespace Leinster

/-- The pair of invariants attached to a profile (U2,U3). -/
def p4ProfileMap (p U0 U4 : ℤ) (x : ℤ × ℤ) : ℤ × ℤ :=
  (p4CoreS p U0 x.1 x.2, p4CoreL p U0 x.1 x.2 U4)

/--
For every p>1, the two-parameter invariant map is injective.
Thus equal (S,L) pairs force equal profile variables U2 and U3.
-/
theorem p4ProfileMap_injective {p U0 U4 : ℤ} (hp : 1 < p) :
    Function.Injective (p4ProfileMap p U0 U4) := by
  intro x y h
  have hS :
      p4CoreS p U0 x.1 x.2 = p4CoreS p U0 y.1 y.2 := by
    simpa [p4ProfileMap] using congrArg Prod.fst h
  have hL :
      p4CoreL p U0 x.1 x.2 U4 = p4CoreL p U0 y.1 y.2 U4 := by
    simpa [p4ProfileMap] using congrArg Prod.snd h
  rw [p4CoreL_expansion] at hL
  unfold p4CoreS at hS
  ring_nf at hS hL
  have hS' :
      p ^ 2 * (x.1 - y.1) + p ^ 3 * (x.2 - y.2) = 0 := by
    linear_combination hS
  have hL' :
      p ^ 4 * (3 * p + 1) * (x.1 - y.1) +
        4 * p ^ 6 * (x.2 - y.2) = 0 := by
    linear_combination hL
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

/-- The augmented invariant pair after adjoining C_r × C_5. -/
def p4AugmentedProfileMap (p r U0 U4 : ℤ) (x : ℤ × ℤ) : ℤ × ℤ :=
  (p4AugmentedS r (p ^ 4 * U4) (p4CoreS p U0 x.1 x.2),
   p4AugmentedL p r (p ^ 4 * U4)
     (p4CoreS p U0 x.1 x.2)
     (p4CoreT1 p U0 x.1 x.2 U4)
     (p4CoreT2 p U0 x.1 x.2 U4)
     (p4CoreT3 p U0 x.1 x.2 U4))

/--
The augmented map remains injective for p>1 and r≥0. The extra cyclic
factors add profile-independent constants and multiply both variable
coordinates by 6(r+1), so they do not destroy identifiability.
-/
theorem p4AugmentedProfileMap_injective
    {p r U0 U4 : ℤ} (hp : 1 < p) (hr : 0 ≤ r) :
    Function.Injective (p4AugmentedProfileMap p r U0 U4) := by
  intro x y h
  have hS :
      p4AugmentedS r (p ^ 4 * U4) (p4CoreS p U0 x.1 x.2) =
        p4AugmentedS r (p ^ 4 * U4) (p4CoreS p U0 y.1 y.2) := by
    simpa [p4AugmentedProfileMap] using congrArg Prod.fst h
  have hL :
      p4AugmentedL p r (p ^ 4 * U4)
          (p4CoreS p U0 x.1 x.2)
          (p4CoreT1 p U0 x.1 x.2 U4)
          (p4CoreT2 p U0 x.1 x.2 U4)
          (p4CoreT3 p U0 x.1 x.2 U4) =
        p4AugmentedL p r (p ^ 4 * U4)
          (p4CoreS p U0 y.1 y.2)
          (p4CoreT1 p U0 y.1 y.2 U4)
          (p4CoreT2 p U0 y.1 y.2 U4) (p4CoreT3 p U0 y.1 y.2 U4) := by
    simpa [p4AugmentedProfileMap] using congrArg Prod.snd h
  simp [p4AugmentedS] at hS
  simp [p4AugmentedL_expansion] at hL
  ring_nf at hS hL
  have hfac : 6 * (r + 1) ≠ 0 := by positivity
  have hS0 : p4CoreS p U0 x.1 x.2 = p4CoreS p U0 y.1 y.2 := by
    have hmul :
        6 * (r + 1) *
          (p4CoreS p U0 x.1 x.2 - p4CoreS p U0 y.1 y.2) = 0 := by
      calc
        6 * (r + 1) *
            (p4CoreS p U0 x.1 x.2 - p4CoreS p U0 y.1 y.2) =
            (6 * (r + 1) * p4CoreS p U0 x.1 x.2 +
                (r + 6) * p ^ 4 * U4) -
              (6 * (r + 1) * p4CoreS p U0 y.1 y.2 +
                (r + 6) * p ^ 4 * U4) := by ring
        _ = 0 := by linear_combination hS
    have hdiff := (mul_eq_zero.mp hmul).resolve_left hfac
    exact sub_eq_zero.mp hdiff
  have hL0 : p4CoreL p U0 x.1 x.2 U4 =
      p4CoreL p U0 y.1 y.2 U4 := by
    have hmul :
        6 * (r + 1) *
          (p4CoreL p U0 x.1 x.2 U4 - p4CoreL p U0 y.1 y.2 U4) = 0 := by
      calc
        6 * (r + 1) *
            (p4CoreL p U0 x.1 x.2 U4 - p4CoreL p U0 y.1 y.2 U4) =
            (6 * (r + 1) * p4CoreL p U0 x.1 x.2 U4 +
                (r + 6) * p ^ 4 * U4 * (1 + p + p ^ 2 + p ^ 3)) -
              (6 * (r + 1) * p4CoreL p U0 y.1 y.2 U4 +
                (r + 6) * p ^ 4 * U4 * (1 + p + p ^ 2 + p ^ 3)) := by ring
        _ = 0 := by linear_combination hL
    have hdiff := (mul_eq_zero.mp hmul).resolve_left hfac
    exact sub_eq_zero.mp hdiff
  have hxy : p4ProfileMap p U0 U4 x = p4ProfileMap p U0 U4 y := by
    exact Prod.ext hS0 hL0
  exact p4ProfileMap_injective hp hxy

end Leinster
