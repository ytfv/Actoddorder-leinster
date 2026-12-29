# Exact hostile model for simultaneous three-prime marked cluster constraints

**Status (29 December 2026).** This is an exact countermodel to a proposed *coarse-constraint* contradiction, not a Casas–Alvero polynomial and not a conjecture counterexample. It simultaneously realizes three near-critical two-block p-adic partitions, the exceptional cofactor congruences, the marked order-\(q_p\) witness locations, the first marked descent-number divisibilities, the all-label Pascal load inequalities, the centroid/boundary geometry, and equality of the root and selected-skeleton diameters at every finite rational place. The actual Hasse witness equations fail already at order \(n-2\), as explicitly certified below.

The point is methodological: **even the first descent-number congruence at every prime, together with cross-prime partition connectivity and the existing count/geometry/diameter constraints, does not force an incompatibility.** A successful cross-prime proof must use the higher lift-level derivative equations, not just these coarse residue data.

## 1. Degree and prime-power data

Take
\[
q_2=2^{10}=1024,\qquad q_3=3^6=729,\qquad q_5=5^4=625,
\]
and
\[
n=q_2q_3q_5=466\,560\,000,\qquad
\delta=\frac{q_2+q_3+q_5}{2}=1189,\qquad
M=n-\delta=466\,558\,811.
\]
Each prime power is in the near-critical interval:
\[
q_p\le\delta<2q_p\quad(p=2,3,5).
\]
The contracted degrees satisfy exactly the exceptional congruences required by the near-critical two-cluster theorem:
\[
\frac n{q_2}=455625\equiv1\pmod2,\quad
\frac n{q_3}=640000\equiv1\pmod3,\quad
\frac n{q_5}=746496\equiv1\pmod5.
\]
Also \(\delta>q_p\) for all three primes, so this does not use the already excluded endpoint \(\delta=q_p\).

## 2. Four root labels and three compatible two-block partitions

Use four labels \(A,X,Y,Z\), with multiplicities
\[
m_A=M,\qquad m_X=165=\delta-q_2,\qquad
m_Y=460=\delta-q_3,\qquad
m_Z=564=\delta-q_5.
\]
These positive multiplicities sum to \(n\).

Give the labels the following rational (in fact integral) coordinates:
\[
a_A=0,\qquad a_X=8,\qquad a_Y=423,\qquad a_Z=6\,617\,525.
\]
The weighted centroid is exactly \(a_X=8\), because
\[
165\cdot8+460\cdot423+564\cdot6\,617\,525
=3\,732\,480\,000=8n.
\]
The real convex hull is the segment \([0,6\,617\,525]\): \(A,Z\) are its boundary labels and \(X,Y\) are two distinct relative-interior labels. Thus the model has the required centroid root, two interior labels, and a boundary maximum-multiplicity root.

For each prime, the residue partition and block masses are:

| Prime | Heavy block (residue) | Light block (residue) | Masses |
|---|---|---|---|
| \(2\) | \(\{A,X\}\) (0) | \(\{Y,Z\}\) (1) | \(n-1024,\ 1024\) |
| \(3\) | \(\{A,Y\}\) (0) | \(\{X,Z\}\) (2) | \(n-729,\ 729\) |
| \(5\) | \(\{A,Z\}\) (0) | \(\{X,Y\}\) (3) | \(n-625,\ 625\) |

All within-block coordinate differences are divisible by the relevant prime, and every cross-block difference is a unit at that prime. Thus the displayed blocks are exactly the residue classes in the integral model at \(2,3,5\), and both block masses are divisible by the required \(q_p\).

The cross-prime incidence hypergraph has four edges
\[
A=(H_2,H_3,H_5),\quad
X=(H_2,L_3,L_5),\quad
Y=(L_2,H_3,L_5),\quad
Z=(L_2,L_3,H_5).
\]
It is connected, and every block vertex has degree two. So the connectivity theorem for simultaneous residue partitions is respected; connectivity does not imply a contradiction. Notice also that the three light blocks are pairwise intersecting but have empty triple intersection:
\[
L_2\cap L_3=\{Z\},\quad
L_2\cap L_5=\{Y\},\quad
L_3\cap L_5=\{X\},\quad
L_2\cap L_3\cap L_5=\varnothing.
\]

## 3. One common marked witness assignment satisfying all three first-layer constraints

Let the high derivative indices be \(1,\ldots,\delta\). Define
\[
T_2=\{2,3,\ldots,164\}\cup\{625,1024\},
\qquad
T_3=\{1,\ldots,1189\}\setminus T_2,
\qquad
T_5=\{1,\ldots,1189\}.
\]
Then \(|T_2|=165\), \(|T_3|=1024\), and the sets \(T_2,T_3\) partition all high indices.

Use one and the same original-label assignment \(\sigma(k)\):
\[
\sigma(k)=
\begin{cases}
Y,&k\in T_2,\\
X,&k\in T_3.
\end{cases}
\]
In particular:
- \(k=1024=q_2\) is witnessed at \(Y\in L_2\);
- \(k=729=q_3\) is witnessed at \(X\in L_3\);
- \(k=625=q_5\) is witnessed at \(Y\in L_5\);
- \(k=1\) is witnessed at \(X\), the weighted centroid.

These are exactly the marked order-\(q_p\) locations forced by the near-critical two-cluster reductions. The pairwise products \(q_pq_{p'}\) all exceed \(\delta\), so no common high derivative index is simultaneously marked by two different prime powers in this deficiency range.

### First marked descent-number divisibility is also satisfied

For a subset \(T\subseteq\{1,\ldots,n-1\}\), let \(\beta_n(T)\) denote the number of permutations of \(n\) with descent set exactly \(T\). In the binary residue model, \(T_p\) is the set of indices whose chosen witnesses lie in the \(q_p\)-light block. The near-critical marked perturbation theorem requires
\[
p\mid\beta_n(T_p).
\]
The assignment above satisfies all three congruences:
\[
\boxed{
\beta_n(T_2)\equiv0\pmod2,\quad
\beta_n(T_3)\equiv0\pmod3,\quad
\beta_n(T_5)\equiv0\pmod5.
}
\tag{1}
\]

The exact verifier computes these residues without constructing the enormous descent numbers. If
\(T=\{t_1<\cdots<t_{s-1}\}\), put
\(C_0=0,C_j=t_j\ (j<s),C_s=n\). The standard descent determinant is
\[
\beta_n(T)=
\det\left[\binom{C_j}{C_{i-1}}\right]_{1\le i,j\le s}.
\]
This matrix is upper Hessenberg with ones on the subdiagonal. Its determinant is computed modulo \(p\) by an \(O(s^2)\) recurrence, with each binomial reduced by Lucas' theorem. The script independently checks the determinant formula against direct permutation enumeration for every descent set through \(n=6\).

## 4. All-label witness-load budgets and finite-place diameters

The abstract witness loads are
\[
|K_A|=|K_Z|=0,\qquad |K_X|=1024,\qquad |K_Y|=165.
\]
They sum to \(\delta\). Every nonmaximum label satisfies the individual capacity \(m_i+|K_i|\le\delta\):
\[
m_X+|K_X|=1189,\quad m_Y+|K_Y|=625,\quad m_Z+|K_Z|=564.
\]
The all-label pairwise Pascal budgets
\[
m_i+m_j+|K_i|+|K_j|\le n\qquad(i\ne j)
\]
also hold for all six pairs; the tight pair is \((A,X)\), where equality holds:
\[
m_A+m_X+|K_X|=M+165+1024=n.
\]
All high-order assigned labels are interior, as required by the boundary-witness restriction.

The root set and abstract selected skeleton \(\{A,X,Y\}\) both have pairwise-difference gcd equal to \(1\):
\[
\gcd\{a_i-a_j:i<j\}=1,\qquad
\gcd(8,423,415)=1.
\]
All coordinates are integers. Hence at every finite rational prime, both the full root set and this skeleton have \(p\)-adic diameter exactly \(1\). At the real place their diameters are
\[
D_{\rm roots}=6\,617\,525,\qquad
D_{\rm skeleton}=423,\qquad
\frac{D_{\rm skeleton}}{D_{\rm roots}}
=\frac{423}{6\,617\,525}.
\]
Thus even a very strong Archimedean concentration of the selected skeleton, together with the numerical finite-place diameter equality, is compatible with the three-prime coarse model.

## 5. Why this is not a CA polynomial

The four-label polynomial with this root data is
\[
f(X)=X^M(X-8)^{165}(X-423)^{460}(X-6\,617\,525)^{564}.
\]
It is **not** Casas–Alvero. The order-\((n-2)\) Hasse derivative is the quadratic
\[
f^{[n-2]}(X)=\binom n2X^2-(n-1)SX+e_2,
\]
where
\[
S=\sum_i m_i a_i=8n,\qquad
e_2=\frac{S^2-\sum_i m_i a_i^2}{2}.
\]
Its exact values at the four distinct roots are
\[
\begin{array}{c|r}
A&6\,953\,354\,233\,489\,414\,800\\
X&-12\,349\,226\,780\,665\,200\\
Y&18\,744\,804\,501\,476\,571\,334\,800\\
Z&4\,766\,231\,573\,841\,158\,162\,627\,401\,414\,800
\end{array}
\]
and none is zero. Since every root of \(f\) is one of these four labels, \(f\) and \(f^{[n-2]}f\) have no common root. This exact failure is why the model is a hostile test of the coarse constraints rather than a conjecture counterexample.

## 6. Exact remaining obstacle

This model shows that the following ingredients, even taken simultaneously, are not enough:
1. near-critical two-block clustering for three distinct prime powers;
2. the exceptional cofactor congruences \(n/q_p\equiv1\pmod p\);
3. connected cross-prime block incidence;
4. the marked order-\(q_p\) witness locations;
5. the first descent-number divisibilities \(p\mid\beta_n(T_p)\);
6. all-label Pascal witness-load inequalities and nonmaximum-root capacities;
7. the centroid/convex-hull restrictions and equality of finite-place root/skeleton diameters.

The remaining missing ingredient is the actual simultaneous system
\[
f^{[n-k]}(a_{\sigma(k)})=0\qquad(1\le k\le\delta),
\]
or a higher \(p\)-adic lift of these equations strong enough to make the three prime reductions incompatible. The exact polynomial above violates one of those equations, already at \(k=2\). The research frontier is therefore not a counting or partition-connectivity contradiction; it is a lift-level algebraic compatibility problem for the same marked original labels.

**No unrestricted Casas–Alvero proof or characteristic-zero counterexample is claimed.**
