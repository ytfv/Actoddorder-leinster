import Mathlib

/-!
# Coprime direct-product splitting

A subgroup of a direct product of finite groups of coprime orders splits
as the product of its coordinate projections. The proof uses the Chinese
remainder theorem on the orders of the two coordinates: a suitable power
of (g,h) isolates (g,1), and another isolates (1,h).
-/

namespace Leinster

private theorem firstAxis_mem_of_mem
    {G H : Type*} [Group G] [Group H] [Fintype G] [Fintype H]
    (N : Subgroup (G × H))
    (hcop : Nat.Coprime (Fintype.card G) (Fintype.card H))
    {g : G} {h : H} (hz : (g, h) ∈ N) :
    (g, 1) ∈ N := by
  have hgdiv : orderOf g ∣ Fintype.card G := orderOf_dvd_card
  have hhdiv : orderOf h ∣ Fintype.card H := orderOf_dvd_card
  have horders : Nat.Coprime (orderOf g) (orderOf h) :=
    Nat.Coprime.of_dvd hgdiv hhdiv hcop
  let k := Nat.chineseRemainder horders 1 0
  have hk₁ : k.val ≡ 1 [MOD orderOf g] := k.property.1
  have hk₂ : k.val ≡ 0 [MOD orderOf h] := k.property.2
  have hgpow : g ^ k.val = g := by
    simpa using (pow_eq_pow_iff_modEq).2 hk₁
  have hhpow : h ^ k.val = 1 := by
    have hhpow' : h ^ k.val = h ^ 0 :=
      (pow_eq_pow_iff_modEq).2 hk₂
    simpa using hhpow'
  have hp : (g ^ k.val, h ^ k.val) ∈ N := by
    simpa using N.pow_mem hz k.val
  rw [hgpow, hhpow] at hp
  simpa using hp

private theorem secondAxis_mem_of_mem
    {G H : Type*} [Group G] [Group H] [Fintype G] [Fintype H]
    (N : Subgroup (G × H))
    (hcop : Nat.Coprime (Fintype.card G) (Fintype.card H))
    {g : G} {h : H} (hz : (g, h) ∈ N) :
    (1, h) ∈ N := by
  have hgdiv : orderOf g ∣ Fintype.card G := orderOf_dvd_card
  have hhdiv : orderOf h ∣ Fintype.card H := orderOf_dvd_card
  have horders : Nat.Coprime (orderOf g) (orderOf h) :=
    Nat.Coprime.of_dvd hgdiv hhdiv hcop
  let k := Nat.chineseRemainder horders 0 1
  have hk₁ : k.val ≡ 0 [MOD orderOf g] := k.property.1
  have hk₂ : k.val ≡ 1 [MOD orderOf h] := k.property.2
  have hgpow : g ^ k.val = 1 := by
    have hgpow' : g ^ k.val = g ^ 0 :=
      (pow_eq_pow_iff_modEq).2 hk₁
    simpa using hgpow'
  have hhpow : h ^ k.val = h := by
    simpa using (pow_eq_pow_iff_modEq).2 hk₂
  have hp : (g ^ k.val, h ^ k.val) ∈ N := by
    simpa using N.pow_mem hz k.val
  rw [hgpow, hhpow] at hp
  simpa using hp

/--
Every subgroup of a direct product of finite groups of coprime orders is
the product of its coordinate projections. Normality is not needed.
-/
theorem subgroup_eq_prod_of_coprime_card
    {G H : Type*} [Group G] [Group H] [Fintype G] [Fintype H]
    (N : Subgroup (G × H))
    (hcop : Nat.Coprime (Fintype.card G) (Fintype.card H)) :
    N =
      (Subgroup.map (MonoidHom.fst G H) N).prod
        (Subgroup.map (MonoidHom.snd G H) N) := by
  apply le_antisymm
  · intro z hz
    rcases z with ⟨g, h⟩
    apply (Subgroup.mem_prod).2
    constructor
    · exact (Subgroup.mem_map).2 ⟨(g, h), hz, rfl⟩
    · exact (Subgroup.mem_map).2 ⟨(g, h), hz, rfl⟩
  · intro z hz
    rcases z with ⟨g, h⟩
    rcases (Subgroup.mem_prod).1 hz with ⟨hg, hh⟩
    rcases (Subgroup.mem_map).1 hg with ⟨x, hx, hxg⟩
    rcases x with ⟨x₁, x₂⟩
    have hx₁ : x₁ = g := by simpa using hxg
    subst x₁
    rcases (Subgroup.mem_map).1 hh with ⟨y, hy, hyy⟩
    rcases y with ⟨y₁, y₂⟩
    have hy₂ : y₂ = h := by simpa using hyy
    subst y₂
    have h₁ : (g, 1) ∈ N := firstAxis_mem_of_mem N hcop hx
    have h₂ : (1, h) ∈ N := secondAxis_mem_of_mem N hcop hy
    have hmul : (g, 1) * (1, h) ∈ N := N.mul_mem h₁ h₂
    simpa using hmul

end Leinster
