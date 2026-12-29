import Mathlib

namespace CasasAlvero.ObservabilityCertificate
variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
variable [FiniteDimensional K V]

/-- Any sequence of vectors in finite dimension has a first dependent
prefix; its final vector lies in the preceding independent span. -/
theorem exists_dependent_prefix (r : ℕ → V) :
    ∃ s : ℕ, s ≤ Module.finrank K V ∧
      LinearIndependent K (fun i : Fin s => r (i:ℕ)) ∧
      r s ∈ Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ))) := by
  classical
  by_contra! hnone
  have hind : ∀ s : ℕ, s ≤ Module.finrank K V+1 →
      LinearIndependent K (fun i : Fin s => r (i:ℕ)) := by
    intro s
    induction s with
    | zero =>
      intro _
      exact linearIndependent_empty_type
    | succ s ih =>
      intro hsd
      have hpre := ih (by omega)
      apply linearIndependent_finSucc'.mpr
      constructor
      · change LinearIndependent K (fun i : Fin s => r (Fin.init id i : ℕ))
        simpa only [Fin.init, id_eq, Fin.val_castSucc] using hpre
      · change r s ∉ Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ)))
        exact hnone s (by omega) hpre
  have h := (hind (Module.finrank K V+1) (by omega)).fintype_card_le_finrank
  simp at h

/-- A finite linearly independent semilinear orbit span is invariant as
soon as the next iterate lies in the span. This is the generic row-space
step of the tensor observability proof. -/
theorem orbit_span_map_eq (σ : K ≃+* K) [RingHomSurjective σ.toRingHom] (T : V →ₛₗ[σ.toRingHom] V)
    (hT : Function.Injective T) (r : ℕ → V) (s : ℕ)
    (hstep : ∀ j, T (r j) = r (j+1))
    (hLI : LinearIndependent K (fun i : Fin s => r (i:ℕ)))
    (hlast : r s ∈ Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ)))) :
    (Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ)))).map T =
      Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ))) := by
  have hLI' : LinearIndependent K (fun i : Fin s => r ((i:ℕ)+1)) := by
    have h := hLI.map_of_surjective_injectiveₛ σ T.toAddMonoidHom σ.surjective hT
      (fun c v => T.map_smulₛₗ c v)
    have he : (T.toAddMonoidHom ∘ fun i : Fin s => r (i:ℕ)) =
        (fun i : Fin s => r ((i:ℕ)+1)) := by
      funext i
      exact hstep i
    rw [he] at h
    exact h
  have hle : Submodule.span K (Set.range (fun i : Fin s => r ((i:ℕ)+1))) ≤
      Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ))) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i,rfl⟩
    by_cases h : (i:ℕ)+1<s
    · exact Submodule.subset_span ⟨⟨(i:ℕ)+1,h⟩,rfl⟩
    · have he : (i:ℕ)+1=s := by omega
      change r ((i:ℕ)+1) ∈ _
      rw [he]
      exact hlast
  have heq := Submodule.eq_of_le_of_finrank_le hle (by
    rw [finrank_span_eq_card hLI, finrank_span_eq_card hLI'])
  rw [Submodule.map_span]
  have himg : (⇑T) '' Set.range (fun i : Fin s => r (i:ℕ)) =
      Set.range (fun i : Fin s => r ((i:ℕ)+1)) := by
    ext w
    constructor
    · rintro ⟨u, ⟨i,rfl⟩, rfl⟩
      exact ⟨i,(hstep i).symm⟩
    · rintro ⟨i,rfl⟩
      exact ⟨r i,⟨i,rfl⟩,hstep i⟩
  rw [himg]
  exact heq

/-- Invariance and injectivity give backward membership, which is the
part needed for the backward observation row. -/
theorem mem_of_map_mem_orbit_span (σ : K ≃+* K) [RingHomSurjective σ.toRingHom] (T : V →ₛₗ[σ.toRingHom] V)
    (hT : Function.Injective T) (r : ℕ → V) (s : ℕ)
    (hstep : ∀ j, T (r j) = r (j+1))
    (hLI : LinearIndependent K (fun i : Fin s => r (i:ℕ)))
    (hlast : r s ∈ Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ))))
    (w : V) (hw : T w ∈ Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ)))) :
    w ∈ Submodule.span K (Set.range (fun i : Fin s => r (i:ℕ))) := by
  rw [← orbit_span_map_eq σ T hT r s hstep hLI hlast] at hw
  obtain ⟨v, hv, he⟩ := Submodule.mem_map.mp hw
  exact hT he ▸ hv

#print axioms exists_dependent_prefix
#print axioms orbit_span_map_eq
#print axioms mem_of_map_mem_orbit_span
end CasasAlvero.ObservabilityCertificate
