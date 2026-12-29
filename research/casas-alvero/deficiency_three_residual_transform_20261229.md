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

The calculation above exposes a linked system for all \(\delta\), and in fact gives an exact algebraic encoding whether the maximum root is on the boundary or in the interior.

Let \(\alpha\) be a maximum-multiplicity root of multiplicity \(M\), translate it to \(0\), and write
\[
f(X)=X^M Q(X),\qquad
Q(X)=\sum_{j=0}^{\delta}q_jX^j,\quad q_\delta=1,\ q_0\ne0.
\]
Define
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
Write
\[
R_s(M,Q)=\operatorname{Res}_X\!\left(Q,T_M(Q)^{(s)}\right).
\]
Then the high-order CA conditions are equivalent to the following \(\delta\) polynomial equations:
\[
\boxed{q_s\,R_s(M,Q)=0\qquad(0\le s<\delta).}
\tag{8}
\]

Indeed,
\[
f^{(M+s)}(0)=(M+s)!\,q_s.
\]
If \(q_s=0\), the maximum root \(\alpha=0\) itself witnesses derivative order \(M+s\). If \(q_s\ne0\), that derivative does not vanish at \(\alpha\), so any CA witness must be a nonzero root of \(f\), hence a root of \(Q\); this is exactly \(R_s(M,Q)=0\). Conversely, either factor in (8) supplies a valid common root of \(f\) and \(f^{(M+s)}\). Thus (8) is not merely a necessary resultant test: it is equivalent to the full high-derivative witness requirement after the maximum root has been fixed.

This product system makes the interior/boundary split explicit:
- **Boundary maximum root.** The boundary-witness lemma forbids \(\alpha\) from witnessing any order \(M+s\), so \(q_s\ne0\) for all \(0\le s<\delta\), and (8) reduces to
  \[
  R_s(M,Q)=0\quad(0\le s<\delta).
  \tag{9}
  \]
  Thus \(Q\) has full coefficient support. This is the strongest branch of the residual system.
- **Interior maximum root.** Some \(q_s\) may vanish. The set \(Z=\{s:q_s=0\}\) records exactly the high derivative slots that can be witnessed at \(\alpha\); every slot outside \(Z\) must satisfy \(R_s(M,Q)=0\). The existing geometric checkpoint forces at least three distinct interior root labels in this branch, but does not yet make the product system inconsistent.

The centroid of all roots is
\[
c=-q_{\delta-1}/(M+\delta).
\]
If \(c=0\), then \(q_{\delta-1}=0\) and the top derivative is witnessed at \(\alpha\), as encoded by (8). If \(c\ne0\), then \(c\) is a nonzero root of \(Q\) and the unique root of \(T_M(Q)^{(\delta-1)}\); the top-slot resultant in (8) is then zero.

For \(\delta=3\), the geometry fixes \(Q\) to the one-parameter family in (1), and the four resultants in (5) exclude the boundary branch. For \(\delta\ge4\), (8) is the general algebraic target: every derivative slot is either marked by the maximal root through a zero coefficient \(q_s\), or by a common nonzero root of the single linked derivative chain \(T_M(Q),T_M(Q)',\ldots\). The equations are coupled through the same \(Q\) and the same parameter \(M\); they should not be treated as unrelated witness equations.

### Alignment with the current prime-power marked-witness obstruction

The latest base-branch file prime_power_deficiency_two_cluster_obstruction.md supplies a local marking for the same chain. If \(q=p^a\parallel n\) and \(q\le\delta<2q\), its two-cluster theorem forces the selected witness for derivative order \(n-q\) into the p-adic block \(B\) of total multiplicity \(q\), while the maximum root \(\alpha\) lies in the other block. In particular, \(\alpha\) cannot witness this slot, so the corresponding residual coefficient is nonzero.

In residual coordinates,
\[
M+s=n-q\quad\Longleftrightarrow\quad s=\delta-q.
\]
Therefore, for every prime power in this near-critical range,
\[
q_{\delta-q}\ne0,\qquad
R_{\delta-q}(M,Q)=0,
\]
and the common nonzero root is specifically marked as lying in the corresponding p-adic light block \(B\). This is stronger than the unmarked resultant condition (8): it identifies a particular derivative slot and a particular residue block in the same coefficient-multiplier chain.

When several prime powers satisfy \(q\le\delta<2q\), they impose marked constraints on different slots \(s=\delta-q\) of the same chain. The open cross-prime problem is to show that those slot/block requirements, together with (8) and the exact equations for the other slots, cannot all be realized by one algebraic root configuration. The current two-cluster theorem alone does not prove that incompatibility.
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
