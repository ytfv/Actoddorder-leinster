import Mathlib

namespace OddLeinsterSearch

/-- Prime-pair search parameters from the proposed odd-order construction. -/
def p (t s : ℕ) : ℕ := 2^t - 1 + 2^(t+1-s)
def q (t s : ℕ) : ℕ := 2^s * p t s - 1

def candidates (B : ℕ) : List (ℕ × ℕ) :=
  ((List.range (B+1)).flatMap fun t =>
    (List.range (t+1)).map fun s => (t,s)).filter fun (t,s) =>
      1 ≤ s && s ≤ t && (p t s).Prime && (q t s).Prime

theorem candidates_sound {B t s : ℕ} (h : (t,s) ∈ candidates B) :
    1 ≤ s ∧ s ≤ t ∧ t ≤ B ∧ (p t s).Prime ∧ (q t s).Prime := by
  simp [candidates, List.mem_filter, List.mem_flatMap, List.mem_map,
    List.mem_range] at h
  omega

#eval candidates 12

end OddLeinsterSearch
