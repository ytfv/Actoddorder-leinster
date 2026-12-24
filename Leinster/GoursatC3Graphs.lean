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
  exact ⟨inferInstance, inferInstance⟩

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

private theorem commonC3_card : Nat.card CommonC3 = 3 := by
  norm_num [CommonC3]

private theorem commonC3GraphMapOne_range_eq_top
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) :
    (commonC3GraphMapOne f g).range = ⊤ := by
  ext z
  simp only [MonoidHom.mem_range, Subgroup.mem_top, iff_true]
  obtain ⟨x, hx⟩ := hf z
  exact ⟨(x, 1), by simp [commonC3GraphMapOne, hx]⟩

private theorem commonC3GraphMapInv_range_eq_top
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) :
    (commonC3GraphMapInv f g).range = ⊤ := by
  ext z
  simp only [MonoidHom.mem_range, Subgroup.mem_top, iff_true]
  obtain ⟨x, hx⟩ := hf z
  exact ⟨(x, 1), by simp [commonC3GraphMapInv, hx]⟩

/-- Each common-C3 graph kernel has index exactly three. -/
theorem commonC3GraphKernels_index
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) :
    (commonC3GraphMapOne f g).ker.index = 3 ∧
      (commonC3GraphMapInv f g).ker.index = 3 := by
  rw [Subgroup.index_ker, commonC3GraphMapOne_range_eq_top f g hf,
    Subgroup.index_ker, commonC3GraphMapInv_range_eq_top f g hf]
  exact ⟨by simpa using commonC3_card, by simpa using commonC3_card⟩

/-- The graph-kernel cardinality is one third of the product cardinality. -/
theorem commonC3GraphKernels_card
    [Finite G] [Finite H]
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) :
    Nat.card ↥(commonC3GraphMapOne f g).ker * 3 =
        Nat.card G * Nat.card H ∧
      Nat.card ↥(commonC3GraphMapInv f g).ker * 3 =
        Nat.card G * Nat.card H := by
  have h₁ := Subgroup.card_mul_index (commonC3GraphMapOne f g).ker
  have h₂ := Subgroup.card_mul_index (commonC3GraphMapInv f g).ker
  rw [(commonC3GraphKernels_index f g hf).1] at h₁
  rw [(commonC3GraphKernels_index f g hf).2] at h₂
  constructor
  · simpa [Nat.card_prod] using h₁
  · simpa [Nat.card_prod] using h₂

/-- The first projection of the identity graph kernel is onto. -/
theorem commonC3GraphMapOne_ker_fst_surjective
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) (hg : Function.Surjective g) :
    Function.Surjective
      (fun z : ↥(commonC3GraphMapOne f g).ker => z.1.1) := by
  intro x
  obtain ⟨y, hy⟩ := hg (f x)
  refine ⟨⟨(x, y), ?_⟩, rfl⟩
  change f x * (g y)⁻¹ = 1
  rw [hy]
  simp

/-- The second projection of the identity graph kernel is onto. -/
theorem commonC3GraphMapOne_ker_snd_surjective
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) (hg : Function.Surjective g) :
    Function.Surjective
      (fun z : ↥(commonC3GraphMapOne f g).ker => z.1.2) := by
  intro y
  obtain ⟨x, hx⟩ := hf (g y)
  refine ⟨⟨(x, y), ?_⟩, rfl⟩
  change f x * (g y)⁻¹ = 1
  rw [hx]
  simp

/-- The first projection of the inverse graph kernel is onto. -/
theorem commonC3GraphMapInv_ker_fst_surjective
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) (hg : Function.Surjective g) :
    Function.Surjective
      (fun z : ↥(commonC3GraphMapInv f g).ker => z.1.1) := by
  intro x
  obtain ⟨y, hy⟩ := hg ((f x)⁻¹)
  refine ⟨⟨(x, y), ?_⟩, rfl⟩
  change f x * g y = 1
  rw [hy]
  simp

/-- The second projection of the inverse graph kernel is onto. -/
theorem commonC3GraphMapInv_ker_snd_surjective
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) (hg : Function.Surjective g) :
    Function.Surjective
      (fun z : ↥(commonC3GraphMapInv f g).ker => z.1.2) := by
  intro y
  obtain ⟨x, hx⟩ := hf ((g y)⁻¹)
  refine ⟨⟨(x, y), ?_⟩, rfl⟩
  change f x * g y = 1
  rw [hx]
  simp

/-- An identity graph kernel is not a product subgroup. -/
theorem commonC3GraphMapOne_ker_not_prod
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) (hg : Function.Surjective g)
    (A : Subgroup G) (B : Subgroup H) :
    (commonC3GraphMapOne f g).ker ≠ A.prod B := by
  intro hEq
  have hA : A = ⊤ := by
    ext x
    constructor
    · intro _; trivial
    · intro _
      obtain ⟨z, hz⟩ :=
        commonC3GraphMapOne_ker_fst_surjective f g hf hg x
      have hprod : z.1 ∈ A.prod B := by simpa [hEq] using z.2
      simpa [hz] using hprod.1
  have hB : B = ⊤ := by
    ext y
    constructor
    · intro _; trivial
    · intro _
      obtain ⟨z, hz⟩ :=
        commonC3GraphMapOne_ker_snd_surjective f g hf hg y
      have hprod : z.1 ∈ A.prod B := by simpa [hEq] using z.2
      simpa [hz] using hprod.2
  have htop : (commonC3GraphMapOne f g).ker = ⊤ := by
    rw [hEq, hA, hB]
    rfl
  have hidx := (commonC3GraphKernels_index f g hf).1
  rw [htop, Subgroup.index_top] at hidx
  norm_num at hidx

/-- An inverse graph kernel is not a product subgroup. -/
theorem commonC3GraphMapInv_ker_not_prod
    (f : G →* CommonC3) (g : H →* CommonC3)
    (hf : Function.Surjective f) (hg : Function.Surjective g)
    (A : Subgroup G) (B : Subgroup H) :
    (commonC3GraphMapInv f g).ker ≠ A.prod B := by
  intro hEq
  have hA : A = ⊤ := by
    ext x
    constructor
    · intro _; trivial
    · intro _
      obtain ⟨z, hz⟩ :=
        commonC3GraphMapInv_ker_fst_surjective f g hf hg x
      have hprod : z.1 ∈ A.prod B := by simpa [hEq] using z.2
      simpa [hz] using hprod.1
  have hB : B = ⊤ := by
    ext y
    constructor
    · intro _; trivial
    · intro _
      obtain ⟨z, hz⟩ :=
        commonC3GraphMapInv_ker_snd_surjective f g hf hg y
      have hprod : z.1 ∈ A.prod B := by simpa [hEq] using z.2
      simpa [hz] using hprod.2
  have htop : (commonC3GraphMapInv f g).ker = ⊤ := by
    rw [hEq, hA, hB]
    rfl
  have hidx := (commonC3GraphKernels_index f g hf).2
  rw [htop, Subgroup.index_top] at hidx
  norm_num at hidx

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
