import Leinster.Basic
import Leinster.GoursatKernel

namespace Leinster

variable {G H : Type*} [Group G] [Group H] [Fintype G] [Fintype H]

private abbrev NormalSubgroup (K : Type*) [Group K] :=
  {N : Subgroup K // N.Normal}

private def normalProdSubtypeEquiv (A : Subgroup G) (B : Subgroup H) :
    A.prod B ≃ A × B where
  toFun x := ⟨⟨x.1.1, x.2.1⟩, ⟨x.1.2, x.2.2⟩⟩
  invFun x := by
    refine ⟨(x.1.1, x.2.1), ?_⟩
    exact ⟨x.1.2, x.2.2⟩
  left_inv x := by
    apply Subtype.ext
    rfl
  right_inv x := by
    cases x
    rfl

private theorem natCard_normalProd (A : Subgroup G) (B : Subgroup H) :
    Nat.card (A.prod B) = Nat.card A * Nat.card B := by
  rw [Nat.card_congr (normalProdSubtypeEquiv A B), Nat.card_prod]

private theorem normal_map_fst' (N : Subgroup (G × H)) (hN : N.Normal) :
    (Subgroup.map (MonoidHom.fst G H) N).Normal := by
  constructor
  intro x hx g
  rcases (Subgroup.mem_map).1 hx with ⟨z, hz, hzx⟩
  rcases z with ⟨a, b⟩
  have hc : (g * a * g⁻¹, b) ∈ N := by
    have h := hN.conj_mem (a, b) hz (g, 1)
    simpa using h
  apply (Subgroup.mem_map).2
  refine ⟨(g * a * g⁻¹, b), hc, ?_⟩
  simpa [hzx]

private theorem normal_map_snd' (N : Subgroup (G × H)) (hN : N.Normal) :
    (Subgroup.map (MonoidHom.snd G H) N).Normal := by
  constructor
  intro y hy h
  rcases (Subgroup.mem_map).1 hy with ⟨z, hz, hzy⟩
  rcases z with ⟨a, b⟩
  have hc : (a, h * b * h⁻¹) ∈ N := by
    have h' := hN.conj_mem (a, b) hz (1, h)
    simpa using h'
  apply (Subgroup.mem_map).2
  refine ⟨(a, h * b * h⁻¹), hc, ?_⟩
  simpa [hzy]

private theorem normal_prod' (A : Subgroup G) (B : Subgroup H)
    (hA : A.Normal) (hB : B.Normal) : (A.prod B).Normal := by
  constructor
  intro z hz g
  rcases z with ⟨a, b⟩
  change a ∈ A ∧ b ∈ B at hz
  apply (Subgroup.mem_prod).2
  exact ⟨hA.conj_mem a hz.1 g.1, hB.conj_mem b hz.2 g.2⟩

private theorem normalSubgroupOrderSum_eq_normalSubtype (K : Type*) [Group K]
    [Fintype K] :
    normalSubgroupOrderSum K =
      ∑ N : NormalSubgroup K, Nat.card N.1 := by
  classical
  letI : Fintype (Subgroup K) := Fintype.ofFinite (Subgroup K)
  letI : Fintype (NormalSubgroup K) :=
    Fintype.ofInjective (fun N : NormalSubgroup K => (N.1 : Subgroup K))
      (fun _ _ h => Subtype.ext h)
  unfold normalSubgroupOrderSum normalSubgroupOrderTerm
  rw [← Fintype.sum_subtype_add_sum_subtype
    (p := fun N : Subgroup K => N.Normal)
    (f := fun N : Subgroup K => if N.Normal then Nat.card N else 0)]
  simp

private def normalSubgroupProdEquiv
    (hSplit : ∀ N : Subgroup (G × H), N.Normal →
      N = (Subgroup.map (MonoidHom.fst G H) N).prod
        (Subgroup.map (MonoidHom.snd G H) N)) :
    NormalSubgroup (G × H) ≃ NormalSubgroup G × NormalSubgroup H where
  toFun N :=
    (⟨Subgroup.map (MonoidHom.fst G H) N.1, normal_map_fst' N.1 N.2⟩,
     ⟨Subgroup.map (MonoidHom.snd G H) N.1, normal_map_snd' N.1 N.2⟩)
  invFun P :=
    ⟨P.1.1.prod P.2.1, normal_prod' P.1.1 P.2.1 P.1.2 P.2.2⟩
  left_inv N := by
    apply Subtype.ext
    exact (hSplit N.1 N.2).symm
  right_inv P := by
    rcases P with ⟨⟨A, hA⟩, ⟨B, hB⟩⟩
    apply Prod.ext
    · apply Subtype.ext
      ext x
      constructor
      · intro hx
        rcases (Subgroup.mem_map).1 hx with ⟨z, hz, hzx⟩
        rcases z with ⟨a, b⟩
        have hm : a ∈ A ∧ b ∈ B := (Subgroup.mem_prod).1 hz
        have hax : a = x := by simpa using hzx
        subst x
        exact hm.1
      · intro hx
        apply (Subgroup.mem_map).2
        refine ⟨(x, 1), ?_, ?_⟩
        · exact (Subgroup.mem_prod).2 ⟨hx, one_mem B⟩
        · rfl
    · apply Subtype.ext
      ext y
      constructor
      · intro hy
        rcases (Subgroup.mem_map).1 hy with ⟨z, hz, hzy⟩
        rcases z with ⟨a, b⟩
        have hm : a ∈ A ∧ b ∈ B := (Subgroup.mem_prod).1 hz
        have hby : b = y := by simpa using hzy
        subst y
        exact hm.2
      · intro hy
        apply (Subgroup.mem_map).2
        refine ⟨(1, y), ?_, ?_⟩
        · exact (Subgroup.mem_prod).2 ⟨one_mem A, hy⟩
        · rfl

/--
Normal-subgroup order-sum multiplicativity when every normal subgroup
of the product splits as the product of its coordinate kernels. This
generalizes the coprime-cardinality product theorem.
-/
theorem normalSubgroupOrderSum_of_normal_splitting
    (hSplit : ∀ N : Subgroup (G × H), N.Normal →
      N = (Subgroup.map (MonoidHom.fst G H) N).prod
        (Subgroup.map (MonoidHom.snd G H) N)) :
    normalSubgroupOrderSum (G × H) =
      normalSubgroupOrderSum G * normalSubgroupOrderSum H := by
  classical
  letI : Fintype (Subgroup G) := Fintype.ofFinite (Subgroup G)
  letI : Fintype (Subgroup H) := Fintype.ofFinite (Subgroup H)
  letI : Fintype (Subgroup (G × H)) := Fintype.ofFinite (Subgroup (G × H))
  letI : Fintype (NormalSubgroup G) := Fintype.ofFinite (NormalSubgroup G)
  letI : Fintype (NormalSubgroup H) := Fintype.ofFinite (NormalSubgroup H)
  letI : Fintype (NormalSubgroup (G × H)) :=
    Fintype.ofFinite (NormalSubgroup (G × H))
  let e := normalSubgroupProdEquiv hSplit
  calc
    normalSubgroupOrderSum (G × H) =
        ∑ N : NormalSubgroup (G × H), Nat.card N.1 :=
      normalSubgroupOrderSum_eq_normalSubtype (G × H)
    _ = ∑ P : NormalSubgroup G × NormalSubgroup H,
          Nat.card P.1.1 * Nat.card P.2.1 := by
      exact Fintype.sum_equiv e
        (fun N => Nat.card N.1)
        (fun P => Nat.card P.1.1 * Nat.card P.2.1)
        (fun N => by
          rw [hSplit N.1 N.2]
          exact natCard_normalProd _ _)
    _ = normalSubgroupOrderSum G * normalSubgroupOrderSum H := by
      simp only [← Finset.sum_univ]
      rw [← Finset.sum_mul_sum,
        ← normalSubgroupOrderSum_eq_normalSubtype G,
        ← normalSubgroupOrderSum_eq_normalSubtype H]


/--
A convenient arithmetic wrapper: if the central first-projection quotient
is killed by m and the second factor is killed by a coprime exponent n,
then the normal-subgroup order sum is multiplicative.
-/
theorem normalSubgroupOrderSum_of_coprime_exponents
    (m n : ℕ) (hcop : Nat.Coprime m n)
    (hexp : ∀ a : H, a ^ n = 1)
    (hcenter : ∀ N : Subgroup (G × H), N.Normal →
      ∀ p : G, p ∈ firstProjection N →
        p ^ m ∈ firstAxisKernel N) :
    normalSubgroupOrderSum (G × H) =
      normalSubgroupOrderSum G * normalSubgroupOrderSum H := by
  apply normalSubgroupOrderSum_of_normal_splitting
  intro N hN
  have hproj : firstProjection N ≤ firstAxisKernel N :=
    firstProjection_le_kernel_of_coprime_powers
      N hN m n hcop hexp (hcenter N hN)
  have hsplit := normal_subgroup_splits_of_coprime_powers
    N hN m n hcop hexp (hcenter N hN)
  have hfirst : firstAxisKernel N = firstProjection N :=
    le_antisymm (firstAxisKernel_le_firstProjection N) hproj
  have hsecond : secondAxisKernel N =
      Subgroup.map (MonoidHom.snd G H) N := by
    apply le_antisymm
    · intro a ha
      apply (Subgroup.mem_map).2
      exact ⟨(1, a), ha, rfl⟩
    · intro a ha
      rcases (Subgroup.mem_map).1 ha with ⟨⟨g, b⟩, hb, rfl⟩
      have hg : g ∈ firstProjection N := by
        apply (Subgroup.mem_map).2
        exact ⟨(g, b), hb, rfl⟩
      have hgk : g ∈ firstAxisKernel N := hproj hg
      have hga : (g, 1) ∈ N := hgk
      have hmul : (1, b) ∈ N := by
        have h := N.mul_mem (N.inv_mem hga) hb
        simpa using h
      exact hmul
  calc
    N = (firstAxisKernel N).prod (secondAxisKernel N) := hsplit
    _ = (firstProjection N).prod (Subgroup.map (MonoidHom.snd G H) N) := by
      rw [hfirst, hsecond]

end Leinster
