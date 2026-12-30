import Springer.Quotient

/-!
# A uniform relation test for a nonidentity unipotent

Write V(s) for a lower shear. After a single change of basis by V(n),
a product alternating V(n) U(k) V(-n) with matrices f has blocks
U(k) V(-n) f V(n). The proof works for arbitrary nonzero integral
exponents, with no restriction on the number of blocks.
-/

namespace Springer.Alternation
open Matrix

def V (s : ℚ) : S := ⟨!![1,0;s,1],by simp [Matrix.det_fin_two]⟩

def shift (n : ℚ) (f : S) := V (-n) * f * V n

def block (n : ℚ) (w : ℤ × S) : S := U (w.1:ℚ) * shift n w.2

/-- The matrix is not a scalar. -/
def Moving (f : S) : Prop := f 0 1 ≠ 0 ∨ f 0 0 ≠ f 1 1 ∨ f 1 0 ≠ 0

/-- Clear a common positive denominator. Both the denominator and the
absolute values of the numerators have to be at most n/32. -/
def Short (n : ℚ) (f : S) : Prop :=
  ∃ d : ℕ, 0 < d ∧ 32*(d:ℚ) ≤ n ∧
    ∀ i j, ∃ z : ℤ, (d:ℚ)*f i j = z ∧ 32*|(z:ℚ)| ≤ n

def Large (g : S) : Prop :=
  8*(1+|g 0 0|+|g 1 1|) ≤ |g 1 0|

lemma shift_entries (n : ℚ) (f : S) :
    shift n f 0 0 = f 0 0 + n*f 0 1 ∧
    shift n f 1 1 = f 1 1 - n*f 0 1 ∧
    shift n f 1 0 = f 1 0 + n*(f 1 1-f 0 0) - n^2*f 0 1 := by
  simp only [shift,coord]
  refine ⟨?_,?_,?_⟩ <;> simp [V] <;> ring

lemma int_size (k : ℤ) (hk : k ≠ 0) : (1:ℚ) ≤ |(k:ℚ)| := by
  have t : 1 ≤ |k| := by
    have i := le_abs_self k
    have j := neg_le_abs k
    omega
  exact_mod_cast t

lemma short_estimate {n : ℚ} {f : S} (hs : Short n f) :
    ∃ T : ℚ, 1 ≤ T ∧ 32 ≤ n ∧
      (∀ i j, |f i j| ≤ T) ∧
      (f 0 1 ≠ 0 → 32*T ≤ n*|f 0 1|) ∧
      (f 0 0 ≠ f 1 1 → 32*T ≤ n*|f 1 1-f 0 0|) := by
  obtain ⟨d,hd,hn,h⟩ := hs
  have dp : (0:ℚ) < d := by exact_mod_cast hd
  have d1 : (1:ℚ) ≤ d := by exact_mod_cast hd
  have n1 : 32 ≤ n := by linarith
  let T := n / (32*d)
  have et : T*(32*d) = n := div_mul_cancel₀ _ (by positivity)
  have bd (x : ℚ) (hx : x ≠ 0) (z : ℤ) (e : (d:ℚ)*x = z) : 32*T ≤ n*|x| := by
    have nz : z ≠ 0 := by
      intro hz
      rw [hz,Int.cast_zero] at e
      exact mul_ne_zero dp.ne' hx e
    have ge := int_size z nz
    rw [← e,abs_mul,abs_of_pos dp] at ge
    apply le_of_mul_le_mul_right _ dp
    calc
      32*T*d = n := by linear_combination et
      _ ≤ n*((d:ℚ)*|x|) := le_mul_of_one_le_right (by linarith) ge
      _ = n*|x| * d := by ring
  refine ⟨T, (le_div_iff₀ (by positivity)).mpr (by linarith), n1, ?_, ?_, ?_⟩
  · intro i j
    obtain ⟨z,e,l⟩ := h i j
    rw [← e,abs_mul,abs_of_pos dp] at l
    apply (le_div_iff₀ (by positivity)).mpr
    linear_combination l
  · intro ne
    obtain ⟨z,e,_⟩ := h 0 1
    exact bd _ ne z e
  · intro ne
    obtain ⟨a,ea,_⟩ := h 0 0
    obtain ⟨b,eb,_⟩ := h 1 1
    exact bd _ (sub_ne_zero.mpr (Ne.symm ne)) (b-a) (by rw [mul_sub,eb,ea,Int.cast_sub])

lemma shift_large {n : ℚ} {f : S} (hs : Short n f)
    (ne : f 0 1 ≠ 0 ∨ f 0 0 ≠ f 1 1) : Large (shift n f) := by
  obtain ⟨T,t,hn,h,hb,hd⟩ := short_estimate hs
  obtain ⟨e₁,e₂,e₃⟩ := shift_entries n f
  have nn : 0 ≤ n := by linarith
  unfold Large
  rw [e₁,e₂,e₃]
  let b := f 0 1
  let r := f 1 1 - f 0 0
  let c := f 1 0
  have up : |f 0 0 + n*b| ≤ T + n*T := by
    apply (abs_add_le _ _).trans
    rw [abs_mul,abs_of_nonneg nn]
    exact add_le_add (h _ _) (mul_le_mul_of_nonneg_left (h _ _) nn)
  have dn : |f 1 1 - n*b| ≤ T + n*T := by
    rw [sub_eq_add_neg]
    apply (abs_add_le _ _).trans
    rw [abs_neg,abs_mul,abs_of_nonneg nn]
    exact add_le_add (h _ _) (mul_le_mul_of_nonneg_left (h _ _) nn)
  by_cases z : f 0 1 = 0
  · have th := hd (ne.resolve_left (not_not.mpr z))
    have eq : n*r = (c+n*r)-c := by ring
    have bound := abs_add_le (c+n*r) (-c)
    rw [← sub_eq_add_neg,← eq,abs_neg,abs_mul,abs_of_nonneg nn] at bound
    rw [z,mul_zero,mul_zero,add_zero,sub_zero,sub_zero]
    change 8*(1+|f 0 0|+|f 1 1|) ≤ |c+n*r|
    change 32*T ≤ n*|r| at th
    linarith [show |c| ≤ T from h _ _, h 0 0,h 1 1]
  · have th := mul_le_mul_of_nonneg_left (hb z) nn
    have r2 : |r| ≤ T+T := by
      dsimp only [r]
      rw [sub_eq_add_neg]
      exact (abs_add_le _ _).trans (add_le_add (h _ _) (by rw [abs_neg]; exact h _ _))
    have ub : |c+n*r| ≤ T+n*(T+T) := by
      apply (abs_add_le _ _).trans
      rw [abs_mul,abs_of_nonneg nn]
      exact add_le_add (h _ _) (mul_le_mul_of_nonneg_left r2 nn)
    have lb := abs_add_le (c+n*r) (-(c+n*r-n^2*b))
    rw [show c+n*r + -(c+n*r-n^2*b) = n^2*b by ring,abs_neg,abs_mul,
      abs_of_nonneg (sq_nonneg n)] at lb
    change 8*(1+|f 0 0+n*b|+|f 1 1-n*b|) ≤ |c+n*r-n^2*b|
    change n*(32*T) ≤ n*(n*|b|) at th
    linarith [mul_le_mul_of_nonneg_right hn (show 0 ≤ T by linarith)]

end Springer.Alternation

namespace Springer.Alternation
open Matrix

lemma expansion (a b c d x y k : ℚ)
    (det : a*d-b*c = 1) (large : 8*(1+|a|+|d|) ≤ |c|)
    (cone : |y| ≤ 2*|x|) (hk : 1 ≤ |k|) :
    4*|x| ≤ |(a*x+b*y)+k*(c*x+d*y)| ∧
    |c*x+d*y| ≤ 2*|(a*x+b*y)+k*(c*x+d*y)| := by
  let u := a*x+b*y
  let v := c*x+d*y
  have cc : 0 < |c| := by linarith [abs_nonneg a,abs_nonneg d]
  have dx := abs_add_le (c*x+d*y) (-(d*y))
  rw [add_neg_cancel_right,abs_neg,abs_mul,abs_mul] at dx
  have vx : 8*|x| ≤ |v| := by
    change 8*|x| ≤ |c*x+d*y|
    linarith [mul_le_mul_of_nonneg_left cone (abs_nonneg d),
      mul_le_mul_of_nonneg_right (show 8+2*|d| ≤ |c| by
        linarith [abs_nonneg d,abs_nonneg a]) (abs_nonneg x)]
  have uv : 2*|u| ≤ |v| := by
    have id : a*v + -y = c*u := by
      dsimp only [v,u]
      linear_combination y*det
    have bound := abs_add_le (a*v) (-y)
    rw [id,abs_mul,abs_mul,abs_neg] at bound
    apply le_of_mul_le_mul_left _ cc
    linarith [abs_nonneg x, mul_le_mul_of_nonneg_right (show 2*|a|+1 ≤ |c| by
      linarith [abs_nonneg d,abs_nonneg a]) (abs_nonneg v)]
  have kv := abs_add_le (u+k*v) (-u)
  rw [show u+k*v + -u = k*v by ring,abs_mul,abs_neg] at kv
  have e : |v| ≤ |k| * |v| := le_mul_of_one_le_left (abs_nonneg v) hk
  change 4*|x| ≤ |u+k*v| ∧ |v| ≤ 2*|u+k*v|
  constructor <;> linarith

def Cone (g : S) : Prop := 1 ≤ |g 0 0| ∧ |g 1 0| ≤ 2*|g 0 0|

lemma push (g h : S) (k : ℤ) (hk : k ≠ 0) (hg : Large g) (hh : Cone h) :
    Cone (U k * g * h) ∧ 4 ≤ |(U k * g * h) 0 0| := by
  obtain ⟨e,l⟩ := expansion _ _ _ _ _ _ _ (determinant g) hg hh.2 (int_size k hk)
  have t : 4 ≤ |g 0 0 * h 0 0 + g 0 1 * h 1 0 +
      (k:ℚ)*(g 1 0 * h 0 0 + g 1 1 * h 1 0)| := by linarith [hh.1]
  unfold Cone
  rw [mul_assoc]
  simp only [coord]
  simp [U]
  exact ⟨⟨by linarith,l⟩,t⟩

def Admissible (H : Subgroup S) (n : ℚ) (w : ℤ × S) : Prop :=
  w.1 ≠ 0 ∧ w.2 ∈ H ∧ Moving w.2 ∧ Short n w.2

def HasUnipotent (H : Subgroup S) : Prop :=
  ∃ g ∈ H, g ≠ 1 ∧ g.val.trace = 2

lemma lower (H : Subgroup S) {f : S} (hf : f ∈ H) (hb : f 0 1 = 0)
    (hd : f 0 0 = f 1 1) (hc : f 1 0 ≠ 0) : HasUnipotent H := by
  have sq : f 0 0 * f 0 0 = 1 := by
    simpa [hb,← hd] using determinant f
  have na : f 0 0 ≠ 0 := by intro h; simp [h] at sq
  refine ⟨f*f,H.mul_mem hf hf,?_,?_⟩
  · intro e
    have a : (f*f) 1 0 = 0 := by rw [e]; rfl
    rw [coord,← hd] at a
    exact mul_ne_zero hc na (by linear_combination a/2)
  · simp only [Matrix.trace,Matrix.diag_apply,Fin.sum_univ_two]
    change (f*f) 0 0 + (f*f) 1 1 = 2
    rw [coord,coord,hb,← hd,sq]
    norm_num

/-- Arbitrarily many factors and arbitrary nonzero integral powers are allowed.
A single such product equal to the identity forces a nonidentity unipotent. -/
theorem relation_core (H : Subgroup S) (n N : ℚ)
    (large : ∀ {f : S}, Short N f → (f 0 1 ≠ 0 ∨ f 0 0 ≠ f 1 1) → Large (shift n f))
    (l : List (ℤ × S))
    (ne : l ≠ []) (valid : ∀ w ∈ l, Admissible H N w)
    (prod : (l.map (block n)).prod = 1) : HasUnipotent H := by
  by_contra no
  have expand (w : ℤ × S) (hw : Admissible H N w) (h : S) (hh : Cone h) :
      Cone (block n w * h) ∧ 4 ≤ |(block n w * h) 0 0| := by
    obtain ⟨hk,hf,hm,hs⟩ := hw
    unfold block
    refine push _ _ _ hk ?_ hh
    apply large hs
    by_contra! bad
    exact no (lower H hf bad.1 bad.2
      ((hm.resolve_left (not_not.mpr bad.1)).resolve_left (not_not.mpr bad.2)))
  have all (l' : List (ℤ × S)) (h : ∀ w ∈ l', Admissible H N w) :
      Cone (l'.map (block n)).prod := by
    induction l' with
    | nil => norm_num [Cone]
    | cons w l' ih =>
      exact (expand w (h w (by simp)) _
        (ih (fun v hv => h v (List.mem_cons_of_mem _ hv)))).1
  cases l with
  | nil => contradiction
  | cons w l =>
    have b := (expand w (valid w (by simp)) _
      (all l (fun v hv => valid v (List.mem_cons_of_mem _ hv)))).2
    rw [List.map_cons,List.prod_cons] at prod
    rw [prod] at b
    norm_num at b

theorem of_relation (H : Subgroup S) (n : ℚ) (l : List (ℤ × S))
    (ne : l ≠ []) (valid : ∀ w ∈ l, Admissible H n w)
    (prod : (l.map (block n)).prod = 1) : HasUnipotent H :=
  relation_core H n n shift_large l ne valid prod

#print axioms of_relation
end Springer.Alternation

namespace Springer.Alternation

/- The discriminant identity (a+d)^2 = (d-a)^2+4D^2+4bc
sharpens the height threshold from n/32 to n-100. -/
set_option maxHeartbeats 1000000 in
lemma integral_bound (n D a b c d : ℤ) (hn : 100000 ≤ n)
    (p : 1 ≤ D) (det : a*d-b*c = D^2)
    (u : D ≤ n-100) (ha : |a| ≤ n-100) (_hb : |b| ≤ n-100)
    (hc : |c| ≤ n) (hd : |d| ≤ n-100)
    (ne : b ≠ 0 ∨ a ≠ d) :
    8*(D+|a+n*b|+|d-n*b|) ≤ |c+n*(d-a)-n^2*b| := by
  by_contra! bad
  let t := d-a-n*b
  have nn : 0 ≤ n := by omega
  have l₁ : |a+n*b| ≤ |a|+n*|b| := by
    simpa only [abs_mul,abs_of_nonneg nn] using abs_add_le a (n*b)
  have l₂ : |d-n*b| ≤ |d|+n*|b| := by
    simpa only [sub_eq_add_neg,abs_neg,abs_mul,abs_of_nonneg nn] using abs_add_le d (-(n*b))
  have lt := abs_add_le (c+n*(d-a)-n^2*b) (-c)
  rw [show c+n*(d-a)-n^2*b + -c = n*t by dsimp only [t]; ring,abs_neg,abs_mul,abs_of_nonneg nn] at lt
  have st : |t| ≤ 25+16*|b| := by
    apply le_of_mul_le_mul_left _ (by omega : 0 < n)
    linarith
  have dl : n*|b| ≤ |d-a|+|t| := by
    have e := abs_add_le (d-a) (-t)
    rw [show d-a + -t = n*b by dsimp only [t]; ring, abs_mul,abs_of_nonneg nn,abs_neg] at e
    exact e
  have da : |d-a| ≤ |d|+|a| := by simpa only [sub_eq_add_neg,abs_neg] using abs_add_le d (-a)
  have ub : |b| ≤ 2 := by
    by_contra! neg
    have b3 : 3 ≤ |b| := by omega
    linarith [mul_nonneg (show 0 ≤ |b|-3 by omega) (show 0 ≤ n-16 by omega)]
  have disc : (a+d)^2 = (d-a)^2 + 4*D^2 + 4*b*c := by linear_combination 4*det
  by_cases h0 : b = 0
  · have ad := ne.resolve_left (not_not.mpr h0)
    have dt : t = d-a := by simp [t,h0]
    rw [dt,h0,abs_zero] at st
    rw [h0,mul_zero,zero_mul,add_zero] at disc
    have s : 2*D < |a+d| := by
      by_contra! h
      have sn := mul_self_le_mul_self (abs_nonneg (a+d)) h
      rw [← pow_two,sq_abs] at sn
      nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr (Ne.symm ad))]
    have sl : 2*D + 1 ≤ |a+d| := by omega
    have q := mul_self_le_mul_self (show 0 ≤ 2*D+1 by omega) sl
    rw [← pow_two |a+d|,sq_abs] at q
    have low : 3 ≤ |d-a| := by
      by_contra! e
      have le : |d-a| ≤ 2 := by omega
      have z := mul_self_le_mul_self (abs_nonneg (d-a)) le
      rw [← pow_two,sq_abs] at z
      nlinarith
    have us := mul_self_le_mul_self (abs_nonneg (d-a)) (show |d-a| ≤ 25 by linarith)
    rw [← pow_two,sq_abs] at us
    have smallD : D ≤ 156 := by nlinarith
    have smallS : |a+d| ≤ 400 := by
      by_contra! e
      have se := mul_self_le_mul_self (show (0:ℤ) ≤ 400 by decide) e.le
      rw [← pow_two |a+d|,sq_abs] at se
      nlinarith
    have sa := le_abs_self (a+d)
    have na := neg_le_abs (a+d)
    have sd := le_abs_self (d-a)
    have nd := neg_le_abs (d-a)
    have small : |a| ≤ 300 ∧ |d| ≤ 300 := by
      constructor <;> apply abs_le.mpr <;> constructor <;> omega
    rw [h0,mul_zero,mul_zero,sub_zero,add_zero,sub_zero] at bad
    rw [h0,mul_zero,sub_zero,dt] at lt
    linarith [mul_le_mul_of_nonneg_left low nn, small.1, small.2]
  · have lb : 1 ≤ |b| := by
      have e := le_abs_self b
      have f := neg_le_abs b
      omega
    have l : n - 57 ≤ |d-a| := by linarith [mul_le_mul_of_nonneg_left lb nn]
    have s : |a+d| ≤ n-143 := by
      have s' : |a+d| + |d-a| ≤ 2*(n-100) := by
        rcases le_total 0 (a+d) with h|h <;> rcases le_total 0 (d-a) with k|k <;>
          (first | rw [abs_of_nonneg h] | rw [abs_of_nonpos h]) <;>
          (first | rw [abs_of_nonneg k] | rw [abs_of_nonpos k]) <;>
          linarith [le_abs_self a,neg_le_abs a,le_abs_self d,neg_le_abs d]
      omega
    have q := mul_self_le_mul_self (abs_nonneg (a+d)) s
    have r := mul_self_le_mul_self (show 0 ≤ n-57 by omega) l
    rw [← pow_two,sq_abs] at q
    rw [← pow_two |d-a|,sq_abs] at r
    have z : -(b*c) ≤ 2*n := by
      apply (neg_le_abs (b*c)).trans
      rw [abs_mul]
      exact mul_le_mul ub (by omega) (abs_nonneg _) (by decide)
    nlinarith [sq_nonneg D]

end Springer.Alternation

namespace Springer.Alternation

set_option maxHeartbeats 600000 in
lemma sharp_large (n : ℤ) (hn : 100000 ≤ n) {f : S}
    (hs : Short (32*((n:ℚ)-100)) f)
    (ne : f 0 1 ≠ 0 ∨ f 0 0 ≠ f 1 1) : Large (shift n f) := by
  obtain ⟨D,p,u,all⟩ := hs
  obtain ⟨a,ea,ha⟩ := all 0 0
  obtain ⟨b,eb,hb⟩ := all 0 1
  obtain ⟨c,ec,hc⟩ := all 1 0
  obtain ⟨d,ed,hd⟩ := all 1 1
  have dp : 0 < (D:ℚ) := by exact_mod_cast p
  have det : (a:ℚ)*d-b*c = (D:ℚ)^2 := by
    rw [← ea,← eb,← ec,← ed]
    linear_combination (D:ℚ)^2 * determinant f
  have e : b ≠ 0 ∨ a ≠ d := by
    contrapose! ne
    obtain ⟨bz,ad⟩ := ne
    rw [bz,Int.cast_zero] at eb
    exact ⟨(mul_eq_zero.mp eb).resolve_left dp.ne',mul_left_cancel₀ dp.ne'
      (by rw [ea,ed,ad])⟩
  have bound (z : ℤ) (l : 32*|(z:ℚ)| ≤ 32*((n:ℚ)-100)) : |z| ≤ n-100 := by
    have h : |(z:ℚ)| ≤ (n:ℚ)-100 := by linarith
    exact_mod_cast h
  have u' : (D:ℚ) ≤ (n:ℚ)-100 := by linarith
  have m := integral_bound n D a b c d hn (by exact_mod_cast p) (by exact_mod_cast det)
    (by exact_mod_cast u') (bound a ha) (bound b hb) (by linarith [bound c hc]) (bound d hd) e
  have mq : 8*((D:ℚ)+|(a:ℚ)+n*(b:ℚ)|+|(d:ℚ)-n*(b:ℚ)|) ≤
      |(c:ℚ)+n*((d:ℚ)-a)-(n:ℚ)^2*b| := by exact_mod_cast m
  obtain ⟨e₁,e₂,e₃⟩ := shift_entries (n:ℚ) f
  unfold Large
  rw [e₁,e₂,e₃]
  apply le_of_mul_le_mul_left _ dp
  rw [← ea,← eb,← ec,← ed] at mq
  rw [show (D:ℚ)*f 0 0 + n*((D:ℚ)*f 0 1) = D*(f 0 0+n*f 0 1) by ring,
      show (D:ℚ)*f 1 1 - n*((D:ℚ)*f 0 1) = D*(f 1 1-n*f 0 1) by ring,
      show (D:ℚ)*f 1 0 + n*((D:ℚ)*f 1 1-D*f 0 0)-(n:ℚ)^2*(D*f 0 1) =
        D*(f 1 0+n*(f 1 1-f 0 0)-(n:ℚ)^2*f 0 1) by ring,
      abs_mul,abs_mul,abs_mul,abs_of_pos dp] at mq
  linear_combination mq

end Springer.Alternation

namespace Springer.Alternation

/-- With integer slope n ≥ 100000 the threshold on the cleared entries and
common denominator can be taken to be n−100. -/
theorem of_sharp_relation (H : Subgroup S) (n : ℤ) (hn : 100000 ≤ n)
    (l : List (ℤ × S)) (ne : l ≠ [])
    (valid : ∀ w ∈ l, Admissible H (32*((n:ℚ)-100)) w)
    (prod : (l.map (block n)).prod = 1) : HasUnipotent H :=
  relation_core H n _ (sharp_large n hn) l ne valid prod

#print axioms of_sharp_relation
end Springer.Alternation

namespace Springer.Alternation

/-! A tighter criterion via an asymmetric interval in the projective line. -/

lemma projective_nonzero (A B C E t : ℚ) (det : A*E-B*C = 1)
    (p : 0 < B*(A+B*t)) (le : E/B ≤ -2) :
    C+E*t ≠ 0 ∧ -(1/2) ≤ (A+B*t)/(C+E*t) ∧ (A+B*t)/(C+E*t) ≤ 1/4 := by
  have b := left_ne_zero_of_mul p.ne'
  have a := right_ne_zero_of_mul p.ne'
  have e : (C+E*t)/(A+B*t) = E/B - 1/(B*(A+B*t)) := by
    apply (div_eq_iff a).mpr
    apply mul_left_cancel₀ b
    rw [show B*((E/B-1/(B*(A+B*t)))*(A+B*t)) =
      (E/B-1/(B*(A+B*t)))*(B*(A+B*t)) by ring, sub_mul,
      div_mul_cancel₀ _ p.ne', ← mul_assoc, div_mul_cancel₀ _ b]
    linear_combination -det
  have q : (C+E*t)/(A+B*t) < -2 := by
    rw [e]
    exact lt_of_lt_of_le (sub_lt_self _ (one_div_pos.mpr p)) le
  have ne := ne_of_lt (show (C+E*t)/(A+B*t) < 0 by linarith)
  refine ⟨fun h => ne (by rw [h,zero_div]),?_⟩
  rw [show (A+B*t)/(C+E*t) = 1/((C+E*t)/(A+B*t)) by rw [one_div_div]]
  constructor
  · apply (le_div_iff_of_neg (by linarith : (C+E*t)/(A+B*t) < 0)).mpr
    linarith
  · apply (div_le_iff_of_neg (by linarith : (C+E*t)/(A+B*t) < 0)).mpr
    linarith

lemma projective_zero (A C E t : ℚ) (hu : 4*(1+|A|+|E|) ≤ |C|)
    (lo : -(3/2) ≤ t) (hi : t ≤ 3) :
    C+E*t ≠ 0 ∧ -(1/2) ≤ A/(C+E*t) ∧ A/(C+E*t) ≤ 1/4 := by
  have e := abs_add_le (C+E*t) (-(E*t))
  rw [add_neg_cancel_right,abs_neg,abs_mul] at e
  have st : |t| ≤ 3 := abs_le.mpr ⟨by linarith,hi⟩
  have s : 4*|A| < |C+E*t| := by
    linarith [mul_le_mul_of_nonneg_left st (abs_nonneg E),abs_nonneg E]
  have cp : 0 < |C+E*t| := by linarith [abs_nonneg A]
  have z : |A/(C+E*t)| ≤ 1/4 := by
    rw [abs_div]
    apply (div_le_iff₀ cp).mpr
    linarith
  exact ⟨abs_pos.mp cp,by linarith [(abs_le.mp z).1],(abs_le.mp z).2⟩

lemma signed_bounds (n D a b d t : ℚ) (hn : 100000 ≤ n) (dp : 0 < D)
    (ha : |a| ≤ n-2) (hd : |d| ≤ n-2) (hb : 1 ≤ |b|) (lo : -(3/2) ≤ t) :
    0 < (b/D)*((a/D+n*(b/D))+(b/D)*t) ∧
    (d/D-n*(b/D))/(b/D) ≤ -2 := by
  have ha' := abs_le.mp ha
  have hd' := abs_le.mp hd
  have e : D*(a/D+n*(b/D)+(b/D)*t) = a+(n+t)*b := by field_simp <;> ring
  have ed : D*(d/D-n*(b/D)) = d-n*b := by field_simp <;> ring
  have eb : D*(-2*(b/D)) = -2*b := by field_simp <;> ring
  rcases le_total 0 b with h | h
  · rw [abs_of_nonneg h] at hb
    have bp : 0 < b/D := div_pos (by linarith) dp
    constructor
    · apply mul_pos bp
      apply (mul_pos_iff_of_pos_left dp).mp
      rw [e]
      nlinarith [mul_nonneg (show 0 ≤ b-1 by linarith) (show 0 ≤ n+t by linarith)]
    · apply (div_le_iff₀ bp).mpr
      apply le_of_mul_le_mul_left _ dp
      rw [ed,eb]
      nlinarith [mul_nonneg (show 0 ≤ b-1 by linarith) (show 0 ≤ n-2 by linarith)]
  · rw [abs_of_nonpos h] at hb
    have bp : b/D < 0 := div_neg_of_neg_of_pos (by linarith) dp
    constructor
    · apply mul_pos_of_neg_of_neg bp
      apply lt_of_mul_lt_mul_left _ dp.le
      rw [e,mul_zero]
      nlinarith [mul_nonneg (show 0 ≤ -b-1 by linarith) (show 0 ≤ n+t by linarith)]
    · apply (div_le_iff_of_neg bp).mpr
      apply le_of_mul_le_mul_left _ dp
      rw [ed,eb]
      nlinarith [mul_nonneg (show 0 ≤ -b-1 by linarith) (show 0 ≤ n-2 by linarith)]

set_option maxHeartbeats 800000 in
lemma projective_estimate (n : ℤ) (hn : 100000 ≤ n) (f : S)
    (hs : Short (32*((n:ℚ)-2)) f) (ne : f 0 1 ≠ 0 ∨ f 0 0 ≠ f 1 1)
    (t : ℚ) (lo : -(3/2) ≤ t) (hi : t ≤ 3) :
    let g := shift n f
    g 1 0+g 1 1*t ≠ 0 ∧ -(1/2) ≤ (g 0 0+g 0 1*t)/(g 1 0+g 1 1*t) ∧
      (g 0 0+g 0 1*t)/(g 1 0+g 1 1*t) ≤ 1/4 := by
  obtain ⟨D,p,u,all⟩ := hs
  obtain ⟨a,ea,ha⟩ := all 0 0
  obtain ⟨b,eb,_⟩ := all 0 1
  obtain ⟨c,ec,hc⟩ := all 1 0
  obtain ⟨d,ed,hd⟩ := all 1 1
  have dp : 0 < (D:ℚ) := by exact_mod_cast p
  have na : |(a:ℚ)| ≤ (n:ℚ)-2 := by linarith
  have nd : |(d:ℚ)| ≤ (n:ℚ)-2 := by linarith
  have e₀ : shift n f 0 1 = f 0 1 := by
    simp only [shift,coord]
    simp [V]
  obtain ⟨e₁,e₂,e₃⟩ := shift_entries (n:ℚ) f
  dsimp only
  by_cases z : f 0 1 = 0
  · have ad := ne.resolve_left (not_not.mpr z)
    have ad' : a ≠ d := by
      intro e
      apply ad
      exact mul_left_cancel₀ dp.ne' (by rw [ea,ed,e])
    have det : (a:ℚ)*d = (D:ℚ)^2 := by
      rw [← ea,← ed]
      have r := determinant f
      rw [z,zero_mul,sub_zero] at r
      linear_combination (D:ℚ)^2 * r
    have sD : (D:ℚ) ≤ (n:ℚ)-2 := by linarith
    have cs : |(c:ℚ)| ≤ (n:ℚ)-2 := by linarith
    have h1 : (D:ℤ) ≤ n-2 := by exact_mod_cast sD
    have h2 : |a| ≤ n-2 := by exact_mod_cast na
    have h3 : |c| ≤ n-2 := by exact_mod_cast cs
    have h4 : |d| ≤ n-2 := by exact_mod_cast nd
    have h5 : a*d = (D:ℤ)^2 := by exact_mod_cast det
    have k := integral_bound (2*n) D a 0 (2*c) d (by omega) (by exact_mod_cast p)
      (by simp [h5]) (by omega) (by omega) (by simp; omega)
      (by rw [abs_mul]; norm_num; omega) (by omega) (.inr ad')
    simp only [mul_zero,add_zero,sub_zero] at k
    rw [show 2*c+2*n*(d-a)=2*(c+n*(d-a)) by ring,abs_mul] at k
    norm_num at k
    have m : 4*((D:ℤ)+|a|+|d|) ≤ |c+n*(d-a)| := by linarith
    have mq : 4*((D:ℚ)+|(a:ℚ)|+|(d:ℚ)|) ≤ |(c:ℚ)+n*((d:ℚ)-a)| := by exact_mod_cast m
    rw [← ea,← ed,← ec] at mq
    rw [show (D:ℚ)*f 1 0 + n*((D:ℚ)*f 1 1-D*f 0 0) =
      D*(f 1 0+n*(f 1 1-f 0 0)) by ring, abs_mul, abs_mul, abs_mul, abs_of_pos dp] at mq
    rw [e₀,z,zero_mul,add_zero]
    apply projective_zero _ _ _ _ _ lo hi
    rw [e₁,e₂,e₃,z,mul_zero,mul_zero,add_zero,sub_zero,sub_zero]
    apply le_of_mul_le_mul_left _ dp
    linear_combination mq
  · have nb : b ≠ 0 := by
      intro r
      rw [r,Int.cast_zero] at eb
      exact mul_ne_zero dp.ne' z eb
    have k := signed_bounds n D a b d t (by exact_mod_cast hn) dp na nd (int_size b nb) lo
    rw [← ea,← eb,← ed,mul_div_cancel_left₀ _ dp.ne',
      mul_div_cancel_left₀ _ dp.ne',mul_div_cancel_left₀ _ dp.ne'] at k
    apply projective_nonzero _ _ _ _ _ (determinant (shift n f))
    · rw [e₀,e₁]
      exact k.1
    · rw [e₂,e₀]
      exact k.2

end Springer.Alternation

namespace Springer.Alternation

lemma reciprocal_range (k : ℤ) (hk : k ≠ 0) (r : ℚ) (lo : -(1/2) ≤ r) (hi : r ≤ 1/4) :
    r+k ≠ 0 ∧ -(3/2) ≤ 1/(r+k) ∧ 1/(r+k) ≤ 2 := by
  rcases lt_or_gt_of_ne hk with e | e
  · have h : (k:ℚ) ≤ -1 := by exact_mod_cast (show k ≤ -1 by omega)
    have en : r+k < 0 := by linarith
    exact ⟨en.ne, (le_div_iff_of_neg en).mpr (by linarith),
      (div_le_iff_of_neg en).mpr (by linarith)⟩
  · have h : (1:ℚ) ≤ k := by exact_mod_cast (show 1 ≤ k by omega)
    have ep : 0 < r+k := by linarith
    exact ⟨ep.ne', (le_div_iff₀ ep).mpr (by linarith),
      (div_le_iff₀ ep).mpr (by linarith)⟩

def InInterval (h : S) (bound : ℚ) : Prop :=
  h 0 0 ≠ 0 ∧ -(3/2) ≤ h 1 0 / h 0 0 ∧ h 1 0 / h 0 0 ≤ bound

lemma interval_step (g h : S) (k : ℤ) (hk : k ≠ 0) (hh : h 0 0 ≠ 0)
    (est : let t := h 1 0 / h 0 0
           g 1 0+g 1 1*t ≠ 0 ∧ -(1/2) ≤ (g 0 0+g 0 1*t)/(g 1 0+g 1 1*t) ∧
             (g 0 0+g 0 1*t)/(g 1 0+g 1 1*t) ≤ 1/4) :
    InInterval (U k * g * h) 2 := by
  obtain ⟨en,lo,hi⟩ := est
  let t := h 1 0 / h 0 0
  let X := g 0 0+g 0 1*t
  let Y := g 1 0+g 1 1*t
  have ny : Y ≠ 0 := en
  obtain ⟨nz,l,u⟩ := reciprocal_range k hk (X/Y) lo hi
  have f : (g*h) 0 0 = X*h 0 0 := by
    rw [coord]
    dsimp only [X,t]
    field_simp
  have e : (g*h) 1 0 = Y*h 0 0 := by
    rw [coord]
    dsimp only [Y,t]
    field_simp
  have a : (U k * g * h) 0 0 = (X/Y+k)*(Y*h 0 0) := by
    rw [mul_assoc,coord,f,e]
    simp [U]
    field_simp
  have b : (U k * g * h) 1 0 = Y*h 0 0 := by
    rw [mul_assoc,coord,e]
    simp [U]
  have yz := mul_ne_zero ny hh
  unfold InInterval
  rw [a,b,show Y*h 0 0 / ((X/Y+k)*(Y*h 0 0)) = 1/(X/Y+k) by
    field_simp]
  exact ⟨mul_ne_zero nz yz,l,u⟩

/-- The test at height n−2. The last block sends slope 3 into the smaller
interval [−3/2, 2], and every successive block preserves that smaller interval. -/
theorem of_interval_relation (H : Subgroup S) (n : ℤ) (hn : 100000 ≤ n)
    (l : List (ℤ × S)) (ne : l ≠ [])
    (valid : ∀ w ∈ l, Admissible H (32*((n:ℚ)-2)) w)
    (prod : (l.map (block n)).prod = 1) : HasUnipotent H := by
  by_contra no
  have step (w : ℤ × S) (hw : Admissible H (32*((n:ℚ)-2)) w)
      (h : S) (hh : InInterval h 3) : InInterval (block n w * h) 2 := by
    obtain ⟨hk,hf,hm,hs⟩ := hw
    have mov : w.2 0 1 ≠ 0 ∨ w.2 0 0 ≠ w.2 1 1 := by
      by_contra! bad
      exact no (lower H hf bad.1 bad.2
        ((hm.resolve_left (not_not.mpr bad.1)).resolve_left (not_not.mpr bad.2)))
    exact interval_step _ _ _ hk hh.1 (projective_estimate n hn w.2 hs mov _ hh.2.1 hh.2.2)
  have all (l' : List (ℤ × S)) (v : ∀ w ∈ l', Admissible H (32*((n:ℚ)-2)) w) :
      InInterval ((l'.map (block n)).prod * V 3) 3 := by
    induction l' with
    | nil =>
      rw [List.map_nil,List.prod_nil,one_mul]
      norm_num [InInterval,V]
    | cons w l' ih =>
      rw [List.map_cons,List.prod_cons,mul_assoc]
      obtain ⟨e,t,u⟩ := step w (v w (by simp)) _
        (ih (fun z hz => v z (List.mem_cons_of_mem _ hz)))
      exact ⟨e,t,le_trans u (by norm_num)⟩
  cases l with
  | nil => contradiction
  | cons w l =>
    have b := step w (valid w (by simp)) _ (all l (fun z hz => valid z (List.mem_cons_of_mem _ hz)))
    rw [List.map_cons,List.prod_cons] at prod
    rw [← mul_assoc,prod,one_mul] at b
    norm_num [InInterval,V] at b

#print axioms of_interval_relation
end Springer.Alternation
