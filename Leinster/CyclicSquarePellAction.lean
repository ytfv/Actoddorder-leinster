import Leinster.CyclicSquarePell

/-!
# A nontrivial cube root of unity from the Pell family

For every nontrivial Pell parameter r^2+r+1=3s^2, the residue of r
modulo s^2 is a unit of order three. This gives an explicit order-three
automorphism of the cyclic kernel C_(s^2), the key ingredient for a
semidirect-product core of order r^2+r+1.
-/

namespace Leinster

/-- The Pell family shifted past its trivial initial term. -/
def cyclicSquarePellRPos (n : ℕ) : ℕ :=
  cyclicSquarePellR (n + 1)

/-- The positive square-root parameter for the core order. -/
def cyclicSquarePellSPos (n : ℕ) : ℕ :=
  cyclicSquarePellS (n + 1)

/-- The modulus on which the Pell scalar acts. -/
def cyclicSquarePellModulus (n : ℕ) : ℕ :=
  cyclicSquarePellSPos n ^ 2

/-- The second Pell coordinate is strictly increasing. -/
theorem cyclicSquarePellS_succ_lt (n : ℕ) :
    cyclicSquarePellS n < cyclicSquarePellS (n + 1) := by
  have hp := cyclicSquarePellPair_pos n
  have hr : 0 < (cyclicSquarePellPair n).1 := by
    simpa [cyclicSquarePellR] using hp.1
  have hs : 0 < (cyclicSquarePellPair n).2 := by
    simpa [cyclicSquarePellS] using hp.2
  simp only [cyclicSquarePellS, cyclicSquarePellPair]
  nlinarith [hr, hs]

/-- The second Pell coordinate is strictly monotone. -/
theorem cyclicSquarePellS_strictMono :
    StrictMono cyclicSquarePellS :=
  strictMono_nat_of_lt_succ cyclicSquarePellS_succ_lt

/-- The shifted square-root parameter is at least two. -/
theorem cyclicSquarePellSPos_ge_two (n : ℕ) :
    2 ≤ cyclicSquarePellSPos n := by
  have h := cyclicSquarePellS_strictMono (show 0 < n + 1 by omega)
  norm_num [cyclicSquarePellS, cyclicSquarePellPair] at h ⊢
  omega

/-- The Pell modulus is greater than three. -/
theorem cyclicSquarePellModulus_gt_three (n : ℕ) :
    3 < cyclicSquarePellModulus n := by
  have hs := cyclicSquarePellSPos_ge_two n
  simp [cyclicSquarePellModulus]
  nlinarith

/-- The Pell modulus divides r^2+r+1. -/
theorem cyclicSquarePellModulus_dvd_poly (n : ℕ) :
    cyclicSquarePellModulus n ∣
      cyclicSquarePellRPos n ^ 2 + cyclicSquarePellRPos n + 1 := by
  refine ⟨3, ?_⟩
  simp only [cyclicSquarePellModulus, cyclicSquarePellRPos,
    cyclicSquarePellSPos]
  rw [cyclicSquarePell_identity]
  ring

/-- The Pell scalar has cube one modulo the square-root modulus. -/
theorem cyclicSquarePellScalar_cube (n : ℕ) :
    (cyclicSquarePellRPos n :
      ZMod (cyclicSquarePellModulus n)) ^ 3 = 1 := by
  have hdiv := cyclicSquarePellModulus_dvd_poly n
  have hpoly :
      ((cyclicSquarePellRPos n ^ 2 +
          cyclicSquarePellRPos n + 1 : ℕ) :
          ZMod (cyclicSquarePellModulus n)) = 0 :=
    (ZMod.natCast_eq_zero_iff _ _).2 hdiv
  have hpoly' :
      (cyclicSquarePellRPos n :
          ZMod (cyclicSquarePellModulus n)) ^ 2 +
        (cyclicSquarePellRPos n :
          ZMod (cyclicSquarePellModulus n)) + 1 = 0 := by
    norm_cast at hpoly
    exact hpoly
  have hfactor :
      (cyclicSquarePellRPos n :
          ZMod (cyclicSquarePellModulus n)) ^ 3 - 1 =
        ((cyclicSquarePellRPos n :
            ZMod (cyclicSquarePellModulus n)) - 1) *
          ((cyclicSquarePellRPos n :
              ZMod (cyclicSquarePellModulus n)) ^ 2 +
            (cyclicSquarePellRPos n :
              ZMod (cyclicSquarePellModulus n)) + 1) := by
    ring
  rw [hpoly'] at hfactor
  exact sub_eq_zero.mp (by simpa using hfactor)

/-- The Pell scalar is a unit modulo the square-root modulus. -/
def cyclicSquarePellScalarUnit (n : ℕ) :
    (ZMod (cyclicSquarePellModulus n))ˣ where
  val := (cyclicSquarePellRPos n :
    ZMod (cyclicSquarePellModulus n))
  inv := (cyclicSquarePellRPos n :
    ZMod (cyclicSquarePellModulus n)) ^ 2
  val_inv := by
    calc
      (cyclicSquarePellRPos n :
          ZMod (cyclicSquarePellModulus n)) *
          (cyclicSquarePellRPos n :
            ZMod (cyclicSquarePellModulus n)) ^ 2 =
          (cyclicSquarePellRPos n :
            ZMod (cyclicSquarePellModulus n)) ^ 3 := by ring
      _ = 1 := cyclicSquarePellScalar_cube n
  inv_val := by
    calc
      (cyclicSquarePellRPos n :
          ZMod (cyclicSquarePellModulus n)) ^ 2 *
          (cyclicSquarePellRPos n :
            ZMod (cyclicSquarePellModulus n)) =
          (cyclicSquarePellRPos n :
            ZMod (cyclicSquarePellModulus n)) ^ 3 := by ring
      _ = 1 := cyclicSquarePellScalar_cube n

/-- The scalar unit has cube one. -/
theorem cyclicSquarePellScalarUnit_cube (n : ℕ) :
    cyclicSquarePellScalarUnit n ^ 3 = 1 := by
  apply Units.ext
  exact cyclicSquarePellScalar_cube n

/--
The scalar unit is nontrivial. If it were one, the modulus s^2 would
divide three, contradicting s^2>3 and r^2+r+1=3s^2.
-/
theorem cyclicSquarePellScalarUnit_ne_one (n : ℕ) :
    cyclicSquarePellScalarUnit n ≠ 1 := by
  intro h
  let m := cyclicSquarePellModulus n
  let r := cyclicSquarePellRPos n
  have hm : 3 < m := by
    simpa [m] using cyclicSquarePellModulus_gt_three n
  have hv : (r : ZMod m) = 1 := by
    simpa [cyclicSquarePellScalarUnit, m, r] using
      congrArg Units.val h
  have hval := congrArg ZMod.val hv
  have hmod : r % m = 1 := by
    simpa [ZMod.val_natCast, Nat.mod_eq_of_lt (by omega : 1 < m)] using hval
  let k := r / m
  have hr : r = m * k + 1 := by
    have hdiv := Nat.mod_add_div r m
    dsimp [k] at hdiv
    omega
  have hpolydiv : m ∣ r ^ 2 + r + 1 := by
    simpa [m, r, cyclicSquarePellModulus_dvd_poly] using
      cyclicSquarePellModulus_dvd_poly n
  have hdiv' : m ∣ m * (m * k ^ 2 + 3 * k) + 3 := by
    have hh := hpolydiv
    rw [hr] at hh
    convert hh using 1 <;> ring
  have hdiv3 : m ∣ 3 := by
    apply (dvd_add_iff_left (dvd_mul_right m (m * k ^ 2 + 3 * k))).mp
    exact hdiv'
  have hmle : m ≤ 3 := Nat.le_of_dvd (by norm_num) hdiv3
  omega


/-- Multiplication by the Pell unit as an additive automorphism. -/
def cyclicSquarePellScalarAddEquiv (n : ℕ) :
    ZMod (cyclicSquarePellModulus n) ≃+
      ZMod (cyclicSquarePellModulus n) where
  toFun x := (cyclicSquarePellScalarUnit n : ZMod (cyclicSquarePellModulus n)) * x
  invFun x :=
    ((cyclicSquarePellScalarUnit n)⁻¹ :
      ZMod (cyclicSquarePellModulus n)ˣ) * x
  left_inv x := by
    simp [mul_assoc]
  right_inv x := by
    simp [mul_assoc]
  map_add' x y := by
    simp [mul_add]

/-- The additive automorphism has order dividing three. -/
theorem cyclicSquarePellScalarAddEquiv_cube (n : ℕ) :
    cyclicSquarePellScalarAddEquiv n ^ 3 = 1 := by
  ext x
  simp [cyclicSquarePellScalarAddEquiv, mul_assoc,
    cyclicSquarePellScalarUnit_cube]

/-- The additive automorphism is nontrivial. -/
theorem cyclicSquarePellScalarAddEquiv_ne_one (n : ℕ) :
    cyclicSquarePellScalarAddEquiv n ≠ 1 := by
  intro h
  have h1 := congrArg (fun f => f (1 : ZMod (cyclicSquarePellModulus n))) h
  have hr :
      (cyclicSquarePellRPos n :
        ZMod (cyclicSquarePellModulus n)) = 1 := by
    simpa [cyclicSquarePellScalarAddEquiv] using h1
  have hu : cyclicSquarePellScalarUnit n = 1 := by
    apply Units.ext
    exact hr
  exact cyclicSquarePellScalarUnit_ne_one n hu

/-- The corresponding multiplicative automorphism of the additive cyclic group. -/
def cyclicSquarePellScalarMulAut (n : ℕ) :
    MulAut (Multiplicative (ZMod (cyclicSquarePellModulus n))) :=
  (cyclicSquarePellScalarAddEquiv n).toMultiplicative

/-- The multiplicative automorphism has cube one. -/
theorem cyclicSquarePellScalarMulAut_cube (n : ℕ) :
    cyclicSquarePellScalarMulAut n ^ 3 = 1 := by
  ext x
  change Multiplicative.ofAdd
    ((cyclicSquarePellScalarUnit n : ZMod (cyclicSquarePellModulus n)) ^ 3 *
      Multiplicative.toAdd x) = x
  rw [cyclicSquarePellScalarUnit_cube]
  simp

/-- The multiplicative automorphism is nontrivial. -/
theorem cyclicSquarePellScalarMulAut_ne_one (n : ℕ) :
    cyclicSquarePellScalarMulAut n ≠ 1 := by
  intro h
  have h1 := congrArg
    (fun f : MulAut (Multiplicative (ZMod (cyclicSquarePellModulus n))) =>
      f (Multiplicative.ofAdd (1 : ZMod (cyclicSquarePellModulus n)))) h
  have hr :
      (cyclicSquarePellRPos n :
        ZMod (cyclicSquarePellModulus n)) = 1 := by
    have h2 := congrArg Multiplicative.toAdd h1
    simpa [cyclicSquarePellScalarMulAut, cyclicSquarePellScalarAddEquiv] using h2
  have hu : cyclicSquarePellScalarUnit n = 1 := by
    apply Units.ext
    exact hr
  exact cyclicSquarePellScalarUnit_ne_one n hu


/-- The scalar automorphism has exact order three. -/
theorem cyclicSquarePellScalarMulAut_orderOf (n : ℕ) :
    orderOf (cyclicSquarePellScalarMulAut n) = 3 := by
  have hdiv : orderOf (cyclicSquarePellScalarMulAut n) ∣ 3 :=
    orderOf_dvd_of_pow_eq_one (cyclicSquarePellScalarMulAut_cube n)
  have hne : orderOf (cyclicSquarePellScalarMulAut n) ≠ 1 := by
    intro h
    apply cyclicSquarePellScalarMulAut_ne_one n
    exact (orderOf_eq_one_iff.mp h)
  rcases (Nat.dvd_prime (by norm_num : Nat.Prime 3)).mp hdiv with h1 | h3
  · exact (hne h1).elim
  · exact h3

/-- The order-three complement generated by the Pell scalar. -/
def cyclicSquarePellActionSubgroup (n : ℕ) :
    Subgroup (MulAut (Multiplicative (ZMod (cyclicSquarePellModulus n)))) :=
  Subgroup.zpowers (cyclicSquarePellScalarMulAut n)

/-- The action subgroup has order three. -/
theorem cyclicSquarePellActionSubgroup_card (n : ℕ) :
    Nat.card (cyclicSquarePellActionSubgroup n) = 3 := by
  simp [cyclicSquarePellActionSubgroup,
    cyclicSquarePellScalarMulAut_orderOf]

/--
The Pell semidirect-product core: a cyclic kernel of order s^2 with the
order-three scalar automorphism generated by r.
-/
abbrev cyclicSquarePellCore (n : ℕ) :=
  Multiplicative (ZMod (cyclicSquarePellModulus n)) ⋊[
    (cyclicSquarePellActionSubgroup n).subtype]
    (cyclicSquarePellActionSubgroup n)

/-- The Pell core has order 3s^2. -/
theorem cyclicSquarePellCore_card (n : ℕ) :
    Nat.card (cyclicSquarePellCore n) =
      3 * cyclicSquarePellModulus n := by
  simp [cyclicSquarePellCore, cyclicSquarePellActionSubgroup,
    cyclicSquarePellScalarMulAut_orderOf]

/-- The Pell core order is exactly r^2+r+1. -/
theorem cyclicSquarePellCore_order (n : ℕ) :
    Nat.card (cyclicSquarePellCore n) =
      cyclicSquarePellRPos n ^ 2 + cyclicSquarePellRPos n + 1 := by
  rw [cyclicSquarePellCore_card]
  simpa [cyclicSquarePellModulus, cyclicSquarePellSPos,
    cyclicSquarePellRPos] using
      (cyclicSquarePell_identity (n + 1)).symm


/--
The Pell identity forces r-1 to be coprime to s^2.  Indeed, a common
divisor of r-1 and s^2 divides both r^2+r+1 and (r-1)(r+2), hence
divides their difference 3; but s is 1 modulo 3.
-/
theorem cyclicSquarePellR_sub_one_coprime_modulus (n : ℕ) :
    Nat.Coprime (cyclicSquarePellRPos n - 1)
      (cyclicSquarePellModulus n) := by
  let r := cyclicSquarePellRPos n
  let s := cyclicSquarePellSPos n
  let d := Nat.gcd (r - 1) (s ^ 2)
  have hrpos : 1 ≤ r := by
    have hp := cyclicSquarePellPair_pos (n + 1)
    have hr : 0 < r := by
      simpa [r, cyclicSquarePellRPos, cyclicSquarePellR] using hp.1
    omega
  have hsmod : s % 3 = 1 := by
    simpa [s, cyclicSquarePellSPos, cyclicSquarePellS] using
      (cyclicSquarePellPair_mod_three (n + 1)).2
  have hident : r ^ 2 + r + 1 = 3 * s ^ 2 := by
    simpa [r, s, cyclicSquarePellRPos, cyclicSquarePellSPos,
      cyclicSquarePellR, cyclicSquarePellS] using
      cyclicSquarePell_identity (n + 1)
  have hdleft : d ∣ r - 1 := Nat.gcd_dvd_left _ _
  have hdright : d ∣ s ^ 2 := Nat.gcd_dvd_right _ _
  have hpoly : d ∣ r ^ 2 + r + 1 := by
    rw [hident]
    exact dvd_mul_of_dvd_right hdright 3
  have hprod : d ∣ (r - 1) * (r + 2) :=
    dvd_mul_of_dvd_left hdleft _
  have hEq : r ^ 2 + r + 1 = (r - 1) * (r + 2) + 3 := by
    have hrsub : r - 1 + 1 = r := Nat.sub_add_cancel hrpos
    nlinarith
  have hd3 : d ∣ 3 := by
    have htmp := Nat.dvd_sub' hpoly hprod
    simpa [hEq] using htmp
  have hprime3 : Nat.Prime 3 := by norm_num
  have hd : d = 1 := by
    rcases (Nat.dvd_prime hprime3).mp hd3 with hone | hthree
    · exact hone
    · have hthreeSq : 3 ∣ s ^ 2 := by
        simpa [d] using hthree ▸ hdright
      have hthreeS : 3 ∣ s := hprime3.dvd_of_dvd_pow hthreeSq
      rcases hthreeS with ⟨k, hk⟩
      omega
  change Nat.gcd (r - 1) (s ^ 2) = 1
  simpa [d] using hd

/-- Multiplication by the Pell scalar has no nonzero fixed points. -/
theorem cyclicSquarePellScalar_fixed_point_eq_zero (n : ℕ)
    (x : ZMod (cyclicSquarePellModulus n))
    (h : (cyclicSquarePellRPos n : ZMod (cyclicSquarePellModulus n)) * x = x) :
    x = 0 := by
  let r := cyclicSquarePellRPos n
  let m := cyclicSquarePellModulus n
  have hrpos : 1 ≤ r := by
    have hp := cyclicSquarePellPair_pos (n + 1)
    have hr : 0 < r := by
      simpa [r, cyclicSquarePellRPos, cyclicSquarePellR] using hp.1
    omega
  have hunit : IsUnit ((r - 1 : ℕ) : ZMod m) := by
    apply (ZMod.isUnit_iff_coprime (r - 1) m).2
    simpa [r, m, cyclicSquarePellModulus, cyclicSquarePellSPos] using
      cyclicSquarePellR_sub_one_coprime_modulus n
  have hcast : ((r - 1 : ℕ) : ZMod m) = (r : ZMod m) - 1 := by
    exact Nat.cast_sub hrpos
  have hmul : ((r - 1 : ℕ) : ZMod m) * x = 0 := by
    rw [hcast]
    calc
      ((r : ZMod m) - 1) * x = (r : ZMod m) * x - x := by ring
      _ = 0 := sub_eq_zero.mpr h
  rcases mul_eq_zero.mp hmul with hcoeff | hx
  · exact False.elim (hunit.ne_zero hcoeff)
  · exact hx

/-- The Pell semidirect-product core is nonabelian. -/
theorem cyclicSquarePellCore_not_commutative (n : ℕ) :
    ¬ ∀ x y : cyclicSquarePellCore n, x * y = y * x := by
  intro hcomm
  let f := cyclicSquarePellScalarMulAut n
  let K := cyclicSquarePellActionSubgroup n
  let g : K := ⟨f, by simp [K]⟩
  let v : Multiplicative (ZMod (cyclicSquarePellModulus n)) :=
    Multiplicative.ofAdd (1 : ZMod (cyclicSquarePellModulus n))
  have hconj :
      SemidirectProduct.inr g * SemidirectProduct.inl v *
          (SemidirectProduct.inr g)⁻¹ =
        SemidirectProduct.inl v := by
    calc
      SemidirectProduct.inr g * SemidirectProduct.inl v *
          (SemidirectProduct.inr g)⁻¹ =
        SemidirectProduct.inl v * SemidirectProduct.inr g *
          (SemidirectProduct.inr g)⁻¹ := by
            rw [hcomm]
      _ = SemidirectProduct.inl v := by simp
  have hfix : f v = v := by
    apply SemidirectProduct.inl_injective
    rw [SemidirectProduct.inl_aut]
    exact hconj
  have hscalar :
      (cyclicSquarePellRPos n :
        ZMod (cyclicSquarePellModulus n)) = 1 := by
    have h := congrArg Multiplicative.toAdd hfix
    simpa [f, cyclicSquarePellScalarMulAut,
      cyclicSquarePellScalarAddEquiv, v] using h
  have hu : cyclicSquarePellScalarUnit n = 1 := by
    apply Units.ext
    exact hscalar
  exact cyclicSquarePellScalarUnit_ne_one n hu

end Leinster
