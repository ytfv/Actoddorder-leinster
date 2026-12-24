import Leinster.Basic
import Leinster.CoprimeProduct

namespace Leinster

variable {G H : Type*} [Group G] [Group H] [Fintype G] [Fintype H]

private def prodSubgroupEquiv (A : Subgroup G) (B : Subgroup H) :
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

private theorem natCard_prodSubgroup (A : Subgroup G) (B : Subgroup H) :
    Nat.card (A.prod B) = Nat.card A * Nat.card B := by
  rw [Nat.card_congr (prodSubgroupEquiv A B), Nat.card_prod]


private theorem map_fst_prod (A : Subgroup G) (B : Subgroup H) :
    Subgroup.map (MonoidHom.fst G H) (A.prod B) = A := by
  ext x
  constructor
  · intro hx
    rcases (Subgroup.mem_map).1 hx with ⟨z, hz, hzx⟩
    rcases z with ⟨a, b⟩
    have hm := (Subgroup.mem_prod).1 hz
    have hax : a = x := by simpa using hzx
    subst x
    exact hm.1
  · intro hx
    apply (Subgroup.mem_map).2
    refine ⟨(x, 1), (Subgroup.mem_prod).2 ⟨hx, one_mem B⟩, rfl⟩

private theorem map_snd_prod (A : Subgroup G) (B : Subgroup H) :
    Subgroup.map (MonoidHom.snd G H) (A.prod B) = B := by
  ext y
  constructor
  · intro hy
    rcases (Subgroup.mem_map).1 hy with ⟨z, hz, hzy⟩
    rcases z with ⟨a, b⟩
    have hm := (Subgroup.mem_prod).1 hz
    have hby : b = y := by simpa using hzy
    subst y
    exact hm.2
  · intro hy
    apply (Subgroup.mem_map).2
    refine ⟨(1, y), (Subgroup.mem_prod).2 ⟨one_mem A, hy⟩, rfl⟩

private theorem normal_map_fst (N : Subgroup (G × H)) (hN : N.Normal) :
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

private theorem normal_map_snd (N : Subgroup (G × H)) (hN : N.Normal) :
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

private theorem normal_prod (A : Subgroup G) (B : Subgroup H)
    (hA : A.Normal) (hB : B.Normal) : (A.prod B).Normal := by
  constructor
  intro z hz g
  rcases z with ⟨a, b⟩
  change a ∈ A ∧ b ∈ B at hz
  apply (Subgroup.mem_prod).2
  exact ⟨hA.conj_mem a hz.1 g.1, hB.conj_mem b hz.2 g.2⟩

private theorem normal_iff_projections_normal
    (N : Subgroup (G × H))
    (hcop : Nat.Coprime (Fintype.card G) (Fintype.card H)) :
    N.Normal ↔
      (Subgroup.map (MonoidHom.fst G H) N).Normal ∧
      (Subgroup.map (MonoidHom.snd G H) N).Normal := by
  constructor
  · intro hN
    exact ⟨normal_map_fst N hN, normal_map_snd N hN⟩
  · intro h
    rw [subgroup_eq_prod_of_coprime_card N hcop]
    exact normal_prod _ _ h.1 h.2

private def subgroupEquivOfCoprimeCard
    (hcop : Nat.Coprime (Fintype.card G) (Fintype.card H)) :
    Subgroup (G × H) ≃ Subgroup G × Subgroup H where
  toFun N := (Subgroup.map (MonoidHom.fst G H) N,
    Subgroup.map (MonoidHom.snd G H) N)
  invFun P := P.1.prod P.2
  left_inv N := (subgroup_eq_prod_of_coprime_card N hcop).symm
  right_inv P := by
    rcases P with ⟨A, B⟩
    apply Prod.ext
    · ext x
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
    · ext y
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

theorem normalSubgroupOrderTerm_coprime_product
    (N : Subgroup (G × H))
    (hcop : Nat.Coprime (Fintype.card G) (Fintype.card H)) :
    normalSubgroupOrderTerm (G × H) N =
      normalSubgroupOrderTerm G (Subgroup.map (MonoidHom.fst G H) N) *
      normalSubgroupOrderTerm H (Subgroup.map (MonoidHom.snd G H) N) := by
  classical
  let A := Subgroup.map (MonoidHom.fst G H) N
  let B := Subgroup.map (MonoidHom.snd G H) N
  by_cases hN : N.Normal
  · have hproj := (normal_iff_projections_normal N hcop).1 hN
    have hprod : N = A.prod B := subgroup_eq_prod_of_coprime_card N hcop
    simp only [normalSubgroupOrderTerm, hN, hproj.1, hproj.2, if_pos]
    rw [hprod, natCard_prodSubgroup, map_fst_prod, map_snd_prod]
  · have hnot : ¬ A.Normal ∨ ¬ B.Normal := by
      by_contra hh
      push_neg at hh
      exact hN ((normal_iff_projections_normal N hcop).2 hh)
    rcases hnot with hA | hB
    · simp [normalSubgroupOrderTerm, hN, hA, A, B]
    · simp [normalSubgroupOrderTerm, hN, hB, A, B]

theorem normalSubgroupOrderSum_coprime_product
    (hcop : Nat.Coprime (Fintype.card G) (Fintype.card H)) :
    normalSubgroupOrderSum (G × H) =
      normalSubgroupOrderSum G * normalSubgroupOrderSum H := by
  classical
  letI : Fintype (Subgroup G) := Fintype.ofFinite (Subgroup G)
  letI : Fintype (Subgroup H) := Fintype.ofFinite (Subgroup H)
  letI : Fintype (Subgroup (G × H)) := Fintype.ofFinite (Subgroup (G × H))
  let e := subgroupEquivOfCoprimeCard (G := G) (H := H) hcop
  calc
    normalSubgroupOrderSum (G × H) =
        ∑ N : Subgroup (G × H),
          normalSubgroupOrderTerm (G × H) N := rfl
    _ = ∑ P : Subgroup G × Subgroup H,
          normalSubgroupOrderTerm G P.1 * normalSubgroupOrderTerm H P.2 := by
      exact Fintype.sum_equiv e
        (fun N => normalSubgroupOrderTerm (G × H) N)
        (fun P => normalSubgroupOrderTerm G P.1 * normalSubgroupOrderTerm H P.2)
        (fun N => normalSubgroupOrderTerm_coprime_product N hcop)
    _ = normalSubgroupOrderSum G * normalSubgroupOrderSum H := by
      rw [Fintype.sum_prod_type]
      simp [normalSubgroupOrderSum, Finset.sum_mul_sum]

end Leinster
