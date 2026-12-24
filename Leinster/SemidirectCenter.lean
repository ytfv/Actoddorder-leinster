import Mathlib

/-!
# Center control in fixed-point-free semidirect products

For a semidirect product V ⋊ K, if the K-action has no nontrivial
global fixed points, every central element has trivial V-coordinate.
Its K-coordinate lies in the kernel of the action. Thus the center
embeds into the action kernel.
-/

namespace Leinster

variable {V K : Type*} [Group V] [Group K]
  [Fintype V] [Fintype K]
  (φ : K →* MulAut V)

/-- A central element has trivial V-coordinate if the action has no
nontrivial global fixed points. -/
theorem semidirect_center_left_eq_one
    (hfixed : ∀ v : V, (∀ k : K, φ k v = v) → v = 1)
    (x : V ⋊[φ] K)
    (hx : x ∈ Subgroup.center (V ⋊[φ] K)) :
    x.left = 1 := by
  rw [Subgroup.mem_center_iff] at hx
  apply hfixed
  intro k
  have hcomm := hx (SemidirectProduct.inr k)
  have hleft := congrArg SemidirectProduct.left hcomm
  simpa using hleft

/-- A central element acts trivially on V through its K-coordinate. -/
theorem semidirect_center_right_mem_ker
    (hfixed : ∀ v : V, (∀ k : K, φ k v = v) → v = 1)
    (x : V ⋊[φ] K)
    (hx : x ∈ Subgroup.center (V ⋊[φ] K)) :
    x.right ∈ φ.ker := by
  rw [Subgroup.mem_center_iff] at hx
  have hleft := semidirect_center_left_eq_one φ hfixed x
    (by rwa [Subgroup.mem_center_iff])
  change φ x.right = 1
  ext v
  have hcomm := hx (SemidirectProduct.inl v)
  have hcoord := congrArg SemidirectProduct.left hcomm
  have hv : v = φ x.right v := by
    simpa [hleft] using hcoord
  exact hv.symm

/-- The center maps naturally into the kernel of the action. -/
def semidirectCenterRightHom
    (hfixed : ∀ v : V, (∀ k : K, φ k v = v) → v = 1) :
    Subgroup.center (V ⋊[φ] K) →* φ.ker where
  toFun x :=
    ⟨x.1.right, semidirect_center_right_mem_ker φ hfixed x.1 x.2⟩
  map_one' := by ext; rfl
  map_mul' x y := by ext; rfl

/-- The center embeds into the kernel of a fixed-point-free action. -/
theorem semidirectCenterRightHom_injective
    (hfixed : ∀ v : V, (∀ k : K, φ k v = v) → v = 1) :
    Function.Injective (semidirectCenterRightHom φ hfixed) := by
  intro x y hxy
  apply Subtype.ext
  apply SemidirectProduct.ext
  · have hx := semidirect_center_left_eq_one φ hfixed x.1 x.2
    have hy := semidirect_center_left_eq_one φ hfixed y.1 y.2
    simp [hx, hy]
  · exact congrArg Subtype.val hxy

/--
The center is isomorphic to a subgroup of the action kernel. This is
the exact embedding statement needed before applying Lagrange's theorem.
-/
theorem semidirect_center_embeds_in_action_kernel
    (hfixed : ∀ v : V, (∀ k : K, φ k v = v) → v = 1) :
    ∃ f : Subgroup.center (V ⋊[φ] K) →* φ.ker,
      Function.Injective f :=
  ⟨semidirectCenterRightHom φ hfixed,
    semidirectCenterRightHom_injective φ hfixed⟩

/-- The commutator of a complement element with a kernel element is
the image of the action difference in the kernel. -/
theorem semidirect_inr_inl_commutator
    (ψ : K →* MulAut V) (k : K) (v : V) :
    (SemidirectProduct.inr k : V ⋊[ψ] K) *
        (SemidirectProduct.inl v : V ⋊[ψ] K) *
        (SemidirectProduct.inr k : V ⋊[ψ] K)⁻¹ *
        (SemidirectProduct.inl v : V ⋊[ψ] K)⁻¹ =
      (SemidirectProduct.inl (ψ k v * v⁻¹) : V ⋊[ψ] K) := by
  calc
    (SemidirectProduct.inr k : V ⋊[ψ] K) *
        (SemidirectProduct.inl v : V ⋊[ψ] K) *
        (SemidirectProduct.inr k : V ⋊[ψ] K)⁻¹ *
        (SemidirectProduct.inl v : V ⋊[ψ] K)⁻¹ =
      (SemidirectProduct.inr k : V ⋊[ψ] K) *
        (SemidirectProduct.inl v : V ⋊[ψ] K) *
        (SemidirectProduct.inr (k⁻¹) : V ⋊[ψ] K) *
        (SemidirectProduct.inl (v⁻¹) : V ⋊[ψ] K) := by simp
    _ = (SemidirectProduct.inl (ψ k v) : V ⋊[ψ] K) *
        (SemidirectProduct.inl (v⁻¹) : V ⋊[ψ] K) := by
          rw [← SemidirectProduct.inl_aut]
    _ = (SemidirectProduct.inl (ψ k v * v⁻¹) : V ⋊[ψ] K) := by simp

/-- The center of a finite semidirect product has order dividing the action kernel
when the action has no nontrivial global fixed points. -/
theorem semidirect_center_card_dvd_action_kernel
    {V K : Type*} [Group V] [Group K] [Fintype V] [Fintype K]
    (φ : K →* MulAut V)
    (hfixed : ∀ v : V, (∀ k : K, φ k v = v) → v = 1) :
    Nat.card (Subgroup.center (V ⋊[φ] K)) ∣ Nat.card φ.ker := by
  exact Subgroup.card_dvd_of_injective
    (semidirectCenterRightHom φ hfixed)
    (semidirectCenterRightHom_injective φ hfixed)

end Leinster
