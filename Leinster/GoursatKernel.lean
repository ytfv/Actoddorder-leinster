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
The image of a first-projection element is fixed by conjugation in the
quotient by the first-axis kernel.  This is the concrete quotient-level
centrality statement needed before applying the center-order bound.
-/
theorem firstProjection_conj_eq_quotient
    (N : Subgroup (G × A)) (hN : N.Normal)
    {p : G} (hp : p ∈ firstProjection N) (g : G) :
    QuotientGroup.mk' (firstAxisKernel N) (g * p * g⁻¹) =
      QuotientGroup.mk' (firstAxisKernel N) p := by
  letI : (firstAxisKernel N).Normal := firstAxisKernel_normal N hN
  have hcomm := firstProjection_commutator_mem_kernel N hN hp g
  apply (QuotientGroup.eq_iff_div_mem).2
  change (g * p * g⁻¹) / p ∈ firstAxisKernel N
  simpa [div_eq_mul_inv] using hcomm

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
  let K := firstAxisKernel N
  letI : K.Normal := firstAxisKernel_normal N hN
  intro p hp
  have hpn : p ^ n ∈ K := firstProjection_pow_mem_kernel N n hexp hp
  have hqpn : QuotientGroup.mk' K (p ^ n) = QuotientGroup.mk' K 1 :=
    (QuotientGroup.eq_iff_div_mem).2 (by simpa using hpn)
  have hqpow : (QuotientGroup.mk' K p) ^ n = 1 := by
    simpa using hqpn
  have hqpm : QuotientGroup.mk' K (p ^ m) = QuotientGroup.mk' K 1 :=
    (QuotientGroup.eq_iff_div_mem).2 (by simpa using hcenter p hp)
  have hqpowm : (QuotientGroup.mk' K p) ^ m = 1 := by
    simpa using hqpm
  have hqone : QuotientGroup.mk' K p = 1 :=
    eq_one_of_pow_eq_one_coprime (QuotientGroup.mk' K p) m n hcop hqpowm hqpow
  have hqeq : QuotientGroup.mk' K p = QuotientGroup.mk' K 1 := by
    simpa using hqone
  have hmem : p / 1 ∈ K := (QuotientGroup.eq_iff_div_mem).1 hqeq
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


/--
Every element in the first projection lies in the center of the quotient
by the first-axis kernel.  This packages the commutator calculation in
the form required by the center-cardinality bound.
-/
theorem firstProjection_mem_center_quotient
    (N : Subgroup (G × A)) (hN : N.Normal)
    {p : G} (hp : p ∈ firstProjection N) :
    QuotientGroup.mk' (firstAxisKernel N) p ∈
      Subgroup.center (QuotientGroup.quotient (firstAxisKernel N)) := by
  letI : (firstAxisKernel N).Normal := firstAxisKernel_normal N hN
  change ∀ y : QuotientGroup.quotient (firstAxisKernel N),
    QuotientGroup.mk' (firstAxisKernel N) p * y =
      y * QuotientGroup.mk' (firstAxisKernel N) p
  intro y
  refine QuotientGroup.induction_on y ?_
  intro g
  have hconj := firstProjection_conj_eq_quotient N hN hp g
  have hcomm :
      QuotientGroup.mk' (firstAxisKernel N) p * QuotientGroup.mk' (firstAxisKernel N) g =
        QuotientGroup.mk' (firstAxisKernel N) g * QuotientGroup.mk' (firstAxisKernel N) p := by
    have hmul := congrArg
      (fun x : QuotientGroup.quotient (firstAxisKernel N) =>
        x * QuotientGroup.mk' (firstAxisKernel N) g)
      hconj
    simpa [mul_assoc] using hmul.symm
  exact hcomm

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
A 3-primary bound on the center of the first-axis quotient supplies
the missing exponent hypothesis in the coprime-kernel argument.
The explicit central-membership premise isolates the remaining
candidate-specific task: proving that the projected elements really
lie in this center.
-/
theorem firstProjection_le_kernel_of_center_card_dvd
    (N : Subgroup (G × A)) (hN : N.Normal) (k : ℕ)
    (hcenterCard :
      Nat.card (Subgroup.center
        (QuotientGroup.quotient (firstAxisKernel N))) ∣ 3 ^ k)
    (hexp : ∀ a : A, a ^ 833 = 1) :
    firstProjection N ≤ firstAxisKernel N := by
  have hcop : Nat.Coprime (3 ^ k) 833 :=
    candidate_three_coprime_correction.pow_left k
  apply firstProjection_le_kernel_of_coprime_powers N hN (3 ^ k) 833
    hcop hexp
  intro p hp
  let K := firstAxisKernel N
  let Q := QuotientGroup.quotient K
  have hqpow :
      (QuotientGroup.mk' K p) ^ (3 ^ k) = 1 :=
    pow_three_eq_one_of_mem_subgroup_card_dvd
      (Subgroup.center Q) (QuotientGroup.mk' K p)
      (firstProjection_mem_center_quotient N hN hp) k
      (by simpa [K, Q] using hcenterCard)
  have hqeq :
      QuotientGroup.mk' K (p ^ (3 ^ k)) = QuotientGroup.mk' K 1 := by
    simpa using hqpow
  have hmem : p ^ (3 ^ k) / 1 ∈ K :=
    (QuotientGroup.eq_iff_div_mem).1 hqeq
  simpa using hmem


/--
The Goursat common quotient is trivial as soon as the center of the
first-axis quotient has 3-power cardinality and the second factor has
exponent dividing 833.  Unlike the preceding general lemma, this
corollary discharges the centrality premise internally.
-/
theorem firstProjection_le_kernel_of_center_card_dvd_of_goursat
    (N : Subgroup (G × A)) (hN : N.Normal) (k : ℕ)
    (hcenterCard :
      Nat.card (Subgroup.center
        (QuotientGroup.quotient (firstAxisKernel N))) ∣ 3 ^ k)
    (hexp : ∀ a : A, a ^ 833 = 1) :
    firstProjection N ≤ firstAxisKernel N := by
  exact firstProjection_le_kernel_of_center_card_dvd
    N hN k hcenterCard hexp




/--
Normal subgroups of G × A split whenever the center of every relevant
first-axis quotient has 3-power cardinality and A has exponent dividing
833.  This composes the center-cardinality obstruction with the
elementary axis reconstruction.
-/
theorem normal_subgroup_eq_prod_axisKernels_of_center_card_dvd
    (N : Subgroup (G × A)) (hN : N.Normal) (k : ℕ)
    (hcenterCard :
      Nat.card (Subgroup.center
        (QuotientGroup.quotient (firstAxisKernel N))) ∣ 3 ^ k)
    (hexp : ∀ a : A, a ^ 833 = 1) :
    N = (firstAxisKernel N).prod (secondAxisKernel N) := by
  apply subgroup_eq_prod_axisKernels
  exact firstProjection_le_kernel_of_center_card_dvd_of_goursat
    N hN k hcenterCard hexp



/--
If the central Goursat quotient is killed by m and the second factor is
killed by a coprime exponent n, then every normal subgroup splits as the
product of its two axis kernels.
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

end Leinster
