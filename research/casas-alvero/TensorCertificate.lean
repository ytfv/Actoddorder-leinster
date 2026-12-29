import Mathlib

open scoped BigOperators
namespace CasasAlvero.TensorCertificate

section ProductState
variable {ι α K : Type*} [Fintype ι] [Fintype α] [CommSemiring K]

noncomputable def tensorMatrix (M : ι → Matrix α α K) :
    Matrix (ι → α) (ι → α) K :=
  fun a b => ∏ i, M i (a i) (b i)

noncomputable def tensorVector (v : ι → α → K) : (ι → α) → K :=
  fun a => ∏ i, v i (a i)

theorem tensor_mulVec (M : ι → Matrix α α K) (v : ι → α → K) :
    (tensorMatrix M).mulVec (tensorVector v) =
      tensorVector (fun i => (M i).mulVec (v i)) := by
  classical
  funext a
  change (∑ b : ι → α, (∏ i, M i (a i) (b i)) * (∏ i, v i (b i))) =
    ∏ i, ∑ j : α, M i (a i) j * v i j
  rw [Fintype.prod_sum]
  apply Finset.sum_congr rfl
  intro b _
  rw [Finset.prod_mul_distrib]

theorem tensor_mul (M N : ι → Matrix α α K) :
    tensorMatrix M * tensorMatrix N = tensorMatrix (fun i => M i * N i) := by
  classical
  ext a b
  change (∑ z : ι → α, (∏ i, M i (a i) (z i)) * (∏ i, N i (z i) (b i))) =
    ∏ i, ∑ j : α, M i (a i) j * N i j (b i)
  rw [Fintype.prod_sum]
  apply Finset.sum_congr rfl
  intro z _
  rw [Finset.prod_mul_distrib]

theorem tensor_mulVec_common_scalar (M : ι → Matrix α α K)
    (v w : ι → α → K) (scl : K)
    (h : ∀ i, (M i).mulVec (v i) = scl • w i) :
    (tensorMatrix M).mulVec (tensorVector v) =
      scl ^ Fintype.card ι • tensorVector w := by
  rw [tensor_mulVec]
  funext a
  simp [tensorVector, h, Finset.prod_mul_distrib]
end ProductState

section Observation
variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

theorem span_observations_zero
    (S : Set (V →ₗ[K] K)) (x : V)
    (h : ∀ l ∈ S, l x = 0)
    (l : V →ₗ[K] K) (hl : l ∈ Submodule.span K S) : l x = 0 := by
  let ev : (V →ₗ[K] K) →ₗ[K] K :=
    { toFun := fun f => f x
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have hs : Submodule.span K S ≤ LinearMap.ker ev := by
    apply Submodule.span_le.mpr
    intro f hf
    exact h f hf
  exact hs hl
end Observation

section ZeroRun
variable {K : Type*} [Field K]

theorem no_full_zero_run (d : ℕ) (hd : 0 < d)
    (g b : ℕ → K) (h0 : g 0 = 1)
    (hzero : ∀ j : ℕ, 0 < j → j ≤ d → g j = 0)
    (hb : b (d-1) ≠ 0)
    (hrec : (∑ j ∈ Finset.range d, b j * g (d-1-j)) = 0) :
    False := by
  have hs : (∑ j ∈ Finset.range d, b j * g (d-1-j)) = b (d-1) := by
    calc
      _ = b (d-1) * g (d-1-(d-1)) := by
        apply Finset.sum_eq_single (d-1)
        · intro j hj hne
          have hj' := Finset.mem_range.mp hj
          have hpos : 0 < d-1-j := by omega
          have hle : d-1-j ≤ d := by omega
          rw [hzero _ hpos hle, mul_zero]
        · intro hn
          exact False.elim (hn (Finset.mem_range.mpr (by omega)))
      _ = b (d-1) := by simp [h0]
  exact hb (hs.symm.trans hrec)
end ZeroRun

#print axioms tensor_mulVec
#print axioms tensor_mul
#print axioms tensor_mulVec_common_scalar
#print axioms span_observations_zero
#print axioms no_full_zero_run
end CasasAlvero.TensorCertificate
