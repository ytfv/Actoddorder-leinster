# All-label Pascal witness budget

**Status:** unconditional characteristic-zero necessary condition, assuming only the elementary Gauss–Lucas theorem (whose boundary form is proved below). This extends the pairwise interior-label inequality to *every* pair of distinct root labels. It gives global witness-budget bounds but does not solve the unrestricted conjecture.

## Setup and boundary-witness lemma

Let \(f\in\mathbb C[X]\) be monic, nontrivial and Casas–Alvero of degree \(n\). Write its distinct root labels as \(a_1,\ldots,a_r\), with positive multiplicities \(m_i\), and put
\[
M=\max_i m_i,\qquad \delta=n-M.
\]
The relative interior and boundary below are taken in the affine span of the root labels.

We first justify the geometric input used by the witness assignment. The centroid of the roots, counted with multiplicity, is the centroid of the roots of every nonconstant derivative. It lies in the relative interior of the original root hull. By Gauss–Lucas, every root of every derivative also lies in that hull.

**Boundary lemma.** If \(a_i\) is a boundary root label of multiplicity \(m_i\), then
\[
f^{(q)}(a_i)\ne0\qquad(m_i\le q\le n-1).
\]

To see the strict boundary step, choose an **ambient** supporting line \(L\) of the original root hull through \(a_i\), with the hull on one side and the centroid strictly on the inner side. If the hull is two-dimensional, take any supporting line at \(a_i\). If the root labels are collinear, take the line perpendicular to their affine line through the endpoint \(a_i\); the segment lies in one of its closed half-planes and its centroid lies strictly inside that half-plane. In either case, use a complex affine coordinate in which \(L\) is the real axis, \(a_i=0\), and all roots of the polynomial under consideration lie in \(\{\operatorname{Im}z\ge0\}\). Its centroid is strictly above \(L\), so at least one of its roots is strictly above \(L\). If \(P(0)\ne0\), then
\[
\frac{P'(0)}{P(0)}
 =\sum_\rho\frac{\operatorname{mult}_P(\rho)}{-\rho}
\]
has strictly positive imaginary part: for \(\rho=x+iy\), \(y\ge0\), the imaginary part of \(-1/\rho\) is \(y/(x^2+y^2)\). Thus \(P'(0)=0\) forces \(P(0)=0\). Apply this step backwards from \(f^{(q)}\) to \(f^{(q-1)},\ldots,f^{(m_i)}\); all intermediate derivative roots lie in the original hull and have the same centroid, so the same supporting line and strict-half-plane argument applies. This would force \(f^{(m_i)}(a_i)=0\), contrary to the exact multiplicity \(m_i\).

Consequently, for every \(1\le k\le\delta\), any common root of \(f\) and \(f^{(n-k)}\) is an interior root label, since \(n-k\ge M\ge m_i\) at every boundary label. Choose one such witness for each \(k\). Let \(K_i\subseteq\{1,\ldots,\delta\}\) be the set assigned to label \(a_i\), and write \(\kappa_i=|K_i|\). Then the \(K_i\) for interior labels partition \(\{1,\ldots,\delta\}\), while \(K_i=\varnothing\) and \(\kappa_i=0\) for every boundary label.

## Theorem: pairwise budget for all root labels

For **every** pair of distinct root labels \(a_i,a_j\), whether interior or boundary,
\[
\boxed{m_i+m_j+\kappa_i+\kappa_j\le n.}\tag{1}
\]

This includes the pairwise interior inequality, but the statement is stronger: one or both selected labels may be on the hull boundary. Boundary labels simply have empty assigned witness sets.

### Allocation-free strengthening for full witness sets

For each root label (including a boundary label) define
[
W_i={kin{1,ldots,delta}:f^{(n-k)}(a_i)=0}.
]
By the boundary lemma, (W_i=arnothing) whenever (a_i) is on the hull boundary. For any two distinct labels (i,j), choose the high-derivative assignment so that every index in (W_icup W_j) is assigned to one of its witnessing labels (if it lies in both, choose either); assign each remaining index to any interior witness, which exists. Applying (1) to this assignment gives the stronger, assignment-independent statement
[
oxed{m_i+m_j+|W_icup W_j|le n.}	ag{1'}
]
Thus whenever (m_i+m_j>M), at least
[
oxed{m_i+m_j-M}
]
of the (delta) high-derivative orders have no witness at either selected label and must be witnessed at other interior labels. Unlike (1), this conclusion is independent of how a single witness is chosen for each derivative order. It extends the full-witness-set union strengthening to pairs that include boundary roots.

### Pascal-minor lemma

For strictly increasing nonnegative integer sequences
\[
r_1<\cdots<r_s,\qquad c_1<\cdots<c_s,\qquad r_\ell\le c_\ell,
\]
one has
\[
\det\left[\binom{c_j}{r_i}\right]_{i,j=1}^s>0.\tag{2}
\]
A self-contained proof uses the Lindström–Gessel–Viennot path determinant. In the directed lattice with steps \((x,y)\to(x+1,y)\) and \((x,y)\to(x+1,y-1)\), the number of paths from \((0,r)\) to \((c,0)\) is \(\binom cr\). For each \(\ell\), take the path that first makes \(c_\ell-r_\ell\) horizontal steps and then \(r_\ell\) down-right steps. The componentwise inequalities and strict ordering make these paths vertex-disjoint. Planarity forces every vertex-disjoint family to preserve source/sink order, so the determinant counts a nonempty set of positive-sign families. This proves (2).

### Proof of (1)

Fix two distinct labels and apply an affine change of variable sending them to \(0\) and \(1\). This preserves root multiplicities and all common-root incidences. Write the transformed polynomial as
\[
F(X)=\sum_{j=u}^n A_jX^j,\qquad A_n\ne0,
\]
where \(u=m_i\), \(v=m_j\), and \(M\) is unchanged. Put \(d=M-u\). The multiplicity at zero gives \(A_j=0\) for \(j<u\).

Let
\[
Q_i=\{n-k:k\in K_i\},\quad
Q_j=\{n-k:k\in K_j\},\quad
Q_R=\{n-k:k\notin K_i\cup K_j\},
\]
and \(s=|Q_R|=\delta-\kappa_i-\kappa_j\). The three sets are disjoint subsets of \(\{M,\ldots,n-1\}\). Every \(q\in Q_i\) gives \(F^{(q)}(0)=0\), hence \(A_q=0\). Therefore all possibly nonzero coefficients of \(F\) have exponents in
\[
C=\{u,u+1,\ldots,M-1\}\ \cup\ Q_j\ \cup\ Q_R\ \cup\{n\}.\tag{3}
\]

Suppose (1) fails. Since all quantities are integers,
\[
u+v+\kappa_i+\kappa_j\ge n+1,
\]
which is equivalent to
\[
v\ge d+s+1.\tag{4}
\]
At \(X=1\), the root multiplicity \(v\) gives \(F^{(q)}(1)=0\) for \(0\le q<v\), and the assigned witnesses give \(F^{(q)}(1)=0\) for every \(q\in Q_j\). Thus all rows indexed by
\[
R=\{0,1,\ldots,d+s\}\ \cup\ Q_j\tag{5}
\]
annihilate the coefficient vector \((A_c)_{c\in C}\). By (4) and \(v\le M\), \(d+s\le M-1\). The row and column sets have equal cardinality:
\[
|R|=d+s+1+\kappa_j=|C|.
\]

List \(R\) and \(C\) increasingly. Their entries satisfy the componentwise condition \(R_\ell\le C_\ell\). For the first \(d\) positions this is \(0,\ldots,d-1\le u,\ldots,M-1\). For the next \(s+1\) positions, the row indices are \(d,\ldots,d+s\), while the corresponding columns are among \(Q_j\cup Q_R\cup\{n\}\), all at least \(M\). For the remaining positions, write \(q_1<\cdots<q_{\kappa_j}\) for \(Q_j\), and let \(t_1<\cdots<t_{\kappa_j}\) be the elements remaining after deleting the first \(s+1\) elements of \(Q_j\cup Q_R\cup\{n\}\). Then \(q_\ell\le t_\ell\): if \(q_\ell\) survives the deletion, at most \(\ell-1\) elements of \(Q_j\) and at most \(s\) elements of \(Q_R\) precede it, so after deleting \(s+1\) elements at most \(\ell-2\) retained elements precede it; if it does not survive, it is smaller than every retained element. This proves the required componentwise ordering.

The coefficient of \(X^q\) in \(F^{(q)}(1)/q!\) is \(\binom jq\). Hence the square matrix of the selected equations, with rows \(R\) and columns \(C\), is exactly the Pascal matrix in (2), so is invertible. All coefficients \(A_c\) for \(c\in C\) must vanish, contradicting \(A_n\ne0\). This proves (1).

## Global witness-budget corollaries

Set \(x_i=m_i+\kappa_i\). Equation (1) says \(x_i+x_j\le n\) for every pair of distinct labels. Therefore, for every subset \(S\) of \(s\ge2\) root labels,
\[
\sum_{i\in S}(m_i+\kappa_i)\le\frac{s n}{2}.
\]
Since \(\sum_i\kappa_i=\delta\), this gives the tail bound
\[
\boxed{\sum_{i\notin S}\kappa_i
\ \ge\
\max\!\left(0,\ \sum_{i\in S}m_i+\delta-\frac{s n}{2}\right).}\tag{6}
\]
The left side counts high-derivative witnesses that must be assigned outside \(S\).

In particular, order the root labels by decreasing multiplicity \(m_{(1)}=M\ge m_{(2)}\ge\cdots\). Taking \(S\) to be the \(s\) largest-multiplicity labels gives
\[
\boxed{\sum_{i\notin S}\kappa_i
\ \ge\
\max\!\left(0,\ \sum_{j=2}^{s}m_{(j)}-\frac{s-2}{2}n\right).}\tag{7}
\]
For \(s=2\), at least \(m_{(2)}\) of the \(\delta\) high-derivative witnesses must be assigned outside the two largest-multiplicity labels. This is especially restrictive when the maximum-multiplicity label is interior.

Summing (1) over all partners of a fixed label (a_i) gives another useful cap. Since (sum_j(m_j+kappa_j)=n+delta),
[
(r-2)(m_i+kappa_i)le (r-2)n-delta,
qquad
m_i+kappa_ile n-rac{delta}{r-2}
quad(rge3).	ag{7a}
]
For a maximum-multiplicity label (m_i=M), this becomes
[
oxed{kappa_ilerac{r-3}{r-2},delta.}	ag{7b}
]
Thus, if a maximum-multiplicity label is interior, at least (lceildelta/(r-2)ceil) of the high-derivative witnesses must be assigned to other interior labels. In particular, with four distinct labels at most half of these witnesses can be assigned to a maximum-multiplicity label.

There is also a geometric consequence. Let \(I\) be the set of interior labels, \(t=|I|\), and let \(B\) be the total multiplicity of boundary labels. Since all \(\delta\) witnesses are assigned inside \(I\),
\[
\sum_{i\in I}(m_i+\kappa_i)=(n-B)+\delta=2n-M-B.
\]
For \(t\ge2\), summing (1) over all pairs in \(I\) yields
\[
\boxed{M+B\ge\frac{4-t}{2}\,n.}\tag{8}
\]
For \(t=2\), (8) says \(B\ge\delta\). Thus a maximum-multiplicity root cannot be interior when there are exactly two interior labels: if it were, the positive multiplicity of the other interior label would make \(B<\delta\). For \(t=3\), the new restriction is \(M+B\ge n/2\). For \(t\ge4\), this aggregate inequality is vacuous.

### Overlap-sensitive aggregate bound

The full-set form (1') gives a refinement when some high derivative has more than one interior common-root witness. For (k=1,ldots,delta), let
[
d_k=|{iin I:kin W_i}|,
]
where (I) is the set of (t) interior labels. The boundary lemma gives (d_kge1). Summing (1') over all pairs in (I) and counting, for each fixed (k), the pairs containing at least one of its (d_k) witness labels yields the exact inequality
[
(t-1)sum_{iin I}m_i+
sum_{k=1}^{delta}
left[inom t2-inom{t-d_k}{2}ight]
le inom t2 n.
	ag{9}
]
For (d_k=1), the bracket is (t-1). Define the excess
[
Psi_t(d)=inom t2-inom{t-d}{2}-(t-1)
=rac{(d-1)(2t-d-2)}2.
]
Since (sum_{iin I}m_i=n-B) and (delta=n-M), (9) is equivalent to
[
oxed{M+Bge rac{4-t}{2}n+
rac1{t-1}sum_{k=1}^{delta}Psi_t(d_k).}
	ag{10}
]
In particular, if (E) high-derivative orders have at least two distinct interior witnesses, then
[
oxed{M+Bge rac{4-t}{2}n+rac{t-2}{t-1}E.}
	ag{11}
]
For (t=3), every order witnessed at two or three interior labels contributes (1/2) to the lower bound (M+Bge n/2). This does not force (E>0); the condition is deliberately conditional, and records exactly how multiple common roots of the same derivative strengthen the geometric mass requirement.

### Hostile model for the witness-budget inequalities

The pairwise budgets alone do not bound the interior-label count. For every (tge4), take a root configuration with three boundary labels at the vertices (1,omega,omega^2) of a triangle ((omega^3=1)), and (t) interior labels
[
0,quad epsilonzeta^0,ldots,epsilonzeta^{t-2},
qquad zeta=e^{2pi i/(t-1)},
]
where (epsilon>0) is sufficiently small. Give the centroid label (0) multiplicity (2), and every other label multiplicity (1). The centroid is (0), since both the boundary triangle and the small regular ((t-1))-gon have sum zero. Here (n=t+4), (M=2), and (delta=t+2).

As an abstract witness-count allocation, set (kappa_0=2), give one other interior label count (2), and give each of the remaining (t-2) interior labels count (1); assign (k=1) to (0), (k=2) to that second label, and distribute the remaining (k)'s to fill these counts. The counts sum to (delta). The values (m_i+kappa_i) are at most (4,3,2) on the interior labels and (1) on the boundary labels, so every pairwise budget (1) holds because (nge8).

This is **not** asserted to be a Casas–Alvero polynomial or an actual realization of the higher-derivative witness incidences. It is a geometric/multiplicity/assignment model showing exactly that the pairwise budget inequalities, even with the centroid-root and multiplicity-two first-derivative witness built in, cannot by themselves control (t). In the abstract set-system model, take W_i=K_i for the chosen partition of {1,...,δ}; the full-set union bounds (1') and the overlap-sensitive bound (10) are then also satisfied, since every d_k=1. Thus even those allocation-free consequences do not rule out t→∞. This is not a CA polynomial: the missing information is in the actual higher-derivative equations, not in further summation of the witness budgets.

## Exact audit and remaining obstacle

The repository's pairwise_pascal_witness_certificate.py was rerun against the current checkpoint. It checked 11,736 relevant Pascal minors for all degree/multiplicity/assignment shapes through degree 10 using exact Bareiss integer elimination; every determinant was positive, the minimum was 1, and the largest matrix dimension was 10. This finite audit is reproducibility evidence only; the all-size result rests on the path-determinant proof above, not extrapolation from the search.

The extension from two interior labels to arbitrary selected pairs is what makes (6)–(8) global witness-budget restrictions. It still does not bound \(t\) uniformly. For \(t\ge4\), (8) supplies no contradiction, and the tail bounds can be satisfied by allocations in which the derivative witnesses move among many interior labels. The remaining mathematical problem is to couple the complete consecutive family of higher-derivative equations at three or more interior labels. Root-value interpolation alone is insufficient (multipoint_pascal_extension_counterexample.md gives a rank-collapse example), and even adding selected high-derivative rows is insufficient (multipoint_high_derivative_rank_counterexample.md gives an exact polynomial where the extra rows remain dependent). The tensor dimension still grows with the number of interior labels, and the p-adic marked-witness constraints still lack an unconditional cross-prime conflict.

No full proof or characteristic-zero counterexample is claimed. No conjectural lemma is used: the boundary-witness step and the all-size Pascal-minor statement are proved in this note.