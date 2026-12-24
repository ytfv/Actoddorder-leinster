import Mathlib

/-!
# Center control in fixed-point-free semidirect products

For a semidirect product V ⋊ K, if the K-action has no nontrivial
global fixed points, every central element has trivial V-coordinate.
Its K-coordinate must lie in the kernel of the action. Thus the center
embeds into the action kernel. This is the reusable center estimate
needed for the normal-quotient argument.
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
  have hcomm := hx (SemidirectProduct.inr (φ := φ) k)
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
  have hcomm := hx (SemidirectProduct.inl (φ := φ) v)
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
The order of the center divides the order of the action kernel.
The embedding above identifies the center with a subgroup of that
kernel, so Lagrange's theorem applies.
-/
theorem semidirect_center_card_dvd_action_kernel
    (hfixed : ∀ v : V, (∀ k : K, φ k v = v) → v = 1) :
    Nat.card (Subgroup.center (V ⋊[φ] K)) ∣ Nat.card φ.ker := by
  let f := semidirectCenterRightHom φ hfixed
  have hf : Function.Injective f :=
    semidirectCenterRightHom_injective φ hfixed
  have hfr : Function.Injective f.rangeRestrict := by
    intro x y hxy
    exact hf (congrArg Subtype.val hxy)
  have hsurj : Function.Surjective f.rangeRestrict := by
    intro y
    obtain ⟨x, hx⟩ := (MonoidHom.mem_range).1 y.2
    refine ⟨x, ?_⟩
    apply Subtype.ext
    exact hx
  have hbij : Function.Bijective f.rangeRestrict := ⟨hfr, hsurj⟩
  let e : Subgroup.center (V ⋊[φ] K) ≃* f.range :=
    MulEquiv.ofBijective f.rangeRestrict hbij
  have eTop : (⊤ : Subgroup φ.ker) ≃ φ.ker :=
    Equiv.ofBijective (fun x : (⊤ : Subgroup φ.ker) => x.1)
      ⟨(fun _ _ h => Subtype.ext h),
        (fun x => ⟨⟨x, by simp⟩, rfl⟩)⟩
  have htop : Nat.card (⊤ : Subgroup φ.ker) = Nat.card φ.ker :=
    Nat.card_congr eTop
  calc
    Nat.card (Subgroup.center (V ⋊[φ] K)) = Nat.card f.range :=
      Nat.card_congr e.toEquiv
    _ ∣ Nat.card φ.ker := by
      have hdiv : Nat.card f.range ∣
          Nat.card (⊤ : Subgroup φ.ker) :=
        Subgroup.card_dvd_of_le (le_top : f.range ≤ ⊤)
      simpa [htop] using hdiv


/-- The commutator of a complement element with a kernel element is
the image of the action difference in the kernel. -/
theorem semidirect_inr_inl_commutator
    (φ : K →* MulAut V) (k : K) (v : V) :
    SemidirectProduct.inr (φ := φ) k *
        SemidirectProduct.inl (φ := φ) v *
        (SemidirectProduct.inr (φ := φ) k)⁻¹ *
        (SemidirectProduct.inl (φ := φ) v)⁻¹ =
      SemidirectProduct.inl (φ := φ) (φ k v * v⁻¹) := by
  calc
    _ = SemidirectProduct.inr (φ := φ) k *
          SemidirectProduct.inl (φ := φ) v *
          SemidirectProduct.inr (φ := φ) k⁻¹ *
          SemidirectProduct.inl (φ := φ) v⁻¹ := by
          simp only [← map_inv]
    _ = SemidirectProduct.inl (φ := φ) (φ k v) *
          SemidirectProduct.inl (φ := φ) v⁻¹ := by
          rw [← SemidirectProduct.inl_aut (φ := φ) k v]
    _ = SemidirectProduct.inl (φ := φ) (φ k v * v⁻¹) := by simp


/-- Conjugation by a semidirect-product element acts on the left factor
through its right coordinate. -/
theorem semidirect_inl_commutator
    {V K : Type*} [CommGroup V] [Group K]
    (φ : K →* MulAut V) (x : V ⋊[φ] K) (v : V) :
    x * SemidirectProduct.inl v * x⁻¹ *
        (SemidirectProduct.inl v)⁻¹ =
      SemidirectProduct.inl (φ x.right v * v⁻¹) := by
  let a : V := x.left
  let k : K := x.right
  change x * SemidirectProduct.inl v * x⁻¹ *
      (SemidirectProduct.inl v)⁻¹ =
    SemidirectProduct.inl (φ k v * v⁻¹)
  have hx : x = SemidirectProduct.inl a * SemidirectProduct.inr k := by
    simpa [a, k] using (SemidirectProduct.inl_left_mul_inr_right x).symm
  have hinv : (SemidirectProduct.inr k)⁻¹ =
      SemidirectProduct.inr k⁻¹ := by
    apply SemidirectProduct.ext
    · simp [SemidirectProduct.inr]
    · simp
  calc
    x * SemidirectProduct.inl v * x⁻¹ *
        (SemidirectProduct.inl v)⁻¹ =
      (SemidirectProduct.inl a * SemidirectProduct.inr k) *
        SemidirectProduct.inl v *
        (SemidirectProduct.inl a * SemidirectProduct.inr k)⁻¹ *
        (SemidirectProduct.inl v)⁻¹ := by rw [hx]
    _ = SemidirectProduct.inl a *
        (SemidirectProduct.inr k * SemidirectProduct.inl v *
          (SemidirectProduct.inr k)⁻¹) *
        (SemidirectProduct.inl a)⁻¹ *
        (SemidirectProduct.inl v)⁻¹ := by
          rw [mul_inv_rev, hinv]
          simp only [mul_assoc]
    _ = SemidirectProduct.inl a *
        SemidirectProduct.inl (φ k v) *
        (SemidirectProduct.inl a)⁻¹ *
        (SemidirectProduct.inl v)⁻¹ := by
          rw [SemidirectProduct.inl_aut]
    _ = SemidirectProduct.inl (φ k v * v⁻¹) := by
          simp only [SemidirectProduct.inv_left, SemidirectProduct.mul_left]
          congr 1
          abel

/-- The reverse semidirect commutator is the inverse of the forward one. -/
theorem semidirect_inl_reverse_commutator
    {V K : Type*} [CommGroup V] [Group K]
    (φ : K →* MulAut V) (x : V ⋊[φ] K) (v : V) :
    SemidirectProduct.inl v * x * (SemidirectProduct.inl v)⁻¹ * x⁻¹ =
      SemidirectProduct.inl ((φ x.right v * v⁻¹)⁻¹) := by
  calc
    SemidirectProduct.inl v * x * (SemidirectProduct.inl v)⁻¹ * x⁻¹ =
        (x * SemidirectProduct.inl v * x⁻¹ *
          (SemidirectProduct.inl v)⁻¹)⁻¹ := by group
    _ = (SemidirectProduct.inl (φ x.right v * v⁻¹))⁻¹ := by
      exact congrArg Inv.inv (semidirect_inl_commutator φ x v)
    _ = SemidirectProduct.inl ((φ x.right v * v⁻¹)⁻¹) := by simp

/--
A normal subgroup of a semidirect product that intersects the abelian
kernel trivially must itself be trivial, provided the action is faithful.
-/
theorem semidirect_normal_eq_bot_of_trivial_intersection
    {V K : Type*} [CommGroup V] [Group K]
    (φ : K →* MulAut V)
    (N : Subgroup (V ⋊[φ] K)) (hN : N.Normal)
    (hinter : Subgroup.comap SemidirectProduct.inl N = ⊥)
    (hfaith : ∀ k : K, (∀ v : V, φ k v = v) → k = 1) :
    N = ⊥ := by
  apply le_antisymm
  · intro x hx
    have hfix : ∀ v : V, φ x.right v = v := by
      intro v
      have hconj :
          SemidirectProduct.inl v * x *
            (SemidirectProduct.inl v)⁻¹ ∈ N :=
        hN.conj_mem x hx (SemidirectProduct.inl v)
      have hcomm :
          SemidirectProduct.inl v * x *
            (SemidirectProduct.inl v)⁻¹ * x⁻¹ ∈ N :=
        N.mul_mem hconj (N.inv_mem hx)
      have hW :
          (φ x.right v * v⁻¹)⁻¹ ∈
            Subgroup.comap SemidirectProduct.inl N := by
        change SemidirectProduct.inl ((φ x.right v * v⁻¹)⁻¹) ∈ N
        rw [semidirect_inl_reverse_commutator φ x v] at hcomm
        exact hcomm
      rw [hinter] at hW
      have hval : (φ x.right v * v⁻¹)⁻¹ = 1 :=
        Subgroup.mem_bot.mp hW
      exact mul_inv_eq_one.mp (inv_eq_one.mp hval)
    have hright : x.right = 1 := hfaith x.right hfix
    have hxEq : x = SemidirectProduct.inl x.left := by
      apply SemidirectProduct.ext
      · rfl
      · simpa using hright
    have hleft : x.left = 1 := by
      apply Subgroup.mem_bot.mp
      rw [← hinter]
      change SemidirectProduct.inl x.left ∈ N
      rw [← hxEq]
      exact hx
    have hxone : x = 1 := by
      apply SemidirectProduct.ext <;> simpa [hleft, hright]
    exact Subgroup.mem_bot.mpr hxone
  · exact bot_le


end Leinster
