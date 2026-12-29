import Mathlib

/-!
# All-anchor witness-radius recurrence

This file formalizes the valuation-theoretic recurrence behind the
all-anchor Casas--Alvero witness-diameter argument.  The polynomial-to-
recurrence translation is recorded in all_anchor_witness_diameter.md.

No additional axioms, `sorry`, or trusted native computation are used.
-/

namespace CasasAlvero.AllAnchorWitnessDiameter

variable {K : Type*} [Field K]

/-- An abstract non-Archimedean absolute value.  The natural-cast bound is
exactly the fact that every integer binomial coefficient is integral. -/
structure UltrametricAbs (K : Type*) [Field K] where
  value : K → ℝ
  value_zero : value 0 = 0
  value_one : value 1 = 1
  value_nonneg : ∀ x, 0 ≤ value x
  value_neg : ∀ x, value (-x) = value x
  value_mul : ∀ x y, value (x * y) = value x * value y
  value_add_le_max : ∀ x y, value (x + y) ≤ max (value x) (value y)
  value_natCast_le_one : ∀ m : ℕ, value (m : K) ≤ 1

theorem value_pow (v : UltrametricAbs K) (x : K) (m : ℕ) :
    v.value (x ^ m) = v.value x ^ m := by
  induction m with
  | zero =>
      simp [v.value_one]
  | succ m ih =>
      rw [pow_succ, v.value_mul, ih]

theorem value_sum_le_bound (v : UltrametricAbs K) {ι : Type*}
    (s : Finset ι) (f : ι → K) (B : ℝ) (hB : 0 ≤ B)
    (hf : ∀ i ∈ s, v.value (f i) ≤ B) :
    v.value (∑ i ∈ s, f i) ≤ B := by
  classical
  induction s using Finset.induction_on with
  | empty =>
      simpa [v.value_zero] using hB
  | @insert a s ha ih =>
      rw [Finset.sum_insert ha]
      exact (v.value_add_le_max _ _).trans
        (max_le (hf a (Finset.mem_insert_self a s))
          (ih hB (by
            intro i hi
            exact hf i (Finset.mem_insert_of_mem hi))))

/-- If every Hasse-derivative witness lies in the closed D-ball around the
chosen root (the root is the origin in these Taylor coordinates), then all
Taylor coefficients have the sharp non-Archimedean bounds D^(n-k).

The recurrence is the translated Hasse-derivative identity
  c_k = - sum_{j>k} (j choose k) c_j d_k^(j-k).
-/
theorem coefficient_bound
    (v : UltrametricAbs K) (n : ℕ) (D : ℝ) (hD : 0 < D)
    (c : ℕ → K) (hlead : c n = 1)
    (hrec : ∀ k, 1 ≤ k → k < n →
      ∃ d : K, v.value d ≤ D ∧
        c k = - ∑ j ∈ Finset.Icc (k + 1) n,
          (Nat.choose j k : K) * c j * d ^ (j - k)) :
    ∀ k, 1 ≤ k → k ≤ n → v.value (c k) ≤ D ^ (n - k) := by
  have hmain : ∀ d, ∀ k, n - k = d → 1 ≤ k → k ≤ n →
      v.value (c k) ≤ D ^ d := by
    intro d
    induction d using Nat.strong_induction_on with
    | h d ih =>
        intro k hdk hk1 hkn
        by_cases hkeq : k = n
        · subst k
          have hd0 : d = 0 := by omega
          subst d
          rw [hlead, v.value_one]
          simp
        · have hklt : k < n := by omega
          obtain ⟨w, hw, hrec_k⟩ := hrec k hk1 hklt
          have hterm :
              ∀ j, j ∈ Finset.Icc (k + 1) n →
                v.value ((Nat.choose j k : K) * c j * w ^ (j-k))
                  ≤ D ^ (n-k) := by
            intro j hj
            have hj' := Finset.mem_Icc.mp hj
            have hkj : k < j := by omega
            have hnj : n - j < d := by omega
            have hcj : v.value (c j) ≤ D ^ (n-j) := by
              exact ih (n-j) hnj j rfl (by omega) hj'.2
            have hbin : v.value (Nat.choose j k : K) ≤ 1 :=
              v.value_natCast_le_one (Nat.choose j k)
            have hpoww : v.value (w ^ (j-k)) ≤ D ^ (j-k) := by
              rw [value_pow]
              exact pow_le_pow_left₀ (v.value_nonneg w) hw _
            calc
              v.value ((Nat.choose j k : K) * c j * w ^ (j-k))
                  = (v.value (Nat.choose j k : K) * v.value (c j)) *
                      v.value (w ^ (j-k)) := by
                        rw [v.value_mul, v.value_mul]
              _ ≤ (1 * D ^ (n-j)) * D ^ (j-k) := by
                    gcongr
              _ = D ^ (n-j) * D ^ (j-k) := by ring
              _ = D ^ (n-k) := by
                    rw [← pow_add]
                    congr 1
                    omega
          have hsum :
              v.value (∑ j ∈ Finset.Icc (k + 1) n,
                (Nat.choose j k : K) * c j * w ^ (j-k))
                ≤ D ^ (n-k) := by
            apply value_sum_le_bound v
            · exact pow_nonneg (le_of_lt hD) _
            · intro j hj
              exact hterm j hj
          calc
            v.value (c k) = v.value
                (- ∑ j ∈ Finset.Icc (k + 1) n,
                  (Nat.choose j k : K) * c j * w ^ (j-k)) := by
                    rw [hrec_k]
            _ = v.value
                (∑ j ∈ Finset.Icc (k + 1) n,
                  (Nat.choose j k : K) * c j * w ^ (j-k)) := by
                    exact v.value_neg _
            _ ≤ D ^ (n-k) := hsum
  intro k hk1 hkn
  exact hmain (n-k) k rfl hk1 hkn

/-- A polynomial in Taylor coordinates cannot have a root farther from the
anchor than the selected complete witness set, in a non-Archimedean norm. -/
theorem no_root_outside_witness_radius
    (v : UltrametricAbs K) (n : ℕ) (hn : 2 ≤ n)
    (D : ℝ) (hD : 0 < D) (c : ℕ → K) (z : K)
    (hcoeff : ∀ k, 1 ≤ k → k ≤ n →
      v.value (c k) ≤ D ^ (n-k))
    (hroot : z ^ n + ∑ k ∈ Finset.Icc 1 (n-1), c k * z ^ k = 0)
    (hz : D < v.value z) : False := by
  let r := v.value z
  have hr : 0 < r := lt_trans hD hz
  have hterm : ∀ k, k ∈ Finset.Icc 1 (n-1) →
      v.value (c k * z ^ k) ≤ D * r ^ (n-1) := by
    intro k hk
    have hk' := Finset.mem_Icc.mp hk
    have hk1 : 1 ≤ k := hk'.1
    have hkn : k ≤ n := by omega
    have hexp : n-k = (n-k-1)+1 := by omega
    have hpow : D ^ (n-k-1) ≤ r ^ (n-k-1) :=
      pow_le_pow_left₀ (le_of_lt hD) (le_of_lt hz) _
    have hpowD : D ^ (n-k) ≤ D * r ^ (n-k-1) := by
      rw [hexp, pow_succ]
      calc
        D ^ (n-k-1) * D ≤ r ^ (n-k-1) * D :=
          mul_le_mul_of_nonneg_right hpow (le_of_lt hD)
        _ = D * r ^ (n-k-1) := by ring
    calc
      v.value (c k * z ^ k)
          = v.value (c k) * r ^ k := by
              rw [v.value_mul, value_pow]
              rfl
      _ ≤ D ^ (n-k) * r ^ k :=
        mul_le_mul_of_nonneg_right (hcoeff k hk1 hkn)
          (pow_nonneg (v.value_nonneg z) _)
      _ ≤ (D * r ^ (n-k-1)) * r ^ k :=
        mul_le_mul_of_nonneg_right hpowD
          (pow_nonneg (v.value_nonneg z) _)
      _ = D * (r ^ (n-k-1) * r ^ k) := by ring
      _ = D * r ^ ((n-k-1) + k) := by rw [← pow_add]
      _ = D * r ^ (n-1) := by congr 1 <;> omega
  have hsum : v.value (∑ k ∈ Finset.Icc 1 (n-1), c k * z ^ k)
      ≤ D * r ^ (n-1) := by
    apply value_sum_le_bound v
    · exact mul_nonneg (le_of_lt hD) (pow_nonneg (v.value_nonneg z) _)
    · intro k hk
      exact hterm k hk
  have hEq : z ^ n = - (∑ k ∈ Finset.Icc 1 (n-1), c k * z ^ k) := by
    linear_combination hroot
  have hle : r ^ n ≤ D * r ^ (n-1) := by
    calc
      r ^ n = v.value (z ^ n) := by
        simp [r, value_pow]
      _ = v.value (-(∑ k ∈ Finset.Icc 1 (n-1), c k * z ^ k)) := by
        rw [hEq]
      _ = v.value (∑ k ∈ Finset.Icc 1 (n-1), c k * z ^ k) :=
        v.value_neg _
      _ ≤ D * r ^ (n-1) := hsum
  have hstrict : D * r ^ (n-1) < r ^ n := by
    calc
      D * r ^ (n-1) < r * r ^ (n-1) :=
        mul_lt_mul_of_pos_right hz (pow_pos hr _)
      _ = r ^ (n - 1 + 1) := by
        rw [pow_succ]
        ring
      _ = r ^ n := by congr 1 <;> omega
  exact (not_lt_of_ge hle hstrict)

/-! The formal core depends only on the stated valuation laws. -/
#print axioms value_pow
#print axioms value_sum_le_bound
#print axioms coefficient_bound
#print axioms no_root_outside_witness_radius

end CasasAlvero.AllAnchorWitnessDiameter
