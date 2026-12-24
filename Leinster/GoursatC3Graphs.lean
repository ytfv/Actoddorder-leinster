import Mathlib

/-!
# The two common-C3 Goursat graph subgroups

If finite groups G and H both map onto C3, the two distinct graph
kernels below are normal subgroups of G × H. They are the two
isomorphisms between the quotient C3 and itself.
-/

namespace Leinster

abbrev CommonC3 := Multiplicative (ZMod 3)

variable {G H : Type*} [Group G] [Group H]

/-- Graph-kernel map corresponding to the identity automorphism of C3. -/
def commonC3GraphMapOne
    (f : G →* CommonC3) (g : H →* CommonC3) :
    G × H →* CommonC3 where
  toFun x := f x.1 * (g x.2)⁻¹
  map_one' := by simp
  map_mul' x y := by
    simp only [Prod.fst_mul, Prod.snd_mul, map_mul, mul_inv_rev]
    ac_rfl

/-- Graph-kernel map corresponding to inversion on C3. -/
def commonC3GraphMapInv
    (f : G →* CommonC3) (g : H →* CommonC3) :
    G × H →* CommonC3 where
  toFun x := f x.1 * g x.2
  map_one' := by simp
  map_mul' x y := by
    simp only [Prod.fst_mul, Prod.snd_mul, map_mul]
    ac_rfl

/-- Both graph kernels are normal subgroups. -/
theorem commonC3GraphKernels_normal
    (f : G →* CommonC3) (g : H →* CommonC3) :
    (commonC3GraphMapOne f g).ker.Normal ∧
      (commonC3GraphMapInv f g).ker.Normal := by
  exact ⟨(commonC3GraphMapOne f g).ker_normal,
    (commonC3GraphMapInv f g).ker_normal⟩

/-- The identity graph map is surjective if the first quotient map is. -/
theorem commonC3GraphMapOne_surjective
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) :
    Function.Surjective (commonC3GraphMapOne f g) := by
  intro z
  obtain ⟨x, hx⟩ := hf z
  refine ⟨(x, 1), ?_⟩
  simp [commonC3GraphMapOne, hx]

/-- The inverse graph map is surjective if the first quotient map is. -/
theorem commonC3GraphMapInv_surjective
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) :
    Function.Surjective (commonC3GraphMapInv f g) := by
  intro z
  obtain ⟨x, hx⟩ := hf z
  refine ⟨(x, 1), ?_⟩
  simp [commonC3GraphMapInv, hx]

/-- The two graph kernels are distinct when both quotient maps are onto. -/
theorem commonC3GraphKernels_ne
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) (hg : Function.Surjective g) :
    (commonC3GraphMapOne f g).ker ≠
      (commonC3GraphMapInv f g).ker := by
  let u : CommonC3 := Multiplicative.ofAdd (1 : ZMod 3)
  obtain ⟨x, hx⟩ := hf u
  obtain ⟨y, hy⟩ := hg u
  have hu2 : u * u ≠ (1 : CommonC3) := by
    norm_num [u, Multiplicative.ofAdd]
  have hmem : (x, y) ∈ (commonC3GraphMapOne f g).ker := by
    change f x * (g y)⁻¹ = 1
    rw [hx, hy]
    simp
  have hnot : (x, y) ∉ (commonC3GraphMapInv f g).ker := by
    change f x * g y ≠ 1
    rw [hx, hy]
    exact hu2
  intro hEq
  have hmem' : (x, y) ∈ (commonC3GraphMapInv f g).ker := by
    rw [← hEq]
    exact hmem
  exact hnot hmem'

end Leinster
