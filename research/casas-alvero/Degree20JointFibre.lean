import Mathlib

/-!
# Degree-20 joint residue-fibre root count

The p=2 and p=5 reductions give a 2x3 contingency table of root
multiplicities. Its row margins are (4,16) or (16,4), and its column
margins are a permutation of (5,10,5). If every individual root has
multiplicity at most M, a cell containing q roots counted with
multiplicity requires at least ceil(q/M) distinct roots.

This file formalizes the resulting lower bounds using only the row and
column margins. The accompanying Python program independently enumerates
all feasible contingency tables and checks sharpness.
-/

namespace CasasAlvero

/-- The least number of parts of size at most k needed to cover n objects. -/
def cellRootCount (n k : ℕ) : ℕ := (n + k - 1) / k

lemma cellRootCount_cover (n : ℕ) (k : ℕ) (hk : 0 < k) :
    n ≤ k * cellRootCount n k := by
  unfold cellRootCount
  have hdecomp := Nat.mod_add_div (n + k - 1) k
  have hrem := Nat.mod_lt (n + k - 1) hk
  omega

lemma cellRootCount_cover_two (n : ℕ) :
    n ≤ 2 * cellRootCount n 2 := by
  exact cellRootCount_cover n 2 (by omega)

lemma cellRootCount_cover_three (n : ℕ) :
    n ≤ 3 * cellRootCount n 3 := by
  exact cellRootCount_cover n 3 (by omega)

lemma cellRootCount_cover_four (n : ℕ) :
    n ≤ 4 * cellRootCount n 4 := by
  exact cellRootCount_cover n 4 (by omega)

lemma cellRootCount_cover_five (n : ℕ) :
    n ≤ 5 * cellRootCount n 5 := by
  exact cellRootCount_cover n 5 (by omega)

lemma cellRootCount_cover_six (n : ℕ) :
    n ≤ 6 * cellRootCount n 6 := by
  exact cellRootCount_cover n 6 (by omega)

/-- The two p=2 residue classes have total multiplicities 4 and 16. -/
def JointRows (a b c d e f : ℕ) : Prop :=
  (a + b + c = 4 ∧ d + e + f = 16) ∨
  (a + b + c = 16 ∧ d + e + f = 4)

/-- The p=5 residue classes have column totals (5,10,5), (5,5,10),
or (10,5,5). -/
def JointColumns (a b c d e f : ℕ) : Prop :=
  (a + d = 5 ∧ b + e = 10 ∧ c + f = 5) ∨
  (a + d = 5 ∧ b + e = 5 ∧ c + f = 10) ∨
  (a + d = 10 ∧ b + e = 5 ∧ c + f = 5)

/-- With maximum root multiplicity two, the column margins force 11 roots. -/
theorem joint_fibre_roots_at_least_eleven
    (a b c d e f : ℕ) (hcols : JointColumns a b c d e f) :
    11 ≤ cellRootCount a 2 + cellRootCount b 2 + cellRootCount c 2 +
      cellRootCount d 2 + cellRootCount e 2 + cellRootCount f 2 := by
  rcases hcols with ⟨h0, h1, h2⟩ | ⟨h0, h1, h2⟩ | ⟨h0, h1, h2⟩
  · have ha := cellRootCount_cover_two a
    have hb := cellRootCount_cover_two b
    have hc := cellRootCount_cover_two c
    have hd := cellRootCount_cover_two d
    have he := cellRootCount_cover_two e
    have hf := cellRootCount_cover_two f
    have hcol0 : 3 ≤ cellRootCount a 2 + cellRootCount d 2 := by omega
    have hcol1 : 5 ≤ cellRootCount b 2 + cellRootCount e 2 := by omega
    have hcol2 : 3 ≤ cellRootCount c 2 + cellRootCount f 2 := by omega
    omega
  · have ha := cellRootCount_cover_two a
    have hb := cellRootCount_cover_two b
    have hc := cellRootCount_cover_two c
    have hd := cellRootCount_cover_two d
    have he := cellRootCount_cover_two e
    have hf := cellRootCount_cover_two f
    have hcol0 : 3 ≤ cellRootCount a 2 + cellRootCount d 2 := by omega
    have hcol1 : 3 ≤ cellRootCount b 2 + cellRootCount e 2 := by omega
    have hcol2 : 5 ≤ cellRootCount c 2 + cellRootCount f 2 := by omega
    omega
  · have ha := cellRootCount_cover_two a
    have hb := cellRootCount_cover_two b
    have hc := cellRootCount_cover_two c
    have hd := cellRootCount_cover_two d
    have he := cellRootCount_cover_two e
    have hf := cellRootCount_cover_two f
    have hcol0 : 5 ≤ cellRootCount a 2 + cellRootCount d 2 := by omega
    have hcol1 : 3 ≤ cellRootCount b 2 + cellRootCount e 2 := by omega
    have hcol2 : 3 ≤ cellRootCount c 2 + cellRootCount f 2 := by omega
    omega

/-- With maximum root multiplicity three, the row margins force 8 roots. -/
theorem joint_fibre_roots_at_least_eight
    (a b c d e f : ℕ) (hrows : JointRows a b c d e f) :
    8 ≤ cellRootCount a 3 + cellRootCount b 3 + cellRootCount c 3 +
      cellRootCount d 3 + cellRootCount e 3 + cellRootCount f 3 := by
  rcases hrows with ⟨h0, h1⟩ | ⟨h0, h1⟩
  · have ha := cellRootCount_cover_three a
    have hb := cellRootCount_cover_three b
    have hc := cellRootCount_cover_three c
    have hd := cellRootCount_cover_three d
    have he := cellRootCount_cover_three e
    have hf := cellRootCount_cover_three f
    have hrow0 : 2 ≤ cellRootCount a 3 + cellRootCount b 3 + cellRootCount c 3 := by omega
    have hrow1 : 6 ≤ cellRootCount d 3 + cellRootCount e 3 + cellRootCount f 3 := by omega
    omega
  · have ha := cellRootCount_cover_three a
    have hb := cellRootCount_cover_three b
    have hc := cellRootCount_cover_three c
    have hd := cellRootCount_cover_three d
    have he := cellRootCount_cover_three e
    have hf := cellRootCount_cover_three f
    have hrow0 : 6 ≤ cellRootCount a 3 + cellRootCount b 3 + cellRootCount c 3 := by omega
    have hrow1 : 2 ≤ cellRootCount d 3 + cellRootCount e 3 + cellRootCount f 3 := by omega
    omega

/-- With maximum root multiplicity four, the column margins force 7 roots. -/
theorem joint_fibre_roots_at_least_seven
    (a b c d e f : ℕ) (hcols : JointColumns a b c d e f) :
    7 ≤ cellRootCount a 4 + cellRootCount b 4 + cellRootCount c 4 +
      cellRootCount d 4 + cellRootCount e 4 + cellRootCount f 4 := by
  rcases hcols with ⟨h0, h1, h2⟩ | ⟨h0, h1, h2⟩ | ⟨h0, h1, h2⟩
  · have ha := cellRootCount_cover_four a
    have hb := cellRootCount_cover_four b
    have hc := cellRootCount_cover_four c
    have hd := cellRootCount_cover_four d
    have he := cellRootCount_cover_four e
    have hf := cellRootCount_cover_four f
    have hcol0 : 2 ≤ cellRootCount a 4 + cellRootCount d 4 := by omega
    have hcol1 : 3 ≤ cellRootCount b 4 + cellRootCount e 4 := by omega
    have hcol2 : 2 ≤ cellRootCount c 4 + cellRootCount f 4 := by omega
    omega
  · have ha := cellRootCount_cover_four a
    have hb := cellRootCount_cover_four b
    have hc := cellRootCount_cover_four c
    have hd := cellRootCount_cover_four d
    have he := cellRootCount_cover_four e
    have hf := cellRootCount_cover_four f
    have hcol0 : 2 ≤ cellRootCount a 4 + cellRootCount d 4 := by omega
    have hcol1 : 2 ≤ cellRootCount b 4 + cellRootCount e 4 := by omega
    have hcol2 : 3 ≤ cellRootCount c 4 + cellRootCount f 4 := by omega
    omega
  · have ha := cellRootCount_cover_four a
    have hb := cellRootCount_cover_four b
    have hc := cellRootCount_cover_four c
    have hd := cellRootCount_cover_four d
    have he := cellRootCount_cover_four e
    have hf := cellRootCount_cover_four f
    have hcol0 : 3 ≤ cellRootCount a 4 + cellRootCount d 4 := by omega
    have hcol1 : 2 ≤ cellRootCount b 4 + cellRootCount e 4 := by omega
    have hcol2 : 2 ≤ cellRootCount c 4 + cellRootCount f 4 := by omega
    omega

/-- With maximum root multiplicity five, the row margins force 5 roots. -/
theorem joint_fibre_roots_at_least_five
    (a b c d e f : ℕ) (hrows : JointRows a b c d e f) :
    5 ≤ cellRootCount a 5 + cellRootCount b 5 + cellRootCount c 5 +
      cellRootCount d 5 + cellRootCount e 5 + cellRootCount f 5 := by
  rcases hrows with ⟨h0, h1⟩ | ⟨h0, h1⟩
  · have ha := cellRootCount_cover_five a
    have hb := cellRootCount_cover_five b
    have hc := cellRootCount_cover_five c
    have hd := cellRootCount_cover_five d
    have he := cellRootCount_cover_five e
    have hf := cellRootCount_cover_five f
    have hrow0 : 1 ≤ cellRootCount a 5 + cellRootCount b 5 + cellRootCount c 5 := by omega
    have hrow1 : 4 ≤ cellRootCount d 5 + cellRootCount e 5 + cellRootCount f 5 := by omega
    omega
  · have ha := cellRootCount_cover_five a
    have hb := cellRootCount_cover_five b
    have hc := cellRootCount_cover_five c
    have hd := cellRootCount_cover_five d
    have he := cellRootCount_cover_five e
    have hf := cellRootCount_cover_five f
    have hrow0 : 4 ≤ cellRootCount a 5 + cellRootCount b 5 + cellRootCount c 5 := by omega
    have hrow1 : 1 ≤ cellRootCount d 5 + cellRootCount e 5 + cellRootCount f 5 := by omega
    omega

/-- With maximum root multiplicity six, the row margins force 4 roots. -/
theorem joint_fibre_roots_at_least_four
    (a b c d e f : ℕ) (hrows : JointRows a b c d e f) :
    4 ≤ cellRootCount a 6 + cellRootCount b 6 + cellRootCount c 6 +
      cellRootCount d 6 + cellRootCount e 6 + cellRootCount f 6 := by
  rcases hrows with ⟨h0, h1⟩ | ⟨h0, h1⟩
  · have ha := cellRootCount_cover_six a
    have hb := cellRootCount_cover_six b
    have hc := cellRootCount_cover_six c
    have hd := cellRootCount_cover_six d
    have he := cellRootCount_cover_six e
    have hf := cellRootCount_cover_six f
    have hrow0 : 1 ≤ cellRootCount a 6 + cellRootCount b 6 + cellRootCount c 6 := by omega
    have hrow1 : 3 ≤ cellRootCount d 6 + cellRootCount e 6 + cellRootCount f 6 := by omega
    omega
  · have ha := cellRootCount_cover_six a
    have hb := cellRootCount_cover_six b
    have hc := cellRootCount_cover_six c
    have hd := cellRootCount_cover_six d
    have he := cellRootCount_cover_six e
    have hf := cellRootCount_cover_six f
    have hrow0 : 3 ≤ cellRootCount a 6 + cellRootCount b 6 + cellRootCount c 6 := by omega
    have hrow1 : 1 ≤ cellRootCount d 6 + cellRootCount e 6 + cellRootCount f 6 := by omega
    omega

/-! Sharpness witnesses for all five bounds. -/

example :
    cellRootCount 2 2 + cellRootCount 2 2 + cellRootCount 0 2 +
    cellRootCount 3 2 + cellRootCount 8 2 + cellRootCount 5 2 = 11 := by
  norm_num [cellRootCount]

example :
    cellRootCount 3 3 + cellRootCount 1 3 + cellRootCount 0 3 +
    cellRootCount 2 3 + cellRootCount 9 3 + cellRootCount 5 3 = 8 := by
  norm_num [cellRootCount]

example :
    cellRootCount 4 4 + cellRootCount 8 4 + cellRootCount 4 4 +
    cellRootCount 1 4 + cellRootCount 2 4 + cellRootCount 1 4 = 7 := by
  norm_num [cellRootCount]

example :
    cellRootCount 5 5 + cellRootCount 6 5 + cellRootCount 5 5 +
    cellRootCount 0 5 + cellRootCount 4 5 + cellRootCount 0 5 = 5 := by
  norm_num [cellRootCount]

example :
    cellRootCount 6 6 + cellRootCount 5 6 + cellRootCount 5 6 +
    cellRootCount 4 6 + cellRootCount 0 6 + cellRootCount 0 6 = 4 := by
  norm_num [cellRootCount]

#print axioms joint_fibre_roots_at_least_eleven
#print axioms joint_fibre_roots_at_least_eight
#print axioms joint_fibre_roots_at_least_seven
#print axioms joint_fibre_roots_at_least_five
#print axioms joint_fibre_roots_at_least_four

end CasasAlvero
