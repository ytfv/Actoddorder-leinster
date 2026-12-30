import Mathlib

/-! Kernel certificates for the auxiliary Shalom–Willis bounded-denominator
question. These are abstract finite-orbit and transporter lemmas, not a
resolution of Springer 19.79. -/

namespace Springer.FiniteTransporters

variable {G X : Type*} [Group G] [MulAction G X]

/-- One step from a finite collection of states along any of finitely
many cyclic factors still has finitely many reachable states. -/
def step (A : Finset G) (S : Set X) : Set X :=
  {y | ∃ a ∈ A, ∃ x ∈ S, ∃ n : ℤ, a ^ n • x = y}

theorem finite_step (A : Finset G) (S : Set X) (hS : S.Finite)
    (hfin : ∀ a ∈ A, ∀ x : X, (Set.range fun n : ℤ => a ^ n • x).Finite) :
    (step A S).Finite := by
  classical
  have heq : step A S =
      ⋃ a ∈ (A : Set G), ⋃ x ∈ S, Set.range (fun n : ℤ => a ^ n • x) := by
    ext y
    simp [step]
  rw [heq]
  exact A.finite_toSet.biUnion (fun a ha =>
    hS.biUnion (fun x hx => hfin a ha x))

/-- Even when ambient coset space is infinite, bounded-length paths
using finitely many locally finite cyclic actions visit finitely many states. -/
def reachable (A : Finset G) (o : X) : ℕ → Set X
  | 0 => {o}
  | k + 1 => reachable A o k ∪ step A (reachable A o k)

theorem finite_reachable (A : Finset G) (o : X)
    (hfin : ∀ a ∈ A, ∀ x : X, (Set.range fun n : ℤ => a ^ n • x).Finite)
    (k : ℕ) : (reachable A o k).Finite := by
  induction k with
  | zero => simp [reachable]
  | succ k ih =>
    exact ih.union (finite_step A _ ih hfin)

/-- A representative of a state and an individual transporter correct
the step into the stabilizer of the base point. -/
theorem corrected_step (o : X) (r : X → G)
    (hr : ∀ x, r x • o = x) {a : G} {x y : X} {n : ℤ}
    (h : a ^ n • x = y) :
    ((r y)⁻¹ * a ^ n * r x) • o = o := by
  rw [mul_smul, hr, mul_smul, h]
  calc
    (r y)⁻¹ • y = (r y)⁻¹ • (r y • o) :=
      congrArg (fun z : X => (r y)⁻¹ • z) (hr y).symm
    _ = o := inv_smul_smul _ _

/-- For a fixed transition x→y by powers of a, correction lies in
one cyclic coset: the difference with a chosen transporter is a
conjugated power fixing the basepoint. -/
theorem corrected_step_factor (o : X) (r : X → G)
    (hr : ∀ x, r x • o = x) {a : G} {x y : X} {n m : ℤ}
    (hn : a ^ n • x = y) (hm : a ^ m • x = y) :
    ((r x)⁻¹ * a ^ (n - m) * r x) • o = o ∧
      (r y)⁻¹ * a ^ n * r x =
        ((r y)⁻¹ * a ^ m * r x) * ((r x)⁻¹ * a ^ (n - m) * r x) := by
  constructor
  · have hpow : a ^ (n - m) = (a ^ m)⁻¹ * a ^ n := by
      rw [← zpow_neg, ← zpow_add]
      congr 1 <;> omega
    rw [hpow]
    simp only [mul_smul]
    rw [hr, hn]
    have hx : (a ^ m)⁻¹ • y = x := by
      calc
        _ = (a ^ m)⁻¹ • (a ^ m • x) :=
          congrArg (fun z : X => (a ^ m)⁻¹ • z) hm.symm
        _ = x := inv_smul_smul _ _
    rw [hx]
    calc
      (r x)⁻¹ • x = (r x)⁻¹ • (r x • o) :=
        congrArg (fun z : X => (r x)⁻¹ • z) (hr x).symm
      _ = o := inv_smul_smul _ _
  · have hpow : a ^ m * a ^ (n-m) = a ^ n := by
      rw [← zpow_add]
      congr 1 <;> omega
    calc
      _ = (r y)⁻¹ * (a ^ m * a ^ (n-m)) * r x := by rw [hpow]
      _ = _ := by group

/-- Telescoping for corrected steps, in the orientation of a left action. -/
theorem correction_mul (r s t a b : G) :
    (t⁻¹ * b * s) * (s⁻¹ * a * r) = t⁻¹ * (b * a) * r := by
  group

/-- Pigeonhole bound for a finite target covered by bounded products
of power factors with a common exponent bound.  This applies to
finite wreath quotients once their exponent and order are identified. -/
theorem finite_power_cover_card_le {F : Type*} [Group F] [Fintype F]
    (d e : ℕ) (f : (Fin d → Fin e) → F) (h : Function.Surjective f) :
    Fintype.card F ≤ e ^ d := by
  have hc := Fintype.card_le_of_surjective f h
  simpa using hc

/-- The elementary numerical contradiction behind the finite wreath
family of order p^(p^k+k) and exponent at most p^(k+1). -/
theorem wreath_exponent_obstruction (p k d : ℕ) (hp : 1 < p)
    (h : d * (k + 1) < p ^ k + k) :
    ¬ p ^ (p ^ k + k) ≤ (p ^ (k+1)) ^ d := by
  rw [← pow_mul]
  have he : (k+1)*d < p^k+k := by simpa [Nat.mul_comm] using h
  exact not_le_of_gt (Nat.pow_lt_pow_right hp he)

#print axioms finite_step
#print axioms finite_reachable
#print axioms corrected_step
#print axioms corrected_step_factor
#print axioms correction_mul
#print axioms finite_power_cover_card_le
#print axioms wreath_exponent_obstruction


/-- Products of at most k powers from a finite alphabet, in left-extension order. -/
def words (A : Finset G) : ℕ → Set G
  | 0 => {1}
  | k+1 => words A k ∪ {g | ∃ a ∈ A, ∃ n : ℤ, ∃ h ∈ words A k, g = a ^ n * h}

theorem words_extend (A : Finset G) {k : ℕ} {a h : G}
    (ha : a ∈ A) (hh : h ∈ words A k) (n : ℤ) :
    a ^ n * h ∈ words A (k+1) :=
  Or.inr ⟨a, ha, n, h, hh, rfl⟩

theorem words_mono (A : Finset G) {i j : ℕ} (hij : i ≤ j) :
    words A i ⊆ words A j := by
  induction hij with
  | refl => exact Set.Subset.rfl
  | step h ih => exact ih.trans (fun _ h => Or.inl h)

theorem reachable_mono (A : Finset G) (o : X) {i j : ℕ} (hij : i ≤ j) :
    reachable A o i ⊆ reachable A o j := by
  induction hij with
  | refl => exact Set.Subset.rfl
  | step h ih => exact ih.trans (fun _ h => Or.inl h)

theorem word_reaches (A : Finset G) (o : X) {k : ℕ} {g : G}
    (hg : g ∈ words A k) : g • o ∈ reachable A o k := by
  induction k generalizing g with
  | zero =>
    have he : g = 1 := hg
    simp [he, reachable]
  | succ k ih =>
    rcases hg with h | ⟨a, ha, n, h, hh, rfl⟩
    · exact Or.inl (ih h)
    · exact Or.inr ⟨a, ha, h • o, ih hh, n, by rw [mul_smul]⟩

/-- For each label and ordered pair of states, all corrected
transporters belong to a cyclic coset inside the base stabilizer. -/
theorem transition_cyclic_coset (o : X) (r : X → G) (hr : ∀ x, r x • o = x)
    (a : G) (x y : X) :
    ∃ c b : G, c • o = o ∧ b • o = o ∧
      ∀ n : ℤ, a ^ n • x = y →
        ∃ z : ℤ, (r y)⁻¹ * a ^ n * r x = c * b ^ z := by
  by_cases hex : ∃ m : ℤ, a ^ m • x = y
  · obtain ⟨m, hm⟩ := hex
    let K : Subgroup G := MulAction.stabilizer G o ⊓ Subgroup.zpowers ((r x)⁻¹ * a * r x)
    have hc : IsCyclic K := Subgroup.isCyclic_of_le (show K ≤
      Subgroup.zpowers ((r x)⁻¹ * a * r x) from inf_le_right)
    obtain ⟨b, hb⟩ := (Subgroup.isCyclic_iff_exists_zpowers_eq K).mp hc
    have hbK : b ∈ K := hb ▸ Subgroup.mem_zpowers b
    refine ⟨(r y)⁻¹ * a ^ m * r x, b, corrected_step o r hr hm, hbK.1, ?_⟩
    intro n hn
    obtain ⟨hfix, hfac⟩ := corrected_step_factor o r hr hn hm
    have hK : (r x)⁻¹ * a ^ (n-m) * r x ∈ K := by
      refine ⟨hfix, ?_⟩
      apply Subgroup.mem_zpowers_iff.mpr
      refine ⟨n-m, ?_⟩
      have hh := map_zpow (MulAut.conj (r x)⁻¹) a (n-m)
      simpa [MulAut.conj_apply] using hh.symm
    rw [← hb] at hK
    obtain ⟨z, hz⟩ := Subgroup.mem_zpowers_iff.mp hK
    exact ⟨z, hfac.trans (congrArg (fun v => ((r y)⁻¹ * a ^ m * r x) * v) hz.symm)⟩
  · refine ⟨1, 1, one_smul _ _, one_smul _ _, ?_⟩
    intro n hn
    exact False.elim (hex ⟨n, hn⟩)

/-- Abstract relative bounded-width lemma. If each alphabet element
has finite cyclic orbits, then stabilizer words of bounded ambient
width have bounded width over a finite alphabet *inside the stabilizer*.
No assumption that the whole action has finite degree is imposed. -/
theorem relative_bounded_width (A : Finset G) (o : X) (r : X → G)
    (hr : ∀ x, r x • o = x) (hro : r o = 1)
    (hfin : ∀ a ∈ A, ∀ x : X, (Set.range fun n : ℤ => a ^ n • x).Finite)
    (M : ℕ) :
    ∃ B : Finset G, (∀ b ∈ B, b • o = o) ∧
      ∀ g ∈ words A M, g • o = o → g ∈ words B (2*M) := by
  classical
  let D := (finite_reachable A o hfin M).toFinset
  have hD : ∀ x, x ∈ D ↔ x ∈ reachable A o M := by
    intro x
    exact Set.Finite.mem_toFinset (finite_reachable A o hfin M)
  let T := A ×ˢ (D ×ˢ D)
  have htr : ∀ t : G × X × X, ∃ c b : G, c • o = o ∧ b • o = o ∧
      ∀ n : ℤ, t.1 ^ n • t.2.1 = t.2.2 →
        ∃ z : ℤ, (r t.2.2)⁻¹ * t.1 ^ n * r t.2.1 = c * b ^ z :=
    fun t => transition_cyclic_coset o r hr t.1 t.2.1 t.2.2
  choose c b hc hb hfac using htr
  let B := T.image c ∪ T.image b
  refine ⟨B, ?_, ?_⟩
  · intro v hv
    rcases Finset.mem_union.mp hv with hv | hv
    · obtain ⟨t, ht, rfl⟩ := Finset.mem_image.mp hv
      exact hc t
    · obtain ⟨t, ht, rfl⟩ := Finset.mem_image.mp hv
      exact hb t
  have hind : ∀ k ≤ M, ∀ g ∈ words A k,
      (r (g • o))⁻¹ * g ∈ words B (2*k) := by
    intro k
    induction k with
    | zero =>
      intro hk g hg
      have he : g = 1 := hg
      simp [he, hro, words]
    | succ k ih =>
      intro hk g hg
      have hkM : k ≤ M := by omega
      rcases hg with hg | ⟨a, ha, n, h, hh, rfl⟩
      · exact words_mono B (by omega) (ih hkM g hg)
      · let x := h • o
        let y := (a ^ n * h) • o
        let t : G × X × X := (a, x, y)
        have hx : x ∈ D := (hD x).2 (reachable_mono A o hkM (word_reaches A o hh))
        have hy : y ∈ D := (hD y).2 (reachable_mono A o hk
          (word_reaches A o (words_extend A ha hh n)))
        have ht : t ∈ T := by simp [t, T, ha, hx, hy]
        have hcy : c t ∈ B := Finset.mem_union.mpr
          (Or.inl (Finset.mem_image.mpr ⟨t, ht, rfl⟩))
        have hby : b t ∈ B := Finset.mem_union.mpr
          (Or.inr (Finset.mem_image.mpr ⟨t, ht, rfl⟩))
        have htransition : t.1 ^ n • t.2.1 = t.2.2 := by simp [t, x, y, mul_smul]
        obtain ⟨z, hz⟩ := hfac t n htransition
        have hi := ih hkM h hh
        have hstep := words_extend B hby hi z
        have hstep' := words_extend B hcy hstep (1 : ℤ)
        have heq : (r y)⁻¹ * (a ^ n * h) =
            (c t) ^ (1 : ℤ) * (b t ^ z * ((r x)⁻¹ * h)) := by
          have h0 : (r y)⁻¹ * a ^ n * r x = c t * b t ^ z := hz
          calc
            _ = ((r y)⁻¹ * a ^ n * r x) * ((r x)⁻¹ * h) := by group
            _ = _ := by rw [h0, zpow_one, mul_assoc]
        rw [show 2*(k+1) = 2*k+1+1 by omega]
        change (r y)⁻¹ * (a ^ n * h) ∈ _
        rw [heq]
        exact hstep'
  intro g hg hfix
  simpa [hfix, hro] using hind M le_rfl g hg

#print axioms words_extend
#print axioms words_mono
#print axioms reachable_mono
#print axioms word_reaches
#print axioms transition_cyclic_coset
#print axioms relative_bounded_width


/-- The relative theorem as an actual bounded-width cover of the
stabilizer group, not merely a collection of ambient words. -/
theorem stabilizer_bounded_width (A : Finset G) (o : X) (r : X → G)
    (hr : ∀ x, r x • o = x) (hro : r o = 1)
    (hfin : ∀ a ∈ A, ∀ x : X, (Set.range fun n : ℤ => a ^ n • x).Finite)
    (M : ℕ) (hcover : ∀ g : G, g • o = o → g ∈ words A M) :
    ∃ C : Finset (MulAction.stabilizer G o),
      ∀ g : MulAction.stabilizer G o, g ∈ words C (2*M) := by
  classical
  obtain ⟨B, hB, hwidth⟩ := relative_bounded_width A o r hr hro hfin M
  let H := MulAction.stabilizer G o
  let C : Finset H := B.attach.image (fun b => ⟨b.val, hB b.val b.property⟩)
  have hC : ∀ b ∈ B, ∃ u : H, u ∈ C ∧ (u : G) = b := by
    intro b hb
    refine ⟨⟨b, hB b hb⟩, ?_, rfl⟩
    exact Finset.mem_image.mpr ⟨⟨b, hb⟩, Finset.mem_attach _ _, rfl⟩
  have hlift : ∀ k g, g ∈ words B k → ∃ u : H, u ∈ words C k ∧ (u : G) = g := by
    intro k
    induction k with
    | zero =>
      intro g hg
      have hg' : g = 1 := hg
      exact ⟨1, by simp [words], by simpa using hg'.symm⟩
    | succ k ih =>
      intro g hg
      rcases hg with hg | ⟨b, hb, n, v, hv, rfl⟩
      · obtain ⟨u, hu, hgu⟩ := ih g hg
        exact ⟨u, Or.inl hu, hgu⟩
      · obtain ⟨u, hu, hub⟩ := hC b hb
        obtain ⟨w, hw, hwv⟩ := ih v hv
        refine ⟨u ^ n * w, words_extend C hu hw n, ?_⟩
        simp [hub, hwv]
  refine ⟨C, ?_⟩
  intro g
  have hg : (g : G) • o = o := g.property
  obtain ⟨u, hu, heq⟩ := hlift (2*M) (g : G) (hwidth _ (hcover _ hg) hg)
  have h : u = g := Subtype.ext heq
  exact h ▸ hu

/-- Cardinal bound for every finite quotient of a bounded-width group.
At each word position there are at most 1 + |A| e choices (including
a padded empty position), if all target elements have e-th power 1. -/
theorem finite_quotient_card_le {F : Type*} [Group F] [Fintype F]
    (A : Finset G) (M e : ℕ) (he : 0 < e)
    (hcover : ∀ g : G, g ∈ words A M)
    (f : G →* F) (hsurj : Function.Surjective f)
    (hexp : ∀ x : F, x ^ e = 1) :
    Fintype.card F ≤ (1 + A.card*e)^M := by
  classical
  let val : Option (↥A × Fin e) → F
    | none => 1
    | some q => f q.1.val ^ q.2.val
  have hdecode : ∀ k g, g ∈ words A k →
      ∃ xs : Fin k → Option (↥A × Fin e),
        (List.ofFn (fun i => val (xs i))).prod = f g := by
    intro k
    induction k with
    | zero =>
      intro g hg
      have hg' : g = 1 := hg
      exact ⟨fun i => Fin.elim0 i, by simp [hg']⟩
    | succ k ih =>
      intro g hg
      rcases hg with hg | ⟨a, ha, n, h, hh, rfl⟩
      · obtain ⟨xs, hxs⟩ := ih g hg
        refine ⟨Fin.cons none xs, ?_⟩
        simp [List.ofFn_cons, val, hxs]
      · obtain ⟨xs, hxs⟩ := ih h hh
        have hdvd : orderOf (f a) ∣ e :=
          orderOf_dvd_iff_pow_eq_one.mpr (hexp (f a))
        have hle := Nat.le_of_dvd he hdvd
        have hmem : f a ^ n ∈ Subgroup.zpowers (f a) :=
          Subgroup.mem_zpowers_iff.mpr ⟨n, rfl⟩
        obtain ⟨j, hj, hpow⟩ := Finset.mem_image.mp
          (mem_zpowers_iff_mem_range_orderOf.mp hmem)
        have hj' : j < e := lt_of_lt_of_le (Finset.mem_range.mp hj) hle
        refine ⟨Fin.cons (some (⟨a, ha⟩, ⟨j, hj'⟩)) xs, ?_⟩
        simp [List.ofFn_cons, val, hxs, hpow]
  let decode : (Fin M → Option (↥A × Fin e)) → F :=
    fun xs => (List.ofFn (fun i => val (xs i))).prod
  have hd : Function.Surjective decode := by
    intro y
    obtain ⟨g, rfl⟩ := hsurj y
    exact hdecode M g (hcover g)
  have hc := Fintype.card_le_of_surjective decode hd
  simpa [Nat.add_comm] using hc

/-- Arbitrary finite-quotient families whose cardinals beat every fixed
polynomial of their exponent rule out bounded cyclic width. -/
theorem unbounded_finite_quotient_obstruction
    (hlarge : ∀ b d : ℕ, ∃ (F : Type) (s : Group F) (t : Fintype F)
      (f : G →* F) (e : ℕ), 0 < e ∧ Function.Surjective f ∧
        (∀ x : F, x ^ e = 1) ∧ (1+b*e)^d < @Fintype.card F t) :
    ¬ ∃ (A : Finset G) (M : ℕ), ∀ g : G, g ∈ words A M := by
  rintro ⟨A, M, hcover⟩
  obtain ⟨F, s, t, f, e, he, hsurj, hexp, hbig⟩ := hlarge A.card M
  exact (not_lt_of_ge (finite_quotient_card_le A M e he hcover f hsurj hexp)) hbig

#print axioms stabilizer_bounded_width
#print axioms finite_quotient_card_le
#print axioms unbounded_finite_quotient_obstruction


/-- Abstract negative bounded-denominator theorem. A transitive action
with finite cyclic orbits cannot cover its base stabilizer by bounded
ambient words if the stabilizer has finite quotients growing faster than
every fixed polynomial in the exponent. -/
theorem ambient_width_impossible (A : Finset G) (o : X) (r : X → G)
    (hr : ∀ x, r x • o = x) (hro : r o = 1)
    (hfin : ∀ a ∈ A, ∀ x : X, (Set.range fun n : ℤ => a ^ n • x).Finite)
    (M : ℕ)
    (hlarge : ∀ b d : ℕ, ∃ (F : Type) (_s : Group F) (t : Fintype F)
      (f : MulAction.stabilizer G o →* F) (e : ℕ), 0 < e ∧
        Function.Surjective f ∧ (∀ x : F, x ^ e = 1) ∧
        (1+b*e)^d < @Fintype.card F t) :
    ¬ ∀ g : G, g • o = o → g ∈ words A M := by
  intro hcover
  obtain ⟨C, hC⟩ := stabilizer_bounded_width A o r hr hro hfin M hcover
  exact unbounded_finite_quotient_obstruction hlarge ⟨C, 2*M, hC⟩

#print axioms ambient_width_impossible

end Springer.FiniteTransporters
