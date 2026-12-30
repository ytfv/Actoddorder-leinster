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
      _ = n*|x|*d := by ring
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
    linarith [mul_le_mul_of_nonneg_right (show 2*|a|+1 ≤ |c| by
      linarith [abs_nonneg d,abs_nonneg a]) (abs_nonneg v)]
  have kv := abs_add_le (u+k*v) (-u)
  rw [show u+k*v + -u = k*v by ring,abs_mul,abs_neg] at kv
  have e : |v| ≤ |k|*|v| := le_mul_of_one_le_left (abs_nonneg v) hk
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
theorem of_relation (H : Subgroup S) (n : ℚ) (l : List (ℤ × S))
    (ne : l ≠ []) (valid : ∀ w ∈ l, Admissible H n w)
    (prod : (l.map (block n)).prod = 1) : HasUnipotent H := by
  by_contra no
  have expand (w : ℤ × S) (hw : Admissible H n w) (h : S) (hh : Cone h) :
      Cone (block n w * h) ∧ 4 ≤ |(block n w * h) 0 0| := by
    obtain ⟨hk,hf,hm,hs⟩ := hw
    unfold block
    refine push _ _ _ hk ?_ hh
    apply shift_large hs
    by_contra! bad
    exact no (lower H hf bad.1 bad.2
      ((hm.resolve_left (not_not.mpr bad.1)).resolve_left (not_not.mpr bad.2)))
  have all (l' : List (ℤ × S)) (h : ∀ w ∈ l', Admissible H n w) :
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

#print axioms of_relation
end Springer.Alternation
