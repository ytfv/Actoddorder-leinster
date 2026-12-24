import Mathlib

/-!
# Normal-subgroup kernel in a direct product

For N normal in G × A, the first-axis kernel consists of those g with
(g,1) in N.  Every element in the first projection of N centralises
modulo this kernel: conjugating (p,a) by (g,1) and multiplying by
(p,a)⁻¹ leaves (g*p*g⁻¹*p⁻¹,1) in N.

This is the centrality half of the Goursat argument.  The remaining
Goursat step identifies the quotient of the first projection by this
kernel with a quotient of the second projection.
-/

namespace Leinster

variable {G A : Type*} [Group G] [Group A]

/-- Embed the first factor as the first coordinate. -/
def firstAxisHom : G →* G × A where
  toFun g := (g, 1)
  map_one' := by simp
  map_mul' x y := by simp

/-- Elements of G which pair with 1 in A to give an element of N. -/
def firstAxisKernel (N : Subgroup (G × A)) : Subgroup G :=
  Subgroup.comap firstAxisHom N

/-- The projection of N to the first factor. -/
def firstProjection (N : Subgroup (G × A)) : Subgroup G :=
  Subgroup.map (MonoidHom.fst G A) N

@[simp] theorem mem_firstAxisKernel
    (N : Subgroup (G × A)) (g : G) :
    g ∈ firstAxisKernel N ↔ (g, 1) ∈ N := by
  rfl

/-- The first-axis kernel is normal whenever N is normal in the product. -/
theorem firstAxisKernel_normal
    (N : Subgroup (G × A)) (hN : N.Normal) :
    (firstAxisKernel N).Normal := by
  constructor
  intro x hx g
  change (x, 1) ∈ N at hx
  change (g * x * g⁻¹, 1) ∈ N
  have h := hN.conj_mem (x, 1) hx (g, 1)
  simpa using h

/-- The first-axis kernel lies in the first projection. -/
theorem firstAxisKernel_le_firstProjection
    (N : Subgroup (G × A)) :
    firstAxisKernel N ≤ firstProjection N := by
  intro g hg
  apply (Subgroup.mem_map).2
  refine ⟨(g, 1), ?_, ?_⟩
  · exact hg
  · rfl

/-- Every first-projection element is central modulo the first-axis kernel. -/
theorem firstProjection_commutator_mem_kernel
    (N : Subgroup (G × A)) (hN : N.Normal)
    {p : G} (hp : p ∈ firstProjection N) (g : G) :
    g * p * g⁻¹ * p⁻¹ ∈ firstAxisKernel N := by
  rcases (Subgroup.mem_map).1 hp with ⟨z, hz, hzp⟩
  rcases z with ⟨z₁, z₂⟩
  have hfirst : z₁ = p := by
    simpa using hzp
  subst z₁
  have hz' : (p, z₂) ∈ N := hz
  have hconj : ((g, 1) * (p, z.2) * (g, 1)⁻¹) ∈ N :=
    hN.conj_mem (p, z.2) hz' (g, 1)
  have hinv : ((p, z.2)⁻¹) ∈ N := N.inv_mem hz'
  have hmul : ((g, 1) * (p, z.2) * (g, 1)⁻¹) * (p, z.2)⁻¹ ∈ N :=
    N.mul_mem hconj hinv
  change (g * p * g⁻¹ * p⁻¹, 1) ∈ N
  simpa using hmul

end Leinster
