# Deficiency-two classification for prime-power Frobenius quotients

**Status (29 December 2026).** Exact characteristic-\(p\) classification in quotient deficiency two, and a root-count-independent consequence for the original zero-cover. This is a stronger necessary condition, not a proof of the unrestricted Casas–Alvero conjecture. It depends on the prime-power quotient theorem in `unbounded_root_count_quotient_and_load_bounds.md`; the argument below is not yet Lean-formalized.

## 1. Quotient input

Let \(f\) be a hypothetical nontrivial characteristic-zero Casas–Alvero polynomial of degree \(n\), with maximum root multiplicity \(M\) and deficiency
\[
\delta=n-M.
\]
Fix an exact prime-power divisor
\[
q=p^a\parallel n,\qquad m=n/q,\qquad p\nmid m.
\]

The coefficient-gap/Frobenius quotient theorem already proved in `unbounded_root_count_quotient_and_load_bounds.md` supplies a monic **nonmonomial** Hasse–Casas–Alvero polynomial
\[
F(Y)=Y^m+\sum_{\ell=1}^{L}\bar a_{q\ell}Y^{m-\ell}
\in\overline{\mathbb F}_p[Y],
\qquad L=\lfloor\delta/q\rfloor,
\]
with
\[
X^{m-L}\mid F(X),\qquad 1\le\delta(F)\le L.
\tag{1}
\]
Here \(\delta(F)=m-\max\{\text{root multiplicities of }F\}\). The nonmonomiality is essential: it comes from the nonzero unit root retained in the p-adic normalization. We use this theorem as an input, not as a new claim.

The deficiency-one case is already classified in the cited note: if \(\delta(F)=1\), then, after scaling its nonzero root to \(1\),
\[
F(X)=X^{m-1}(X-1),\qquad m\equiv1\pmod p.
\tag{2}
\]

The next lemma classifies the additional possibility \(\delta(F)=2\).

## 2. Exact deficiency-two classification

**Lemma.** Let \(K\) be algebraically closed of characteristic \(p\), let \(m\ge3\) with \(p\nmid m\), and let \(F\in K[X]\) be monic, nonmonomial, and Hasse–Casas–Alvero of degree \(m\). Suppose
\[
X^{m-2}\mid F(X),\qquad \delta(F)=2.
\]
Then
\[
F(X)=X^{m-2}(X^2+aX+b),\qquad b\ne0.
\tag{3}
\]
Writing \(c=\binom m2\) in \(K\), its two top Hasse derivatives are
\[
F^{[m-1]}(X)=mX+a,\qquad
F^{[m-2]}(X)=cX^2+(m-1)aX+b.
\tag{4}
\]
The existence of common roots with these two derivatives forces the following alternatives:

- If \(a=0\), then \(c=1\). For odd \(p\), this is equivalent to
  \[
  m\equiv2\ \text{or}\ -1\pmod p.
  \tag{5}
  \]
  For \(p=2\), since \(m\) is odd, it is equivalent to
  \[
  m\equiv3\pmod4.
  \tag{6}
  \]
- If \(a\ne0\), then \(p\) is odd, \(m\not\equiv1\pmod p\), and
  \[
  m\equiv2\pmod p
  \quad\text{or}\quad
  m^2-2m-1\equiv0\pmod p.
  \tag{7}
  \]

In particular, for odd \(p\), a necessary condition for deficiency two is
\[
\boxed{\ m\bmod p\in
E_p:=\{1,2,-1\}\cup
\{x\in\mathbb F_p:x^2-2x-1=0\}\ .\ }
\tag{8}
\]
The residue \(1\) is included because it is the deficiency-one alternative (2), not because it arises from the deficiency-two calculation.

### Proof

Since \(\delta(F)=2\), its largest root multiplicity is \(m-2\). The assumed divisibility by \(X^{m-2}\) therefore means that zero has multiplicity exactly \(m-2\), and the remaining quadratic factor has nonzero constant term. This gives (3).

For every \(1\le j\le m-3\), the Hasse derivative \(F^{[j]}\) vanishes at zero, since \(X^{m-2-j}\) divides it. Thus only the two derivatives in (4) impose nonautomatic conditions. Formula (4) follows directly from
\[
F=X^m+aX^{m-1}+bX^{m-2}.
\]

Because \(p\nmid m\), the first polynomial in (4) has the unique root
\[
x_0=-a/m.
\]
If \(a=0\), this root is zero, which is already a root of \(F\). The second polynomial must also share a root with \(F\). It cannot share zero, since its value at zero is \(b\ne0\). Hence it must vanish at a root \(x\) of \(X^2+b\). At such a root \(x^2=-b\), its value is
\[
-cb+b=b(1-c).
\]
It follows that \(c=1\). If \(p\) is odd, the congruence
\[
\binom m2=1
\]
is equivalent to \((m-2)(m+1)=0\), giving (5). If \(p=2\), then \(m\) is odd and \(\binom m2\) is odd exactly when \(m\equiv3\pmod4\), giving (6).

Now suppose \(a\ne0\). The unique root \(x_0=-a/m\) of \(F^{[m-1]}\) is nonzero, so it must be a root of the quadratic factor. Substitution into that factor gives
\[
b=\frac{a^2(m-1)}{m^2}.
\tag{9}
\]
In particular \(m\not\equiv1\pmod p\), since \(b\ne0\).

If \(p=2\), then \(m\) is odd and \(x_0=a\). The quadratic evaluated at \(a\) is
\[
a^2+a^2+b=b\ne0,
\]
a contradiction. Thus this branch requires odd characteristic.

Put
\[
Q=X^2+aX+b,\qquad R=cX^2+(m-1)aX+b.
\]
Since \(R(0)=b\ne0\), a common root of \(F\) and \(R\) must be a common root of \(Q\) and \(R\). Therefore their resultant vanishes. Subtracting \(cQ\) from \(R\), or evaluating the resultant directly, gives the exact identity
\[
\operatorname{Res}_X(Q,R)
=
\frac{b(m-2)^2}{4}
\left(b(m+1)^2-2a^2(m-1)\right).
\tag{10}
\]
Substituting (9) into (10) yields
\[
\operatorname{Res}_X(Q,R)
=
-\frac{a^4(m-2)^2(m-1)^2}{4m^4}
\left(m^2-2m-1\right).
\tag{11}
\]
All denominators are units because \(p\) is odd and \(p\nmid m\). Since \(a\ne0\) and \(m-1\ne0\), vanishing of (11) forces either \(m\equiv2\pmod p\) or \(m^2-2m-1\equiv0\pmod p\). This proves (7) and the lemma. \(\square\)

## 3. The resulting stronger prime-power deficiency bound

**Corollary.** Suppose \(p\) is odd, \(q=p^a\parallel n\), and
\[
m=n/q\bmod p\notin E_p.
\]
Then every hypothetical nontrivial characteristic-zero Casas–Alvero polynomial of degree \(n\) satisfies
\[
\boxed{\delta\ge3q.}
\tag{12}
\]

**Proof.** Suppose instead that \(\delta<3q\). Then \(L=\lfloor\delta/q\rfloor\le2\). The quotient \(F\) from (1) is nonmonomial, so its deficiency is either one or two. If it is one, (2) forces \(m\equiv1\pmod p\), contrary to \(m\bmod p\notin E_p\). If it is two, the lemma forces \(m\bmod p\in E_p\), again a contradiction. Therefore \(\delta\ge3q\). \(\square\)

This is uniform in the number of distinct roots. For example, for \(n=21\), take \(q=7\), \(p=7\), and \(m=3\). Here
\[
E_7=\{1,2,4,5,6\},\qquad 3\notin E_7.
\]
Thus (12) would force \(\delta\ge21\), whereas a nontrivial degree-21 polynomial has \(1\le\delta\le20\). Hence degree \(21\) admits no nontrivial characteristic-zero Casas–Alvero polynomial by this argument. More generally, for \(n=70\), the same \(p=7,q=7,m=10\) gives the necessary bound \(\delta\ge21\), improving the general \(2q\) bound in this congruence class.

## 4. Two infinite degree families excluded by the quotient

The quotient theorem and the small-deficiency classifications immediately give two infinite families of characteristic-zero degree exclusions.

**Proposition.** There is no nontrivial characteristic-zero Casas–Alvero polynomial of degree
\[
n=2p^a\quad(p\text{ odd}),\qquad\text{or}\qquad
n=3p^a\quad(p\text{ odd},\ p\ne3).
\tag{13}
\]

For \(n=2p^a\), take \(q=p^a\) and \(m=2\). Since \(\delta\le n-1=2q-1\), the quotient theorem gives \(L=\lfloor\delta/q\rfloor\le1\). Its nonmonomial degree-two Hasse–CA quotient must have deficiency one, so (2) forces \(m\equiv1\pmod p\). This says \(2\equiv1\pmod p\), impossible for a prime \(p\).

For \(n=3p^a\) with \(p\ne3\), take \(q=p^a\), \(m=3\), so again \(L\le2\). The quotient deficiency is one or two. Deficiency one forces \(3\equiv1\pmod p\), hence \(p=2\). Deficiency two forces either \(\binom32\equiv1\pmod p\), or \(3\equiv2\pmod p\), or \(3^2-2\cdot3-1\equiv0\pmod p\). Each reduces to \(2\equiv0\pmod p\), again forcing \(p=2\). Thus every odd \(p\ne3\) is excluded. The case \(p=3\) is a prime-power degree and is already covered by the classical prime-power result.

These are exact all-degree consequences of the quotient theorem, not fixed-degree searches. They do not extend to every cofactor \(m\): for example \(m=3,p=2\) is the genuine deficiency-one exceptional quotient \(X^2(X-1)\).


## 4. Hostile residue models: the exceptional set is real

The congruence exceptions cannot simply be discarded.

For odd \(p\) and \(m\ge3\) with \(m\equiv2\) or \(-1\pmod p\), the polynomial
\[
F(X)=X^{m-2}(X^2+1)
\]
is Hasse–Casas–Alvero of deficiency two (whenever the displayed root multiplicities give deficiency two). Indeed, the orders at most \(m-3\) are witnessed at zero, \(F^{[m-1]}=mX\) is witnessed at zero, and \(F^{[m-2]}=\binom m2X^2+1\) vanishes at a root of \(X^2+1\) because \(\binom m2=1\) in the field. The smallest nondegenerate instance of the \(m\equiv-1\) branch is
\[
p=7,\quad m=6,\quad F=X^4(X^2+1).
\]
Its roots are zero with multiplicity four and the two roots of \(X^2+1\), each simple; its deficiency is exactly two. Its Hasse derivatives are
\[
\begin{aligned}
F^{[1]}&=6X^5+4X^3,\\
F^{[2]}&=X^4+6X^2,\\
F^{[3]}&=6X^3+4X,\\
F^{[4]}&=X^2+1,\\
F^{[5]}&=6X.
\end{aligned}
\]
The first three and the fifth are witnessed at zero, while the fourth is witnessed at either nonzero root. This verifies the exceptional model exactly.

For odd \(p\) with \(m^2-2m-1=0\) and \(m\not\equiv1,2\pmod p\), the choice
\[
F(X)=X^{m-2}
\left(X^2+X+\frac{m-1}{m^2}\right)
\]
also realizes the nonzero-\(a\) branch: the quadratic has discriminant \((m-2)^2/m^2\ne0\); its root \(-1/m\) is the root of \(F^{[m-1]}\), and (10) makes \(F^{[m-2]}\) share a root with the quadratic. Lower orders are witnessed at zero.

In characteristic two, \(m\) is odd. When \(m\equiv3\pmod4\) and \(m\ge7\),
\[
F(X)=X^{m-2}(X+1)^2
\]
has deficiency two: zero has multiplicity \(m-2\), one has multiplicity two; \(F^{[m-1]}=mX=X\) is witnessed at zero and \(F^{[m-2]}=\binom m2X^2+1=(X+1)^2\) is witnessed at one. This also shows why no analogous \(3q\) corollary follows from the deficiency-two classification at \(p=2\): the deficiency-one model (2) is already available for every odd \(m\).

These are characteristic-\(p\) quotient models only. None is asserted to lift to a characteristic-zero Casas–Alvero polynomial.



## 5. Higher-deficiency hostile family

The next quotient level also has exact nonmonomial Hasse–Casas–Alvero examples, so it is not legitimate to extrapolate the deficiency-one/two classification by assuming that all larger quotient deficiencies are impossible.

Let \(1\le d\le m-2\), assume \(p\nmid d\), \(m-d\ge2\), and
\[
\binom md\equiv1\pmod p.
\]
Then
\[
F_d(X)=X^{m-d}(X^d+1)
\tag{13}
\]
is a monic Hasse–Casas–Alvero polynomial of degree \(m\) and deficiency exactly \(d\). Its roots are zero with multiplicity \(m-d\), together with the \(d\) distinct roots of \(X^d+1\). The latter are simple because \(p\nmid d\), and \(m-d\ge2\) makes zero a maximum-multiplicity root.

For \(1\le s<m-d\), both monomial terms in \(F_d^{[s]}\) have positive powers of \(X\), so zero witnesses the derivative. At the critical order \(s=m-d\),
\[
F_d^{[m-d]}(X)=\binom{m}{d}X^d+1=X^d+1
\quad\text{in }\overline{\mathbb F}_p[X],
\]
so any root of \(X^d+1\) is a witness. For \(m-d<s<m\), the lower-degree term has disappeared from the Hasse derivative and
\[
F_d^{[s]}(X)=\binom ms X^{m-s},
\]
which is witnessed at zero (also when the displayed derivative is identically zero). This verifies every proper positive Hasse order.

For example, with \(p=7,m=10,d=3\),
\[
\binom{10}{3}=120\equiv1\pmod7,\qquad
F_3(X)=X^7(X^3+1).
\]
It is a degree-ten Hasse–Casas–Alvero polynomial in characteristic seven with root multiplicities \(7,1,1,1\), hence deficiency three. This is an exact obstruction to any proposed fourth-level argument that uses only the claim that a nonmonomial characteristic-\(p\) quotient of degree \(m\) cannot have deficiency three. It is not a characteristic-zero counterexample and says nothing by itself about liftability.

The family (13) explains why the quotient method alone becomes progressively more arithmetic: at quotient deficiency \(d\), the single critical Hasse derivative can be satisfied by the binomial congruence \(\binom md=1\pmod p\), while all other derivative orders are automatically covered by the two root blocks. To get a characteristic-zero contradiction one must use the original integral lift and the other marked equations, not merely the existence of the first residue quotient.

## 6. Scope and next obstacle

The new result strengthens the quotient information from a deficiency-one classification to a deficiency-two classification. It gives a root-count-independent lower bound \(\delta\ge3q\) whenever an odd prime-power cofactor lies outside the explicit exceptional set \(E_p\).

It still does **not** give the required upper bound \(\delta<q_{\max}\), does not force any \(Y_k\ne0\), and does not close the unrestricted conjecture. The exceptional congruence classes in (8) contain genuine nonmonomial characteristic-\(p\) quotient models, so an argument using only the first Frobenius quotient cannot eliminate them. The next step must use higher p-adic lift data from the original marked equations, or constrain the quotient deficiency when it is at least three. The all-index Appell residue sequence in `frobenius_contraction_marked_witnesses.md` remains available for that purpose.

The existing formal files `ModularSupport.lean`, `TaylorCoeff.lean`, and `FrobeniusZeroCover.lean` formalize parts of the coefficient-gap and Frobenius setup, but the deficiency-two classification and corollary have **not** been formalized or compiler-checked. No new Lean theorem is claimed here.
