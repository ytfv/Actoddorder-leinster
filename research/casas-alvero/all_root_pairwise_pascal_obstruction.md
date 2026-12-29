# Pairwise Pascal obstruction for arbitrary root labels

**Status:** An unconditional characteristic-zero, all-degree necessary condition for every complete assignment of the high-order Casas–Alvero witnesses. It extends the existing two-interior-label Pascal inequality to *any* two distinct root labels. It is not a proof of the unrestricted conjecture.

## Theorem

Let \(f\in\mathbb C[X]\) be monic of degree \(n\ge2\), with at least two distinct roots
\[
\alpha_1,\ldots,\alpha_r
\]
of positive multiplicities \(m_1,\ldots,m_r\). Put
\[
M=\max_i m_i,\qquad \delta=n-M.
\]
For each \(k=1,\ldots,\delta\), choose any root label \(\omega_k\) such that
\[
f^{(n-k)}(\omega_k)=0.
\]
Such a choice exists for a Casas–Alvero polynomial, since \(1\le n-k\le n-1\). Let
\[
K_i=\{k\in\{1,\ldots,\delta\}:\omega_k=\alpha_i\}.
\]
The sets \(K_i\) partition \(\{1,\ldots,\delta\}\).

Then for **every pair of distinct root labels** \(\alpha_a,\alpha_b\),
\[
\boxed{m_a+m_b+|K_a|+|K_b|\le n.}\tag{1}
\]

Unlike the previously recorded interior-root version, (1) does not assume either selected root is in the convex-hull interior. It is a statement about the same fixed marked witness assignment, not about separately re-choosing witnesses for each pair.

## Proof

Fix distinct labels \(a,b\), and write \(u=m_a\), \(v=m_b\). An affine change of variable sends \(\alpha_a,\alpha_b\) to \(0,1\). It preserves multiplicities and the incidence \(f^{(q)}(\omega)=0\), so we may work with a polynomial \(F\) satisfying
\[
F(X)=\sum_{j=u}^{n}A_jX^j,\qquad A_uA_n\ne0,
\]
and with the selected labels at \(0\) and \(1\).

For \(k\in K_a\), the derivative \(F^{(n-k)}\) vanishes at zero. Since \(n-k\ge M\ge u\), its value at zero is
\[
F^{(n-k)}(0)=(n-k)!\,A_{n-k}.
\]
Characteristic zero therefore gives \(A_{n-k}=0\).

Let
\[
K_R=\{1,\ldots,\delta\}\setminus(K_a\cup K_b),\quad
d=M-u,\quad s=|K_R|,
\]
and put
\[
Q_b=\{n-k:k\in K_b\},\qquad Q_R=\{n-k:k\in K_R\}.
\]
All elements of \(Q_b\cup Q_R\) lie in \(\{M,\ldots,n-1\}\). After the coefficients forced to zero by \(K_a\) are removed, the only possible nonzero coefficient indices are
\[
C=\{u,u+1,\ldots,M-1\}\cup Q_b\cup Q_R\cup\{n\}. \tag{2}
\]
This set has \(d+|K_b|+s+1\) elements.

Because \(1\) is a root of multiplicity \(v\),
\[
F^{(q)}(1)=0\qquad(0\le q<v).
\]
Also \(F^{(n-k)}(1)=0\) for every \(k\in K_b\), so these give the additional rows indexed by \(Q_b\). Since every element of \(Q_b\) is at least \(M\ge v\), these additional rows are distinct from \(0,\ldots,v-1\).

Suppose (1) fails. Since all quantities are integers,
\[
u+v+|K_a|+|K_b|\ge n+1.
\]
Using \(|K_a|+|K_b|+s=\delta=n-M\), this is equivalent to
\[
v\ge M-u+s+1=d+s+1. \tag{3}
\]
Thus all rows in
\[
R=\{0,1,\ldots,d+s\}\cup Q_b \tag{4}
\]
are available vanishing-derivative conditions. Equations (2) and (4) show
\[
|R|=d+s+1+|K_b|=|C|.
\]

Write the elements of \(R\) and \(C\) in strictly increasing order:
\[
r_1<\cdots<r_t,\qquad c_1<\cdots<c_t.
\]
They satisfy \(r_i\le c_i\) for every \(i\). Here is the index check. The first \(d\) rows \(0,\ldots,d-1\) are no larger than the first \(d\) columns \(u,\ldots,M-1\), since \(u\ge1\). The next \(s+1\) rows are \(d,\ldots,d+s\); the next \(s+1\) columns are the first \(s+1\) elements of \(Q_b\cup Q_R\cup\{n\}\). Those columns are distinct integers at least \(M\), whereas \(d+s\le M-1\) by (3) and \(v\le M\). Finally, the remaining \(|Q_b|\) columns are the largest \(|Q_b|\) elements of \(Q_b\cup Q_R\cup\{n\}\), so their \(i\)-th element is at least the \(i\)-th element of its subset \(Q_b\). This proves the componentwise inequalities.

We use the following Pascal-minor fact.

**Pascal-minor lemma.** If \(r_1<\cdots<r_t\) and \(c_1<\cdots<c_t\) are nonnegative integers with \(r_i\le c_i\), then
\[
\det\left[\binom{c_j}{r_i}\right]_{i,j=1}^t>0. \tag{5}
\]
Indeed, in the planar directed lattice graph with steps \((x,y)\to(x+1,y)\) and \((x,y)\to(x+1,y-1)\), the number of paths from \((0,r_i)\) to \((c_j,0)\) is \(\binom{c_j}{r_i}\). The Lindström–Gessel–Viennot determinant counts vertex-disjoint path families. Planarity forces such a family to connect sources and sinks in order. At least one such family exists: for each \(i\), first take \(c_i-r_i\) horizontal steps at height \(r_i\), then \(r_i\) down-right steps. These paths are pairwise vertex-disjoint because both the \(r_i\) and \(c_i\) increase strictly. Hence the determinant is positive.

For each \(q\in R\), divide the equation \(F^{(q)}(1)=0\) by \(q!\). In the coefficient variables \((A_{c_j})_{j=1}^t\), its matrix is exactly
\[
\left[\binom{c_j}{r_i}\right]_{i,j=1}^t.
\]
By (5) this matrix is invertible. Therefore every \(A_{c_j}\) is zero, contradicting \(A_n\ne0\). This proves (1). \(\square\)

No convex-hull, real-rootedness, p-adic, or degree-specific hypothesis enters this proof.

## Maximal-root dispersion corollary

Choose a label \(h\) with \(m_h=M\), and put
\[
e=\delta-|K_h|=\sum_{j\ne h}|K_j|.
\]
Applying (1) to \(h\) and each \(j\ne h\) gives
\[
m_j+|K_j|\le \delta-|K_h|=e.
\]
Summing over all \(j\ne h\), and using \(\sum_{j\ne h}m_j=\delta\), yields
\[
\delta+e\le(r-1)e.
\]
Consequently
\[
\boxed{\delta\le(r-2)e,\qquad
e\ge\left\lceil\frac{\delta}{r-2}\right\rceil.}\tag{6}
\]
In particular, \(r=2\) is impossible: then (6) would say \(\delta\le0\). If \(r=3\), equality forces \(e=\delta\), so the maximum-multiplicity root receives **none** of the high-order witnesses, and every other label satisfies \(m_j+|K_j|=\delta\).

The useful content of (6) is witness dispersal: regardless of where the maximum-multiplicity root lies geometrically, a definite fraction of the orders \(n-\delta,\ldots,n-1\) must be witnessed away from it. Any future local or cross-prime argument that forces too many of these same marked orders onto a maximum-multiplicity root would contradict (6).

## Hostile combinatorial check: the pair inequalities do not finish the proof

The conditions (1), the weighted-centroid equation, and the basic convex-hull requirement of at least two interior labels are not by themselves contradictory.

Take degree \(n=16\), multiplicities
\[
(m_i)=(4,4,3,3,2),
\]
and real root locations
\[
(\alpha_i)=\left(-1,1,0,-\frac25,\frac35\right).
\]
The weighted centroid is exactly zero:
\[
\sum_i m_i\alpha_i=-4+4+0-\frac65+\frac65=0.
\]
The three labels \(0,-2/5,3/5\) lie in the relative interior of the convex hull \([-1,1]\). Here \(M=4\) and \(\delta=12\). Consider the high-order witness-count vector
\[
(|K_i|)=(0,0,5,3,4).
\]
It has total \(12\), and the centroid label \(0\) can be assigned \(k=1\), as required for the unique root of \(f^{(15)}\). The quantities \(m_i+|K_i|\) are
\[
(4,4,8,6,6),
\]
whose pairwise sums are all at most \(14<16\). Thus the pairwise inequalities and these elementary geometric constraints admit a combinatorial model.

This is **not** a Casas–Alvero polynomial or a claimed witness system: no derivative equations have been solved. It is a counterexample only to the proposed shortcut of deriving a contradiction from (1), the centroid relation, and the convex-hull count alone. More global derivative information is essential.

A second tempting shortcut is also false: a polynomial with \(s\) nonzero terms need not have at most \(s-1\) distinct nonzero complex roots. The two-term polynomial \(X^d-1\) has \(d\) distinct nonzero roots. The valid sparse-support multiplicity estimate in the existing checkpoint concerns the multiplicity of one specified nonzero root; it must not be promoted to a bound on the number of distinct roots.

## Exact regression and remaining obstacle

all_root_pairwise_pascal_audit.py checks every combinatorial Pascal-minor shape arising from the proof for \(2\le n\le12\), using integer-only Bareiss elimination. It checks 68,821 determinants, all strictly positive; the minimum is \(1\). The audit also verifies the rational-centroid combinatorial model above. This finite regression checks indexing and arithmetic; (5) is the all-size proof.

The extension gives a uniform pairwise constraint for every pair of labels, but summing those constraints only yields a useful bound when \(r\) is small. For growing \(r\), (6) allows the number of off-maximum witnesses to be distributed among many labels. The unresolved step is to combine this global marked-witness distribution with additional derivative equations or with the same labels' simultaneous residue/lift requirements at distinct primes. No unconditional contradiction for \(r\ge4\), no degree bound uniform in \(r\), and no exact counterexample to the Casas–Alvero conjecture is established here.
