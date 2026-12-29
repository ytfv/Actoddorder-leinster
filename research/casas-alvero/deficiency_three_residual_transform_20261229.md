# Maximum-multiplicity residual transform and the deficiency-three exclusion

**Status:** New all-degree structural reduction and an unconditional exclusion of deficiency 3. This is not a finite-degree search and not a proof of the unrestricted Casas–Alvero conjecture. It sharpens the maximum-multiplicity-root reduction by turning the remaining high derivatives into one linked derivative chain.

## 1. Main theorem

Let \(f\in\mathbb C[X]\) be a nontrivial monic Casas–Alvero polynomial of degree \(n\). Let \(M\) be its maximum root multiplicity and
\[
\delta=n-M.
\]
Then
\[
\boxed{\delta\ge4.}
\]

The proof uses the repository's all-degree geometric facts:
1. the centroid \(c\) is a root of \(f\) and lies in the relative interior of the convex hull of the root labels;
2. every nontrivial CA polynomial has at least two distinct interior root labels;
3. if a maximum-multiplicity root is interior, it forces at least three distinct interior labels;
4. a boundary root of multiplicity \(m\) cannot be common to \(f\) and \(f^{(q)}\) for \(q\ge m\).

These are recorded in centroid_two_label_obstruction.md and at_least_two_interior_root_labels.md. The new part is the exact elimination of the remaining \(\delta=3\) branch.

## 2. Geometry reduces \(\delta=3\) to four root labels on a line

Because \(f\) is nontrivial, it has at least two distinct roots, so \(\delta\ge1\). If \(\alpha\) is a maximum-multiplicity root in the relative interior of the hull, the geometric theorem gives at least three interior labels and the hull has at least two boundary labels. Hence there are at least five distinct roots, so \(\delta\ge r-1\ge4\).

It remains to rule out \(\delta=3\) when a maximum-multiplicity root \(\alpha\) is on the boundary. The hull has at least two boundary labels and at least two interior labels. Since \(r\le\delta+1=4\), there are exactly four distinct labels:
- \(\alpha\), of multiplicity \(M\), on the boundary;
- one other boundary label \(d\);
- two interior labels \(c,b\).

The three non-\(\alpha\) labels have total multiplicity \(\delta=3\), so each is simple. A two-dimensional convex hull has at least three extreme points; with only two boundary labels, the hull must therefore be a segment. Thus the four labels are collinear, with \(\alpha,d\) its endpoints and \(c,b\) interior.

The centroid \(c\) is one of the two interior labels, so \(c\ne\alpha\). Apply an affine change of variable to set \(\alpha=0\) and \(c=1\). The other interior root is \(b\), and the other endpoint is \(d\). Since the root centroid is \(1\),
\[
M\cdot0+1+b+d=n=M+3,
\qquad d=M+2-b.
\]
Consequently
\[
f(X)=X^M(X-1)(X-b)(X-(M+2-b)).
\tag{1}
\]
No real-variable assumption is used in the algebra below; the resultants exclude complex \(b\) as well.

## 3. Exact derivative reduction

Write
\[
Q(X)=(X-1)(X-b)(X-(M+2-b))
     =\sum_{j=0}^3q_jX^j.
\]
A direct expansion gives
\[
(q_0,q_1,q_2,q_3)=
\bigl(
-b(M+2-b),\,
-b^2+(M+2)b+M+2,\,
-(M+3),\,
1
\bigr).
\]
Set
\[
G(X)=\frac{f^{(M)}(X)}{M!}
    =\frac{(X^MQ(X))^{(M)}}{M!}
    =\sum_{j=0}^3\binom{M+j}{j}q_jX^j.
\tag{2}
\]
Then \(G'=f^{(M+1)}/M!\), and \(G''=f^{(M+2)}/M!\).

The derivative orders \(M\) and \(M+1\) are at least the multiplicity of every boundary root. The boundary-witness lemma therefore rules out \(0\) and \(d\) as their common-root witnesses. Their CA witnesses must each be one of the two interior roots \(1,b\). Thus the four possible witness pairs are exactly:
\[
(G(1),G'(1)),\quad
(G(1),G'(b)),\quad
(G(b),G'(1)),\quad
(G(b),G'(b)).
\tag{3}
\]
The order \(M+2=n-1\) is already witnessed at the centroid \(1\), since the \((n-1)\)-st derivative has the centroid as its unique root.

Substitution into (2), with only exact integer arithmetic, yields
\[
\begin{aligned}
G(1)&=-\frac M3 P(M,b),\\
G'(1)&=-\frac{M+1}{2}Q_1(M,b),\\
G(b)&=\frac{Mb}{6}R(M,b),\\
G'(b)&=\frac{M+1}{2}S(M,b),
\end{aligned}
\]
where
\[
\begin{aligned}
P={}&M^2-3Mb+3M+3b^2-6b+2,\\
Q_1={}&M^2-2Mb+3M+2b^2-4b+2,\\
R={}&M^2b^2-3M^2b+6Mb^2-12Mb+6M\\
   &\quad+5b^2-15b+12,\\
S={}&M^2b^2-2M^2b+5Mb^2-8Mb+2M\\
   &\quad+4b^2-8b+4.
\end{aligned}
\tag{4}
\]
Since \(M\ge1\) and \(b\ne0\), every prefactor in (4) is nonzero. Each of the four cases in (3) would therefore give a common complex root \(b\) of one polynomial from \(\{P,R\}\) and one from \(\{Q_1,S\}\).

## 4. Four exact resultants

Taking resultants with respect to \(b\) gives the following factorizations in \(\mathbb Z[M]\):
\[
\begin{aligned}
\operatorname{Res}_b(P,Q_1)
 &= (M+1)^2(M+2)^2,\\[2mm]
\operatorname{Res}_b(P,S)
 &= (M+1)(M+2)^2
    (M^5+5M^4+M^3-17M^2-4M+4),\\[2mm]
\operatorname{Res}_b(R,Q_1)
 &= (M+1)(M+2)
    (M^6+9M^5+30M^4+42M^3+9M^2-27M+8),\\[2mm]
\operatorname{Res}_b(R,S)
 &=-2(M+1)^2(M+2)
    (3M^4+19M^3+27M^2-15M-16).
\end{aligned}
\tag{5}
\]

Every expression in (5) is nonzero for every positive integer \(M\):
- The first is immediate.
- For the quintic \(T_5\), \(T_5(1)=-10\). For \(M\ge2\),
  \[
  T_5=M^2(M^3+5M^2-17)+(M^3-4M+4)>0,
  \]
  since both summands are positive.
- The sextic is positive because
  \[
  30M^4-27M=3M(10M^3-9)>0
  \]
  and all its other terms are positive.
- For the quartic,
  \[
  3M^4+19M^3+27M^2-15M-16
  \ge 3M^4+31M-16\ge18.
  \]

A pair of univariate polynomials with a common complex root has zero resultant. Thus none of the four witness pairs in (3) is possible. This contradicts the CA conditions for orders \(M\) and \(M+1\), and excludes \(\delta=3\).

Together with the geometric \(\delta\ge3\) conclusion, this proves \(\delta\ge4\).

## 5. General residual-transform system for arbitrary deficiency

The calculation above exposes a linked system that remains available for all \(\delta\), not just \(\delta=3\).

Let \(\alpha\) be a maximum-multiplicity root of multiplicity \(M\), and translate it to \(0\):
\[
f(X)=X^M Q(X),\qquad
Q(X)=\sum_{j=0}^{\delta}q_jX^j,\quad q_\delta=1,\ q_0\ne0.
\]
Define the coefficient multiplier
\[
T_M(Q)(X)
 =\frac{(X^MQ(X))^{(M)}}{M!}
 =\sum_{j=0}^{\delta}\binom{M+j}{j}q_jX^j.
\tag{6}
\]
For every \(0\le s<\delta\),
\[
T_M(Q)^{(s)}=\frac{f^{(M+s)}}{M!}.
\tag{7}
\]

If \(\alpha\) is on the boundary, the boundary-witness lemma says it cannot witness any derivative of order \(M+s\). Every such derivative must therefore have a common root with \(Q\), and
\[
q_s\ne0\qquad(0\le s<\delta).
\tag{8}
\]
The nonvanishing in (8) follows from
\(f^{(M+s)}(0)=(M+s)!\,q_s\): if \(q_s=0\), then \(0\) would be a forbidden boundary witness. Thus the residual factor has full coefficient support.

Moreover, the centroid
\[
c=-q_{\delta-1}/(M+\delta)
\]
is a nonzero root of \(Q\) and the unique root of \(T_M(Q)^{(\delta-1)}\). Hence a boundary maximum-multiplicity root gives the following exact mixed derivative system:
\[
\boxed{
Q(c)=0,\qquad
\operatorname{Res}\bigl(Q,T_M(Q)^{(s)}\bigr)=0
\quad(0\le s<\delta),
}
\tag{9}
\]
with \(q_0q_1\cdots q_{\delta-1}\ne0\), modulo affine scaling.

For \(\delta=3\), the geometry fixes \(Q\) to the one-parameter family in (1), and the four resultants in (5) exclude all witness choices. For \(\delta\ge4\), (9) is a new compact target: the same coefficient-multiplier transform links all the consecutive high derivatives, so one should not treat their witness equations as unrelated prime-by-prime conditions. The system (9) is not yet proved empty in general.

If the maximum-multiplicity root is interior instead, the present residual nonvanishing argument does not apply: that root can itself witness some of the high derivatives. The geometric checkpoint already forces at least three interior labels in that branch, and therefore \(\delta\ge4\), but no general contradiction is known.

### Alignment with the current prime-power marked-witness obstruction

The latest base-branch file prime_power_deficiency_two_cluster_obstruction.md supplies a useful local marking for the same chain. If \(q=p^a\parallel n\) and \(q\le\delta<2q\), its two-cluster theorem forces the selected witness for derivative order \(n-q\) into the p-adic block \(B\) of total multiplicity \(q\), and requires \(p\mid(n/q-1)\); it also excludes \(\delta=q\).

In the residual coordinates (6)–(9), derivative order \(n-q\) is precisely
\[
M+s=n-q\quad\Longleftrightarrow\quad s=\delta-q.
\]
Thus, for every prime power in this near-critical range, one of the common roots of \(Q\) and \(T_M(Q)^{(\delta-q)}\) is marked as lying in the corresponding p-adic light block \(B\). This is not merely an unmarked resultant condition: it identifies a particular derivative slot in the same coefficient-multiplier chain.

When several prime powers satisfy \(q\le\delta<2q\), they impose marked constraints on different slots \(s=\delta-q\) of the same chain. The open cross-prime problem is to show that those slot/block requirements, together with the exact equations in (9), cannot all be realized by one algebraic root configuration. The current two-cluster theorem alone does not prove that incompatibility.

## 6. Reproducible exact computation

Run:

    python3 research/casas-alvero/deficiency_three_residual_resultants.py

The script uses SymPy exact polynomial arithmetic. It independently expands (1)–(2), derives all four expressions in (4), computes the four resultants in (5), and asserts equality with their displayed factorizations. It also checks the sign factors for \(1\le M\le500\); the all-\(M\) exclusion follows from the explicit inequalities in Section 4, not from the finite loop.

No degree-20 search is used. No conjectural lemma is introduced. No Lean formalization is claimed in this commit; the local execution environment does not have Lean or Lake, and the proof of the new statement is the exact algebraic derivation in Sections 2–4.

## 7. Precise remaining obstacle

The new all-degree conclusion \(\delta\ge4\) only removes the first possible boundary maximum-root deficiency. It does not bound \(\delta\) as a function independent of the number of distinct roots, nor does it control a growing number of interior labels. The unrestricted gap remains:

- For a boundary maximum-multiplicity root, prove that the mixed system (9) has no solution for every \(\delta\ge4\), or derive a degree/root-count bound from its shared coefficient-multiplier structure.
- For an interior maximum-multiplicity root, incorporate the three-or-more interior witness labels into a comparable mixed system; the boundary-root nonvanishing \(q_s\ne0\) is unavailable there.
- Ultimately, connect either result to the moving witness assignment across arbitrary root counts. The tensor bound still grows exponentially in the number of distinct roots.

No complete unconditional CA proof or counterexample is claimed.
