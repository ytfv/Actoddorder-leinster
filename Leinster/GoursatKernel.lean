import Mathlib
import Leinster.GoursatArithmetic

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
  rcases z with ⟨x, y⟩
  change (x, y) ∈ N at hz
  change x = p at hzp
  subst x
  have hconj : ((g, 1) * (p, y) * (g, 1)⁻¹) ∈ N :=
    hN.conj_mem (p, y) hz (g, 1)
  have hinv : ((p, y)⁻¹) ∈ N := N.inv_mem hz
  have hmul : ((g, 1) * (p, y) * (g, 1)⁻¹) * (p, y)⁻¹ ∈ N :=
    N.mul_mem hconj hinv
  change (g * p * g⁻¹ * p⁻¹, 1) ∈ N
  simpa using hmul



/--
If the second factor has exponent dividing n, then every element of the
first projection has its n-th power in the first-axis kernel. This is
the elementary exponent half of the common-quotient argument.
-/
theorem firstProjection_pow_mem_kernel
    (N : Subgroup (G × A)) (n : ℕ)
    (hexp : ∀ a : A, a ^ n = 1)
    {p : G} (hp : p ∈ firstProjection N) :
    p ^ n ∈ firstAxisKernel N := by
  rcases (Subgroup.mem_map).1 hp with ⟨z, hz, hzp⟩
  rcases z with ⟨x, a⟩
  change (x, a) ∈ N at hz
  change x = p at hzp
  subst x
  have hpow : (p, a) ^ n ∈ N := N.pow_mem hz n
  change (p ^ n, a ^ n) ∈ N at hpow
  rw [hexp a] at hpow
  change (p ^ n, 1) ∈ N
  exact hpow

/--
If the first projection is killed in the quotient by two coprime powers,
then the first projection is contained in the first-axis kernel. The
second-factor exponent supplies one power; a center/exponent bound on
the quotient supplies the other.
-/
theorem firstProjection_le_kernel_of_coprime_powers
    (N : Subgroup (G × A)) (hN : N.Normal) (m n : ℕ)
    (hcop : Nat.Coprime m n)
    (hexp : ∀ a : A, a ^ n = 1)
    (hcenter : ∀ p : G, p ∈ firstProjection N →
      p ^ m ∈ firstAxisKernel N) :
    firstProjection N ≤ firstAxisKernel N := by
  letI : (firstAxisKernel N).Normal := firstAxisKernel_normal N hN
  intro p hp
  have hpn : p ^ n ∈ firstAxisKernel N :=
    firstProjection_pow_mem_kernel N n hexp hp
  have hqpn :
      QuotientGroup.mk' (firstAxisKernel N) (p ^ n) =
        QuotientGroup.mk' (firstAxisKernel N) 1 :=
    (QuotientGroup.eq_iff_div_mem).2 (by simpa using hpn)
  have hqpow :
      (QuotientGroup.mk' (firstAxisKernel N) p) ^ n = 1 := by
    simpa using hqpn
  have hpm : p ^ m ∈ firstAxisKernel N := hcenter p hp
  have hqpm :
      QuotientGroup.mk' (firstAxisKernel N) (p ^ m) =
        QuotientGroup.mk' (firstAxisKernel N) 1 :=
    (QuotientGroup.eq_iff_div_mem).2 (by simpa using hpm)
  have hqpowm :
      (QuotientGroup.mk' (firstAxisKernel N) p) ^ m = 1 := by
    simpa using hqpm
  have hqone :
      QuotientGroup.mk' (firstAxisKernel N) p = 1 :=
    eq_one_of_pow_eq_one_coprime
      (QuotientGroup.mk' (firstAxisKernel N) p) m n hcop hqpowm hqpow
  have hqeq :
      QuotientGroup.mk' (firstAxisKernel N) p =
        QuotientGroup.mk' (firstAxisKernel N) 1 := by
    simpa using hqone
  have hmem : p / 1 ∈ firstAxisKernel N :=
    (QuotientGroup.eq_iff_div_mem).1 hqeq
  simpa using hmem


/--
If the center of the first-factor quotient has exponent dividing m,
then the Goursat common quotient is trivial whenever m is coprime to
the exponent of the second factor.  The center hypothesis is expressed
without quotient notation: an element is central modulo K precisely
when all its commutators lie in K.
-/
theorem firstProjection_le_kernel_of_commutator_exponent
    (N : Subgroup (G × A)) (hN : N.Normal) (m n : ℕ)
    (hcop : Nat.Coprime m n)
    (hexpA : ∀ a : A, a ^ n = 1)
    (hcenterExp : ∀ p : G,
      (∀ g : G, g * p * g⁻¹ * p⁻¹ ∈ firstAxisKernel N) →
        p ^ m ∈ firstAxisKernel N) :
    firstProjection N ≤ firstAxisKernel N := by
  apply firstProjection_le_kernel_of_coprime_powers
    N hN m n hcop hexpA
  intro p hp
  apply hcenterExp p
  intro g
  exact firstProjection_commutator_mem_kernel N hN hp g


/-- Embed the second factor as the second coordinate. -/
def secondAxisHom : A →* G × A where
  toFun a := (1, a)
  map_one' := by simp
  map_mul' x y := by simp

/-- Elements of A which pair with 1 in G to give an element of N. -/
def secondAxisKernel (N : Subgroup (G × A)) : Subgroup A :=
  Subgroup.comap secondAxisHom N

@[simp] theorem mem_secondAxisKernel
    (N : Subgroup (G × A)) (a : A) :
    a ∈ secondAxisKernel N ↔ (1, a) ∈ N := by
  rfl

/--
If the first projection of a subgroup is already its first-axis kernel,
then the subgroup splits as the product of its two axis kernels.  This
is the final elementary reconstruction step after the common quotient
has been shown trivial.
-/
theorem subgroup_eq_prod_axisKernels
    (N : Subgroup (G × A))
    (hproj : firstProjection N ≤ firstAxisKernel N) :
    N = (firstAxisKernel N).prod (secondAxisKernel N) := by
  apply Subgroup.ext
  intro z
  rcases z with ⟨g, a⟩
  constructor
  · intro hz
    have hgproj : g ∈ firstProjection N := by
      apply (Subgroup.mem_map).2
      refine ⟨(g, a), hz, rfl⟩
    have hgker : g ∈ firstAxisKernel N := hproj hgproj
    have hga : (g, 1) ∈ N := hgker
    have h1a : (1, a) ∈ N := by
      have hinv : (g, 1)⁻¹ ∈ N := N.inv_mem hga
      have hmul : (g, 1)⁻¹ * (g, a) ∈ N := N.mul_mem hinv hz
      simpa using hmul
    exact ⟨hgker, h1a⟩
  · rintro ⟨hg, ha⟩
    have hga : (g, 1) ∈ N := hg
    have h1a : (1, a) ∈ N := ha
    have hmul : (g, 1) * (1, a) ∈ N := N.mul_mem hga h1a
    simpa using hmul


/--
A candidate-specific center estimate can be supplied directly as an
exponent bound on projected elements.  The commutator lemma above shows
that these elements are central modulo the first-axis kernel; this
hypothesis is the precise algebraic consequence needed from a bound on
the center of that quotient.
-/
theorem firstProjection_le_kernel_of_center_exponent
    (N : Subgroup (G × A)) (hN : N.Normal) (m n : ℕ)
    (hcop : Nat.Coprime m n)
    (hexp : ∀ a : A, a ^ n = 1)
    (hcenterExp : ∀ p : G, p ∈ firstProjection N →
      p ^ m ∈ firstAxisKernel N) :
    firstProjection N ≤ firstAxisKernel N :=
  firstProjection_le_kernel_of_coprime_powers
    N hN m n hcop hexp hcenterExp

/--
Normal subgroups split once the central Goursat quotient is annihilated
by an exponent coprime to the exponent of the second factor.
-/
theorem normal_subgroup_splits_of_coprime_powers
    (N : Subgroup (G × A)) (hN : N.Normal) (m n : ℕ)
    (hcop : Nat.Coprime m n)
    (hexp : ∀ a : A, a ^ n = 1)
    (hcenter : ∀ p : G, p ∈ firstProjection N →
      p ^ m ∈ firstAxisKernel N) :
    N = (firstAxisKernel N).prod (secondAxisKernel N) := by
  apply subgroup_eq_prod_axisKernels
  exact firstProjection_le_kernel_of_coprime_powers
    N hN m n hcop hexp hcenter

/--
The normal-subgroup splitting criterion specialised to a 3-power
central exponent and the exponent 833 on the cyclic correction factor.
-/
theorem normal_subgroup_splits_of_three_power_and_833
    (N : Subgroup (G × A)) (hN : N.Normal) (k : ℕ)
    (hcenter : ∀ p : G, p ∈ firstProjection N →
      p ^ (3 ^ k) ∈ firstAxisKernel N)
    (hexp : ∀ a : A, a ^ 833 = 1) :
    N = (firstAxisKernel N).prod (secondAxisKernel N) := by
  apply normal_subgroup_splits_of_coprime_powers
    N hN (3 ^ k) 833
    ((by norm_num : Nat.Coprime 3 833).pow_left k) hexp hcenter


/-- Centrality modulo a normal subgroup is preserved under powers. -/
theorem commutator_pow_mem
    (K : Subgroup G) (hK : K.Normal) {p : G}
    (hcenter : ∀ g : G, g * p * g⁻¹ * p⁻¹ ∈ K)
    (n : ℕ) (g : G) :
    g * p ^ n * g⁻¹ * (p ^ n)⁻¹ ∈ K := by
  induction n with
  | zero => simp
  | succ n ih =>
      have h := hcenter g
      have hconj :
          p ^ n * (g * p * g⁻¹ * p⁻¹) * (p ^ n)⁻¹ ∈ K :=
        hK.conj_mem (g * p * g⁻¹ * p⁻¹) h (p ^ n)
      have hmul := K.mul_mem ih hconj
      convert hmul using 1 <;> group

end Leinster
