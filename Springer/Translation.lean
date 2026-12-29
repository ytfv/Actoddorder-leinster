import Mathlib

/-!
# Kourovka 19.79 — the unipotent case from the two-generator translation theorem

This file is independent of `Springer/Quotient.lean`. It repeats the few
elementary definitions and lemmas it needs, copied verbatim from there.

`SmallTranslation` states, for every rational `q` with `0 < |q| < 1`, that the
shears `U 1` and `L q` generate the translation by the reciprocal of the
denominator of `q`. It is a consequence of Theorem 1.1 of Z. Wang,
*Arithmeticity of rational two-parabolic groups* (Hexagon preprint
2612.02352v1, December 2026). That theorem identifies the generated group with
the subgroup of `SL₂(ℤ[1/q.den])` fixing the first basis vector modulo the
numerator. The preprint has not been peer reviewed. Here it is an explicit
hypothesis and is not proved.

`top_of_shear` shows that a subgroup of `SL₂(ℚ)` containing `U 1` is all of
`SL₂(ℚ)`, given lower left entries that are nonzero and arbitrarily small, and
lower left entries whose denominators are divisible by any prescribed prime
power. These are the real and `p`-adic density properties of the rational image
in the research note, read in a basis where a nonidentity unipotent is `U 1`.
Only the two-generator theorem is used, not the classification of dense
subgroups in the same preprint.

`commute_of_common_line` records a structural fact about a hypothetical
counterexample: in a subgroup without nonidentity unipotents, two elements
fixing a common line commute.
-/

namespace SpringerTranslation
open Matrix

abbrev S := Matrix.SpecialLinearGroup (Fin 2) ℚ

def U (x : ℚ) : S := ⟨!![1, x; 0, 1], by simp [Matrix.det_fin_two]⟩

def L (x : ℚ) : S := ⟨!![1, 0; x, 1], by simp [Matrix.det_fin_two]⟩

lemma determinant (g : S) :
    g 0 0 * g 1 1 - g 0 1 * g 1 0 = 1 := by
  simpa only [Matrix.det_fin_two] using g.property

lemma same_three (g h : S)
    (ha : g 0 0 = h 0 0) (hc : g 1 0 = h 1 0) (hd : g 1 1 = h 1 1)
    (hne : h 1 0 ≠ 0) : g = h := by
  have e := determinant g
  rw [ha, hc, hd] at e
  have hb : g 0 1 = h 0 1 := by
    apply mul_right_cancel₀ hne
    linarith [determinant h]
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j
  · exact ha
  · exact hb
  · exact hc
  · exact hd

lemma coord (a b : S) (i j : Fin 2) :
    (a * b) i j = a i 0 * b 0 j + a i 1 * b 1 j := by
  change ((a.val * b.val) i j) = _
  simp only [Matrix.mul_apply, Fin.sum_univ_two]

lemma sandwich (g : S) (s t : ℚ) :
    (U s * g * U t) 0 0 = g 0 0 + s * g 1 0 ∧
    (U s * g * U t) 1 0 = g 1 0 ∧
    (U s * g * U t) 1 1 = g 1 1 + g 1 0 * t := by
  simp only [coord]
  simp [U, add_comm]

lemma bridge (g : S) (t : ℚ) :
    (g * U t * g) 1 0 =
      g 1 0 * g 0 0 + (g 1 0 * t + g 1 1) * g 1 0 := by
  simp only [coord]
  simp [U]

/-- A nonzero lower-left entry can be prescribed with just two copies of g.
    Left and right translations then prescribe both diagonal entries. -/
theorem open_cell (H : Subgroup S) (hU : ∀ x : ℚ, U x ∈ H)
    (g : S) (hg : g ∈ H) (hc : g 1 0 ≠ 0) (x : S) (hx : x 1 0 ≠ 0) :
    x ∈ H := by
  let t := (x 1 0 - g 1 0 * g 0 0 - g 1 1 * g 1 0) / (g 1 0)^2
  let b := g * U t * g
  have hb : b ∈ H := H.mul_mem (H.mul_mem hg (hU t)) hg
  have he : b 1 0 = x 1 0 := by
    dsimp only [b]
    rw [bridge]
    dsimp only [t]
    field_simp
    ring
  let s := (x 0 0 - b 0 0) / x 1 0
  let r := (x 1 1 - b 1 1) / x 1 0
  obtain ⟨ha, hc', hd⟩ := sandwich b s r
  have h : U s * b * U r = x := by
    apply same_three _ _ _ _ _ hx
    · rw [ha, he]
      dsimp only [s]
      field_simp
      ring
    · exact hc'.trans he
    · rw [hd, he]
      dsimp only [r]
      field_simp
      ring
  rw [← h]
  exact H.mul_mem (H.mul_mem (hU s) hb) (hU r)

theorem generate (H : Subgroup S) (hU : ∀ x : ℚ, U x ∈ H)
    (g : S) (hg : g ∈ H) (hc : g 1 0 ≠ 0) : H = ⊤ := by
  apply top_unique
  intro x _
  by_cases h : x 1 0 = 0
  · have ha : x 0 0 ≠ 0 := by
      intro hz
      have hdet := determinant x
      simp [h, hz] at hdet
    have hcx : (g * x) 1 0 ≠ 0 := by
      simp [Matrix.SpecialLinearGroup.coe_mul, Matrix.mul_apply,
        Fin.sum_univ_two, h, hc, ha]
    have hmem := H.mul_mem (H.inv_mem hg) (open_cell H hU g hg hc (g * x) hcx)
    simpa only [inv_mul_cancel_left] using hmem
  · exact open_cell H hU g hg hc x h

lemma U_add (x y : ℚ) : U (x + y) = U x * U y := by
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j <;> simp only [Matrix.SpecialLinearGroup.coe_mul,
    Matrix.mul_apply, Fin.sum_univ_two] <;> simp [U, add_comm]

lemma U_zero : U 0 = 1 := by
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j <;> simp [U]

lemma U_nat (x : ℚ) (n : ℕ) : (U x) ^ n = U (n * x) := by
  induction n with
  | zero => simp [U_zero]
  | succ n ih => rw [pow_succ, ih, ← U_add, Nat.cast_succ, add_mul, one_mul]

lemma U_int_mem {H : Subgroup S} {x : ℚ} (hx : U x ∈ H) (m : ℤ) :
    U (m * x) ∈ H := by
  have aux (n : ℕ) : U (n * x) ∈ H := by rw [← U_nat]; exact H.pow_mem hx n
  cases m with
  | ofNat n => simpa using aux n
  | negSucc n =>
    have he (y : ℚ) : U (-y) = (U y)⁻¹ := by
      apply eq_inv_of_mul_eq_one_left
      rw [← U_add, neg_add_cancel, U_zero]
    have hn : (↑(Int.negSucc n) : ℚ) * x = -((↑(n + 1 : ℕ) : ℚ) * x) := by
      simp
      ring
    rw [hn, he]
    exact H.inv_mem (aux (n + 1))
/-! ## Entries, and a conjugation outside `SL₂(ℚ)` -/

lemma ext4 {g h : S} (h00 : g 0 0 = h 0 0) (h01 : g 0 1 = h 0 1)
    (h10 : g 1 0 = h 1 0) (h11 : g 1 1 = h 1 1) : g = h := by
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j
  · exact h00
  · exact h01
  · exact h10
  · exact h11

lemma U00 (x : ℚ) : (U x) 0 0 = 1 := by simp [U]
lemma U01 (x : ℚ) : (U x) 0 1 = x := by simp [U]
lemma U10 (x : ℚ) : (U x) 1 0 = 0 := by simp [U]
lemma U11 (x : ℚ) : (U x) 1 1 = 1 := by simp [U]
lemma L00 (x : ℚ) : (L x) 0 0 = 1 := by simp [L]
lemma L01 (x : ℚ) : (L x) 0 1 = 0 := by simp [L]
lemma L10 (x : ℚ) : (L x) 1 0 = x := by simp [L]
lemma L11 (x : ℚ) : (L x) 1 1 = 1 := by simp [L]

/-- Conjugating `U b` by `g` gives a lower shear conjugated by a translation. -/
lemma conj_shape (g : S) (b x : ℚ) (hx : x * g 1 0 = g 0 0) :
    U x * L (-(b * g 1 0 ^ 2)) * U (-x) * g = g * U b := by
  have hd := determinant g
  apply ext4 <;> simp only [coord, U00, U01, U10, U11, L00, L01, L10, L11]
  · linear_combination (x * b * g 1 0 ^ 2) * hx
  · linear_combination (b * ((x * g 1 0 + g 0 0) * g 1 1 - g 1 0 * g 0 1)) * hx +
      (b * g 0 0) * hd
  · linear_combination (b * g 1 0 ^ 2) * hx
  · linear_combination (b * g 1 0 * g 1 1) * hx + (b * g 1 0) * hd

/-- Conjugation by `diag(a, 1)`. It preserves `SL₂(ℚ)` although `diag(a, 1)`
    does not lie in it. -/
def scaleFun (a : ℚ) (ha : a ≠ 0) (g : S) : S :=
  ⟨!![g 0 0, a * g 0 1; a⁻¹ * g 1 0, g 1 1], by
    have hd := determinant g
    have hi : a * a⁻¹ = 1 := mul_inv_cancel₀ ha
    rw [Matrix.det_fin_two_of]
    linear_combination hd - (g 0 1 * g 1 0) * hi⟩

lemma scale00 (a : ℚ) (ha : a ≠ 0) (g : S) : (scaleFun a ha g) 0 0 = g 0 0 := by
  simp [scaleFun]
lemma scale01 (a : ℚ) (ha : a ≠ 0) (g : S) : (scaleFun a ha g) 0 1 = a * g 0 1 := by
  simp [scaleFun]
lemma scale10 (a : ℚ) (ha : a ≠ 0) (g : S) : (scaleFun a ha g) 1 0 = a⁻¹ * g 1 0 := by
  simp [scaleFun]
lemma scale11 (a : ℚ) (ha : a ≠ 0) (g : S) : (scaleFun a ha g) 1 1 = g 1 1 := by
  simp [scaleFun]

def scale (a : ℚ) (ha : a ≠ 0) : S →* S where
  toFun := scaleFun a ha
  map_one' := by
    apply ext4 <;> simp [scale00, scale01, scale10, scale11, Matrix.one_apply]
  map_mul' := by
    intro g h
    have hi : a * a⁻¹ = 1 := mul_inv_cancel₀ ha
    apply ext4 <;> simp only [coord, scale00, scale01, scale10, scale11]
    · linear_combination (-(g 0 1 * h 1 0)) * hi
    · ring
    · ring
    · linear_combination (-(g 1 0 * h 0 1)) * hi

lemma scale_apply (a : ℚ) (ha : a ≠ 0) (g : S) : scale a ha g = scaleFun a ha g := rfl

lemma scale_U (a : ℚ) (ha : a ≠ 0) (y : ℚ) : scale a ha (U y) = U (a * y) := by
  rw [scale_apply]
  apply ext4 <;> simp only [scale00, scale01, scale10, scale11, U00, U01, U10, U11] <;> ring

lemma scale_L (a : ℚ) (ha : a ≠ 0) (y : ℚ) : scale a ha (L y) = L (a⁻¹ * y) := by
  rw [scale_apply]
  apply ext4 <;> simp only [scale00, scale01, scale10, scale11, L00, L01, L10, L11] <;> ring

/-! ## Transfer of translations from a two-shear group -/

/-- If `U a`, `U b` and `g` lie in `H`, then each translation in the group generated
    by `U 1` and `L (-(a * b * c ^ 2))`, where `c = g 1 0 ≠ 0`, gives a translation
    in `H` after multiplication of its parameter by `a`. -/
theorem transfer (H : Subgroup S) {a b z : ℚ} (ha : a ≠ 0)
    (hUa : U a ∈ H) (hUb : U b ∈ H) {g : S} (hg : g ∈ H) (hc : g 1 0 ≠ 0)
    (hz : U z ∈ Subgroup.closure ({U 1, L (-(a * b * g 1 0 ^ 2))} : Set S)) :
    U (a * z) ∈ H := by
  obtain ⟨x, hx⟩ : ∃ x : ℚ, x * g 1 0 = g 0 0 := ⟨g 0 0 / g 1 0, by field_simp⟩
  have hUx : (U x)⁻¹ = U (-x) :=
    inv_eq_of_mul_eq_one_right (by rw [← U_add, add_neg_cancel, U_zero])
  have hB : U x * L (-(b * g 1 0 ^ 2)) * U (-x) ∈ H := by
    have e : U x * L (-(b * g 1 0 ^ 2)) * U (-x) = g * U b * g⁻¹ := by
      rw [← conj_shape g b x hx, mul_inv_cancel_right]
    rw [e]
    exact H.mul_mem (H.mul_mem hg hUb) (H.inv_mem hg)
  let K : Subgroup S := H.comap (MulAut.conj (U x)).toMonoidHom
  have memK (w : S) (hw : U x * w * U (-x) ∈ H) : w ∈ K := by
    show U x * w * (U x)⁻¹ ∈ H
    rw [hUx]
    exact hw
  have hsub : ({U 1, L (-(a * b * g 1 0 ^ 2))} : Set S) ⊆ K.comap (scale a ha) := by
    intro w hw
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hw
    rcases hw with rfl | rfl
    · show scale a ha (U 1) ∈ K
      rw [scale_U, mul_one]
      apply memK
      rw [← U_add, ← U_add]
      have e : x + a + -x = a := by ring
      rw [e]
      exact hUa
    · show scale a ha (L (-(a * b * g 1 0 ^ 2))) ∈ K
      rw [scale_L]
      have e : a⁻¹ * -(a * b * g 1 0 ^ 2) = -(b * g 1 0 ^ 2) := by
        have hi : a⁻¹ * a = 1 := inv_mul_cancel₀ ha
        linear_combination (-(b * g 1 0 ^ 2)) * hi
      rw [e]
      exact memK _ hB
  have hzK : scale a ha (U z) ∈ K := (Subgroup.closure_le _).mpr hsub hz
  rw [scale_U] at hzK
  have h : U x * U (a * z) * (U x)⁻¹ ∈ H := hzK
  rw [hUx, ← U_add, ← U_add] at h
  have e : x + a * z + -x = a * z := by ring
  rwa [e] at h

/-! ## The arithmetic input and the main reduction -/

/-- A consequence of Wang's Theorem 1.1, assumed and not proved here. -/
def SmallTranslation : Prop :=
  ∀ q : ℚ, q ≠ 0 → |q| < 1 →
    U ((q.den : ℚ)⁻¹) ∈ Subgroup.closure ({U 1, L q} : Set S)

lemma inv_den_le_abs (q : ℚ) (hq : q ≠ 0) : (q.den : ℚ)⁻¹ ≤ |q| := by
  have hn : q.num ≠ 0 := Rat.num_ne_zero.mpr hq
  have h1 : (1 : ℚ) ≤ |(q.num : ℚ)| := by
    have h : (1 : ℤ) ≤ |q.num| := Int.one_le_abs hn
    exact_mod_cast h
  have hd : (0 : ℚ) < q.den := by exact_mod_cast q.den_pos
  have e : |q| = |(q.num : ℚ)| * (q.den : ℚ)⁻¹ := by
    conv_lhs => rw [← Rat.num_div_den q]
    rw [abs_div, abs_of_pos hd, div_eq_mul_inv]
  rw [e]
  have hi : (0 : ℚ) ≤ (q.den : ℚ)⁻¹ := inv_nonneg.mpr hd.le
  nlinarith

lemma den_mul_int_dvd (m : ℤ) (x : ℚ) : ((m : ℚ) * x).den ∣ x.den := by
  simpa using Rat.mul_den_dvd (m : ℚ) x

/-- Granting `SmallTranslation`, a subgroup containing `U 1` with small nonzero lower
    left entries and lower left entries divisible by every prime power is
    all of `SL₂(ℚ)`. -/
theorem top_of_shear (W : SmallTranslation) (H : Subgroup S) (hU : U 1 ∈ H)
    (small : ∀ ε : ℚ, 0 < ε → ∃ g ∈ H, g 1 0 ≠ 0 ∧ |g 1 0| < ε)
    (deep : ∀ p k : ℕ, p.Prime → ∃ g ∈ H, g 1 0 ≠ 0 ∧ p ^ k ∣ (g 1 0).den) :
    H = ⊤ := by
  have hpow : ∀ p k : ℕ, p.Prime → U (((p ^ k : ℕ) : ℚ)⁻¹) ∈ H := by
    intro p k hp
    obtain ⟨g₁, hg₁, hc₁, hdvd⟩ := deep p k hp
    have hpos : (0 : ℚ) < |g₁ 1 0| + 1 := by positivity
    obtain ⟨ε, hε_def⟩ : ∃ ε : ℚ, ε = (|g₁ 1 0| + 1)⁻¹ := ⟨_, rfl⟩
    have hε : 0 < ε := by rw [hε_def]; exact inv_pos.mpr hpos
    have hεc : ε * (|g₁ 1 0| + 1) = 1 := by rw [hε_def]; exact inv_mul_cancel₀ hpos.ne'
    have hε1 : ε ≤ 1 := by nlinarith [abs_nonneg (g₁ 1 0)]
    have hεlt : ε * |g₁ 1 0| < 1 := by nlinarith
    obtain ⟨g₀, hg₀, hc₀, hsmall⟩ := small ε hε
    -- a first nonintegral translation, from a small lower left entry
    have hq₀ : -(1 * 1 * g₀ 1 0 ^ 2) ≠ 0 :=
      neg_ne_zero.mpr (mul_ne_zero (mul_ne_zero one_ne_zero one_ne_zero) (pow_ne_zero 2 hc₀))
    have habs₀ : |-(1 * 1 * g₀ 1 0 ^ 2)| = |g₀ 1 0| ^ 2 := by simp
    have hsq₀ : |g₀ 1 0| ^ 2 ≤ |g₀ 1 0| := by nlinarith [abs_nonneg (g₀ 1 0)]
    have hlt₀ : |-(1 * 1 * g₀ 1 0 ^ 2)| < 1 := by rw [habs₀]; linarith
    have hW₀ := W _ hq₀ hlt₀
    obtain ⟨t, ht⟩ : ∃ t : ℕ, t = (-(1 * 1 * g₀ 1 0 ^ 2)).den := ⟨_, rfl⟩
    rw [← ht] at hW₀
    have hr₀ := transfer H one_ne_zero hU hU hg₀ hc₀ hW₀
    rw [one_mul] at hr₀
    obtain ⟨r, hr_def⟩ : ∃ r : ℚ, r = (t : ℚ)⁻¹ := ⟨_, rfl⟩
    rw [← hr_def] at hr₀
    have ht0 : (t : ℚ) ≠ 0 := by rw [ht]; exact_mod_cast (Rat.den_ne_zero _)
    have htr : (t : ℚ) * r = 1 := by rw [hr_def]; exact mul_inv_cancel₀ ht0
    have hr0 : r ≠ 0 := by rw [hr_def]; exact inv_ne_zero ht0
    have hrnn : 0 ≤ r := by rw [hr_def]; positivity
    have hrle : r ≤ |-(1 * 1 * g₀ 1 0 ^ 2)| := by
      rw [hr_def, ht]; exact inv_den_le_abs _ hq₀
    have hrε : r < ε := by linarith
    have hrc : r * |g₁ 1 0| < 1 := by
      have := mul_le_mul_of_nonneg_right hrε.le (abs_nonneg (g₁ 1 0))
      linarith
    -- a second translation, whose denominator is divisible by p ^ k
    have hq₁ : -(r * r * g₁ 1 0 ^ 2) ≠ 0 :=
      neg_ne_zero.mpr (mul_ne_zero (mul_ne_zero hr0 hr0) (pow_ne_zero 2 hc₁))
    have hlt₁ : |-(r * r * g₁ 1 0 ^ 2)| < 1 := by
      have hnp : -(r * r * g₁ 1 0 ^ 2) ≤ 0 := by
        have := mul_nonneg (mul_nonneg hrnn hrnn) (sq_nonneg (g₁ 1 0))
        linarith
      rw [abs_of_nonpos hnp, neg_neg, ← sq_abs (g₁ 1 0)]
      nlinarith [mul_nonneg hrnn (abs_nonneg (g₁ 1 0))]
    have hfin := transfer H hr0 hr₀ hr₀ hg₁ hc₁ (W _ hq₁ hlt₁)
    have hsq : g₁ 1 0 ^ 2 = ((-((t : ℤ) ^ 2) : ℤ) : ℚ) * -(r * r * g₁ 1 0 ^ 2) := by
      push_cast
      linear_combination (-(g₁ 1 0 ^ 2) * ((t : ℚ) * r + 1)) * htr
    have hd1 := den_mul_int_dvd (-((t : ℤ) ^ 2)) (-(r * r * g₁ 1 0 ^ 2))
    rw [← hsq, Rat.den_pow] at hd1
    have hpk : p ^ k ∣ (-(r * r * g₁ 1 0 ^ 2)).den :=
      dvd_trans hdvd (dvd_trans (dvd_pow_self _ two_ne_zero) hd1)
    obtain ⟨m, hm⟩ := hpk
    have hm0 : (m : ℚ) ≠ 0 := by
      have hne := (-(r * r * g₁ 1 0 ^ 2)).den_ne_zero
      rw [hm] at hne
      exact_mod_cast right_ne_zero_of_mul hne
    have hp0 : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne_zero
    have key : ((t * m : ℕ) : ℚ) * (r * ((-(r * r * g₁ 1 0 ^ 2)).den : ℚ)⁻¹) =
        ((p ^ k : ℕ) : ℚ)⁻¹ := by
      rw [hm, hr_def]
      push_cast
      field_simp
    have hmem := H.pow_mem hfin (t * m)
    rwa [U_nat, key] at hmem
  -- every reciprocal, by coprime factorization
  have hinv : ∀ n : ℕ, U ((n : ℚ)⁻¹) ∈ H := by
    intro n
    refine @Nat.recOnPrimeCoprime (fun n => U ((n : ℚ)⁻¹) ∈ H) ?_ ?_ ?_ n
    · simpa [U_zero] using H.one_mem
    · intro p k hp
      exact hpow p k hp
    · intro a b ha1 hb1 hab ha hb
      have e := Nat.gcd_eq_gcd_ab a b
      rw [Nat.Coprime.gcd_eq_one hab] at e
      have eq : (1 : ℚ) = (a : ℚ) * (Nat.gcdA a b : ℚ) + (b : ℚ) * (Nat.gcdB a b : ℚ) := by
        exact_mod_cast e
      have ha0 : (a : ℚ) ≠ 0 := by exact_mod_cast (show a ≠ 0 by omega)
      have hb0 : (b : ℚ) ≠ 0 := by exact_mod_cast (show b ≠ 0 by omega)
      have ha' : (a : ℚ) * (a : ℚ)⁻¹ = 1 := mul_inv_cancel₀ ha0
      have hb' : (b : ℚ) * (b : ℚ)⁻¹ = 1 := mul_inv_cancel₀ hb0
      have hx : ((a * b : ℕ) : ℚ)⁻¹ =
          (Nat.gcdA a b : ℚ) * (b : ℚ)⁻¹ + (Nat.gcdB a b : ℚ) * (a : ℚ)⁻¹ := by
        push_cast
        rw [mul_inv]
        linear_combination ((a : ℚ)⁻¹ * (b : ℚ)⁻¹) * eq +
          ((Nat.gcdA a b : ℚ) * (b : ℚ)⁻¹) * ha' + ((Nat.gcdB a b : ℚ) * (a : ℚ)⁻¹) * hb'
      rw [hx, U_add]
      exact H.mul_mem (U_int_mem hb _) (U_int_mem ha _)
  -- all translations, then elementary generation
  have hall : ∀ x : ℚ, U x ∈ H := by
    intro x
    have h := U_int_mem (hinv x.den) x.num
    rwa [← div_eq_mul_inv, Rat.num_div_den] at h
  obtain ⟨g, hg, hc, _⟩ := small 1 one_pos
  exact generate H hall g hg hc

#print axioms top_of_shear

/-- The same statement for a homomorphism, as in the quotient question. -/
theorem quotient_of_shear {G : Type*} [Group G] (W : SmallTranslation) (φ : G →* S)
    (hU : U 1 ∈ φ.range)
    (small : ∀ ε : ℚ, 0 < ε → ∃ g : G, φ g 1 0 ≠ 0 ∧ |φ g 1 0| < ε)
    (deep : ∀ p k : ℕ, p.Prime → ∃ g : G, φ g 1 0 ≠ 0 ∧ p ^ k ∣ (φ g 1 0).den) :
    Nonempty (G ⧸ φ.ker ≃* S) := by
  have ht : φ.range = ⊤ := top_of_shear W φ.range hU
    (fun ε hε => by
      obtain ⟨g, h1, h2⟩ := small ε hε
      exact ⟨φ g, ⟨g, rfl⟩, h1, h2⟩)
    (fun p k hp => by
      obtain ⟨g, h1, h2⟩ := deep p k hp
      exact ⟨φ g, ⟨g, rfl⟩, h1, h2⟩)
  exact ⟨QuotientGroup.quotientKerEquivOfSurjective φ (MonoidHom.range_eq_top.mp ht)⟩

#print axioms quotient_of_shear

/-! ## Point stabilizers in a unipotent-free subgroup -/

lemma inv_entries (g : S) :
    g⁻¹ 0 0 = g 1 1 ∧ g⁻¹ 0 1 = -g 0 1 ∧ g⁻¹ 1 0 = -g 1 0 ∧ g⁻¹ 1 1 = g 0 0 := by
  simp [Matrix.SpecialLinearGroup.coe_inv, Matrix.adjugate_fin_two]

/-- Without nonidentity unipotents, two upper triangular elements commute. Hence
    every point stabilizer on the projective line is abelian. -/
theorem commute_of_common_line (H : Subgroup S)
    (hH : ∀ g ∈ H, g 0 0 + g 1 1 = 2 → g = 1)
    {a b : S} (ha : a ∈ H) (hb : b ∈ H) (ha0 : a 1 0 = 0) (hb0 : b 1 0 = 0) :
    a * b = b * a := by
  have hk : a * b * a⁻¹ * b⁻¹ ∈ H :=
    H.mul_mem (H.mul_mem (H.mul_mem ha hb) (H.inv_mem ha)) (H.inv_mem hb)
  have hda := determinant a
  have hdb := determinant b
  rw [ha0] at hda
  rw [hb0] at hdb
  obtain ⟨ia0, ia1, ia2, ia3⟩ := inv_entries a
  obtain ⟨ib0, ib1, ib2, ib3⟩ := inv_entries b
  have htr : (a * b * a⁻¹ * b⁻¹) 0 0 + (a * b * a⁻¹ * b⁻¹) 1 1 = 2 := by
    simp only [coord, ia0, ia1, ia2, ia3, ib0, ib1, ib2, ib3, ha0, hb0]
    linear_combination (2 * b 0 0 * b 1 1) * hda + 2 * hdb
  have h1 := hH _ hk htr
  rw [mul_inv_eq_one, mul_inv_eq_iff_eq_mul] at h1
  exact h1

#print axioms commute_of_common_line

end SpringerTranslation
