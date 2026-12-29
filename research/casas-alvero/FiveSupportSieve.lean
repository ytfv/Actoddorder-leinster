import Mathlib

/-!
Exact finite arithmetic certificate for the first-order degree-20
five-support sieve.

The mathematical reduction to the three elementary filters and the
all-unit p=19 recurrence is documented separately.  This file certifies
only the finite enumeration and modular recurrence, not the valuation
bridge or the Casas-Alvero conjecture itself.
-/

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace CasasAlvero

def degree20SmallIndices : List Nat :=
  (List.range 17).map (fun i => i + 2)

def degree20FourSupports : List (List Nat) :=
  degree20SmallIndices.flatMap (fun i =>
    (degree20SmallIndices.filter (fun j => decide (i < j))).flatMap (fun j =>
      (degree20SmallIndices.filter (fun k => decide (j < k))).flatMap (fun k =>
        (degree20SmallIndices.filter (fun l => decide (k < l))).map
          (fun l => [i, j, k, l]))))

/-- Necessary p=2, p=5, p=17 conditions when the full support is U ∪ {19}. -/
def degree20ElementarySupportFilter (U : List Nat) : Bool :=
  (U.contains 4 || U.contains 16) &&
  (U.contains 10 || (U.contains 5 && U.contains 15)) &&
  ((U.contains 3 || U.contains 17) || (U.contains 2 && U.contains 18))

def degree20FirstStageSupports : List (List Nat) :=
  degree20FourSupports.filter degree20ElementarySupportFilter

/-- The residue of a_m/19 for the all-unit witness recurrence.
    The leading contribution is -choose(20,m)/19; earlier supported
    coefficients contribute -choose(20-j,m-j) times their residues. -/
def degree20RawResidues (U : List Nat) : List (Nat × ZMod 19) :=
  U.foldl (fun acc m =>
    let previous := acc.foldl (fun total entry =>
      let j := entry.1
      let c := entry.2
      if j < m then
        total + (Nat.choose (20 - j) (m - j) : ZMod 19) * c
      else total) 0
    let current := -((Nat.choose 20 m / 19 : Nat) : ZMod 19) - previous
    acc ++ [(m, current)]) []

/-- The necessary first-order identity sum_m m (a_m/19) = 1 mod 19. -/
def degree20FirstOrderValue (U : List Nat) : ZMod 19 :=
  (degree20RawResidues U).foldl
    (fun total entry => total + (entry.1 : ZMod 19) * entry.2) 0

def degree20FirstOrderSupports : List (List Nat) :=
  degree20FirstStageSupports.filter
    (fun U => degree20FirstOrderValue U == 1)

theorem degree20_first_stage_count :
    degree20FirstStageSupports.length = 58 := by
  decide +kernel

theorem degree20_first_order_supports :
    degree20FirstOrderSupports =
      [[3, 4, 10, 18],
       [3, 10, 16, 17],
       [4, 5, 10, 17],
       [4, 10, 12, 17],
       [8, 10, 16, 17]] := by
  decide +kernel

#print axioms degree20_first_stage_count
#print axioms degree20_first_order_supports

end CasasAlvero
