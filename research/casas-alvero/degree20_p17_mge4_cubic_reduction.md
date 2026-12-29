# Degree 20: the p=17 cubic reduction when \(M\ge4\)

**Scope.** This is a necessary local reduction for the branch in which a hypothetical degree-20 counterexample has a root of maximum multiplicity \(M\ge4\). It does not treat \(M\le3\), and it does not rule out the remaining profiles.

## 1. Binomial normalisation

Choose a root of multiplicity \(M\ge4\), translate it to \(0\), and use the binomial basis
\[
f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i.
\]
The p-adic normalisation lemma used in Jandhyala's degree-20 analysis allows the coefficients and roots to be taken integral at a place above \(17\), with \(1\) also a root. Multiplicity \(M\) gives \(b_0=b_1=b_2=b_3=0\).

Lucas' theorem, with \(20=1\cdot17+3\), gives
\[
\binom{20}{i}\not\equiv0\pmod {17}
\quad\Longleftrightarrow\quad
i\in\{0,1,2,3,17,18,19,20\}.
\]
Consequently the reduction has the form
\[
\bar f(X)=X^{17}U(X),\qquad
U(X)=X^3+aX^2+bX+c,\qquad U(1)=0.
\]
Thus \(c=-1-a-b\). The selected multiplicity-\(M\) root belongs to the residue-zero cluster, whose total multiplicity is exactly \(17\), because \(U(0)\ne0\) for every case below.

## 2. Hasse derivative constraints on \(U\)

Write \(D^{[i]}\) for the Hasse derivative. In characteristic \(17\),
\[
D^{[i]}\bar f=X^{17}D^{[i]}U\quad(1\le i\le16),\qquad
D^{[17]}\bar f=U,\quad
D^{[18]}\bar f=D^{[1]}U,\quad
D^{[19]}\bar f=D^{[2]}U.
\]
The first seventeen conditions are automatically witnessed by roots of \(\bar f\) (for \(i\le16\), by \(X=0\); for \(i=17\), by any root of \(U\)). Only orders 18 and 19 constrain \(U\).

For order 18, a common root is either \(X=0\), which requires
\[
D^{[1]}U(0)=b=0,
\]
or a root of \(U\) that is also a root of \(U'=D^{[1]}U\), which requires \(\operatorname{Disc}(U)=0\). Hence
\[
b=0\quad\text{or}\quad \operatorname{Disc}(U)=0.
\]

For order 19, \(D^{[2]}U=3X+a\) has the unique root \(x=-a/3\). Since this root must also be a root of \(\bar f=X^{17}U\),
\[
a=0\quad\text{or}\quad U(-a/3)=0.
\]
Direct simplification gives
\[
U(-a/3)=\frac{(a+3)(2a^2-6a-9b-9)}{27}.
\]

## 3. Solving the two disjunctions over \(\overline{\mathbb F}_{17}\)

Set \(D=\operatorname{Disc}(U)\) and \(P=2a^2-6a-9b-9\). The two necessary conditions are
\[
(b=0\ \lor\ D=0)\quad\land\quad
(a=0\ \lor\ (a+3)P=0).
\]
Splitting into the four intersections gives:

- \(b=0\): either \(a=0\), or \((a+3)(2a^2-6a-9)=0\).
- \(a=0,D=0\): \(D(0,b)=-(b+3)^2(4b+3)\), so \(b=-3\) or \(b=-3/4=-5\) in \(\mathbb F_{17}\).
- \(D=0,(a+3)P=0\): the resultant in \(b\) is \(4(a+3)^9\), so \(a=-3\); then \(D(-3,b)=-4(b-3)^3\), so \(b=3\).

Thus the complete list of coefficient pairs is
\[
(0,0),\ (-3,0),\ (\alpha,0)\ (2\alpha^2-6\alpha-9=0),\
(0,-3),\ (0,-5),\ (-3,3).
\]
The quadratic for \(\alpha\) has two distinct roots over \(\overline{\mathbb F}_{17}\), so this is seven coefficient pairs. The corresponding cubics are:
\[
\begin{array}{c|l}
(a,b)&U(X)\\\hline
(0,0)&X^3-1\\
(-3,0)&(X-1)(X^2-2X-2)\\
(\alpha,0)&(X-1)(X^2+(\alpha+1)X+\alpha+1)\\
(0,-3)&(X-1)^2(X+2)\\
(0,-5)&(X-1)(X+\tfrac12)^2\\
(-3,3)&(X-1)^3
\end{array}
\]
Every listed cubic has nonzero constant term. Its root multiplicity pattern is therefore either \(1+1+1\), \(2+1\), or \(3\), and the total multiplicity outside the residue-zero cluster is exactly \(3\).

## 4. A root-multiplicity consequence

The centroid is simple by the separate p=19 argument. In each of the seven cases above, the residue classes making up the degree-three factor force the degree-three complement to contain a submultiset of **non-centroid** roots of total multiplicity \(2\):

- If \(U\) is squarefree, its three residual roots each have total multiplicity one. If the centroid is among them, the other two are simple; if not, any two of the three are simple.
- If \(U\) has one double and one simple root, its two-mass residue class contributes total multiplicity two from non-centroid roots when the centroid is in the residue-zero cluster.
- If \(U=(X-1)^3\), the centroid reduces to \(1\) and is simple, leaving total multiplicity two from other roots in that residue class.

Therefore, whenever \(M\ge4\), at least one of the following holds among the roots other than the centroid:
\[
\text{one root has multiplicity }2,\qquad\text{or}\qquad
\text{two distinct roots are simple}.
\]
Equivalently, the non-centroid root multiplicities have a submultiset summing to \(2\).

## 5. Intersection with the p=5 profile list

The p=5 enumerator has 3,724 profiles. Testing whether the non-centroid multiplicities contain a submultiset of sum \(2\) gives:

| p=5 reduction | All profiles | \(M\ge4\) | Ruled out in the \(M\ge4\) branch | Remaining, including \(M\le3\) |
|---|---:|---:|---:|---:|
| \(U_1\) | 1,225 | 945 | 12 | 1,213 |
| \(U_2\) | 1,225 | 945 | 12 | 1,213 |
| \(U_3\) | 1,274 | 974 | 11 | 1,263 |
| **Total** | **3,724** | **2,864** | **35** | **3,689** |

The 860 profiles with \(M\le3\) are deliberately retained: the \(X^{17}U\) reduction above requires \(M\ge4\). The 35 exclusions are only a finite-prime necessary-condition filter, not a proof that any surviving profile lifts.

Reproduce with:
    python research/casas-alvero/degree20_p5_p17_Mge4_filter.py --csv /tmp/degree20-p5-p17-Mge4.csv

The script is standard-library Python and checks the profile counts and table totals. Its assumptions are explicitly limited to the cited p-adic normalisation lemma, the maximum-multiplicity bound, and the simple-centroid result.


## Literature inputs

The p-adic integrality/normalisation used in Section 1 is Jandhyala's Lemma 2.1. The global degree-20 multiplicity cap M <= 6 used by the p=5 profile analysis is Theorem B of the same preprint: V. Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees 8p^a* (20 December 2026), https://hexagonmath.org/2612.04894v1. The simple-centroid input used in Section 4 is proved separately in research/casas-alvero/degree20_p19_simple_root.md.
