# Generic rank of the selected-root tensor: a functional-digraph bound

**Status:** An all-size theorem about the *generic leading observability matrix* for the selected-root tensor recurrence. It is not a characteristic-zero Casas–Alvero proof and it does not assert the bound at a special CA root configuration. Its purpose is to quantify how much generic tensor-rank compression is possible.

This is complementary to the finite-window selected-witness estimate in \`interior_witness_tensor_bound.md\`: it studies the leading matrix of that selected tensor, for arbitrary selected size \(t\), rather than changing its finite-window specialization argument.

## Theorem

Let \(r\ge2\), let \(a_1,\ldots,a_r\) be algebraically independent over \(\mathbb Q\), and let \(I\subseteq\{1,\ldots,r\}\) have size \(t\ge1\). Put
\[
d=r-1,\qquad D=d^t.
\]
For each \(i\in I\), let \(L_i\) be the leading companion matrix of the root-indexed coefficient recurrence
\[
(k+1)g_{k+1,i}
=\sum_{j=0}^{d-1}\bigl(b_{ij}-(k-j)A_{i,j+1}\bigr)g_{k-j,i}.
\]
Its characteristic polynomial is
\[
\chi_i(z)=\prod_{j\ne i}\bigl(z-(a_j-a_i)\bigr).
\]
Let
\[
L_I=\bigotimes_{i\in I}L_i,\qquad
e=\bigotimes_{i\in I}(1,0,\ldots,0).
\]
Define
\[
L_t=\max\left\{\left\lfloor\frac t4\right\rfloor,
                    \left\lfloor\frac t3\right\rfloor-1\right\}.
\]
(The first term makes \(L_t=0\) when \(t=1,2,3\).)

Then the Krylov-row rank of the leading tensor matrix obeys
\[
\boxed{\displaystyle
\dim_{\mathbb Q(a_1,\ldots,a_r)}
 \operatorname{span}\{e,eL_I,eL_I^2,\ldots\}
\ \ge\
\left\lceil\frac{(r-1)^t}{2^{L_t}}\right\rceil.}
\tag{1}
\]
In particular, for \(t\le3\) this rank is the full tensor dimension \(D=(r-1)^t\). For every \(t\), the largest possible multiplicity of a single eigenvalue of \(L_I\) is exactly \(2^{L_t}\).

For the time-varying tensor recurrence in the finite-window proof, let \(s\) denote the dimension over \(\mathbb Q(a_1,\ldots,a_r)(k)\) of its forward observation-row span. Clearing the standard denominator from the \(j\)-th forward row gives a polynomial row of degree at most \(tj\), with leading coefficient \(eL_I^j\) in degree \(tj\). Consequently,
\[
\boxed{\displaystyle s\ge
\left\lceil\frac{(r-1)^t}{2^{L_t}}\right\rceil.}
\tag{2}
\]
This is a generic statement over the rational-function field of root coordinates.

## Proof

### 1. Eigenvalues and the observation row

For a root label \(i\), the leading companion matrix has the companion polynomial
\[
\lambda^d+A_{i1}\lambda^{d-1}+\cdots+A_{id}
=\prod_{j\ne i}\bigl(\lambda-(a_j-a_i)\bigr).
\]
The \(d\) eigenvalues \(a_j-a_i\), \(j\ne i\), are nonzero and pairwise distinct in the rational-function field. A corresponding right eigenvector can be taken to be
\[
v_{i,j}=\bigl((a_j-a_i)^{d-1},(a_j-a_i)^{d-2},
                 \ldots,a_j-a_i,1\bigr)^{\mathsf T}.
\]
The first-coordinate observation row has nonzero value
\[
(1,0,\ldots,0)v_{i,j}=(a_j-a_i)^{d-1}\ne0.
\]
Thus every tensor eigenvector is seen by \(e\).

The tensor eigenvectors are indexed by maps
\[
\phi:I\longrightarrow\{1,\ldots,r\},\qquad \phi(i)\ne i,
\]
and form an eigenbasis of \(L_I\). Their eigenvalues are
\[
\lambda_\phi=\prod_{i\in I}(a_{\phi(i)}-a_i).
\tag{3}
\]
The row \(e\) is nonzero on every vector in this eigenbasis. If \(\rho\) is the number of distinct values among the \(\lambda_\phi\), the usual Vandermonde argument therefore gives
\[
\dim\operatorname{span}\{e,eL_I,eL_I^2,\ldots\}=\rho.
\tag{4}
\]
Indeed, within one eigenspace all columns of the Krylov matrix are proportional, while choosing one eigenvector for each distinct eigenvalue gives a nonzero Vandermonde determinant.

### 2. Eigenvalue collisions are partial functional digraphs

Represent a map \(\phi\) by a directed multigraph on the \(r\) root labels, with one edge
\[
i\longrightarrow\phi(i)
\]
from each selected vertex \(i\in I\), and no outgoing edge from an unselected vertex.

For \(u<v\), use \(a_v-a_u\) as the canonical factor attached to the undirected edge \(\{u,v\}\). Then (3) has the unique-factorization signature
\[
\lambda_\phi=(-1)^{\epsilon(\phi)}
       \prod_{u<v}(a_v-a_u)^{e_{uv}(\phi)},
\tag{5}
\]
where \(e_{uv}(\phi)\) is the number of directed edges between \(u\) and \(v\), ignoring orientation, and \(\epsilon(\phi)\) is the number of edges directed from the larger label to the smaller label, modulo two.

The linear polynomials \(a_v-a_u\), \(u<v\), are pairwise nonassociate irreducibles in
\(\mathbb Q[a_1,\ldots,a_r]\). Unique factorization shows that two products \(\lambda_\phi\) and \(\lambda_\psi\) are equal precisely when their undirected edge multisets agree and their signs in (5) agree. Thus we only need to count the possible orientations of one fixed undirected edge multiset.

Consider one connected component of that multigraph. If it has \(V\) vertices and \(E\) edges, then
\[
E=\#(\text{selected vertices in the component})\le V,
\]
because each selected vertex contributes exactly one outgoing edge. Connectedness gives \(E\ge V-1\). Hence exactly one of the following occurs:

* \(E=V-1\): the component is a tree and has exactly one unselected vertex. Every edge must point toward that unique sink, so its orientation is forced.
* \(E=V\): the component is unicyclic and every vertex is selected. Its directed structure consists of one directed cycle with trees pointing into that cycle. The tree edges are forced. A cycle of length two is the pair of opposite directed edges and has only one orientation as a map. Every cycle of length at least three has exactly two possible orientations.

Consequently, if the fixed edge multiset has \(u\) odd cycles of length at least three and \(v\) even cycles of length at least four, it gives exactly \(2^{u+v}\) maps. Reversing a cycle of length \(\ell\) changes the sign of (5) by \((-1)^\ell\). Therefore:

* If \(u=0\), all \(2^{u+v}\) maps give the same eigenvalue. Its multiplicity is \(2^v\).
* If \(u\ge1\), the maps give the two values \(\lambda\) and \(-\lambda\), equally often. Each eigenvalue has multiplicity \(2^{u+v-1}\).

The cycles are vertex-disjoint, every odd cycle counted by \(u\) uses at least three selected vertices, and every even cycle counted by \(v\) uses at least four. Hence
\[
3u+4v\le t.
\]
When \(u=0\), the eigenvalue multiplicity is at most \(2^{\lfloor t/4\rfloor}\). When \(u\ge1\), it is at most
\[
2^{u+v-1}\le 2^{\lfloor t/3\rfloor-1}.
\]
Thus every eigenvalue in (3) has multiplicity at most \(2^{L_t}\).

This maximum is attained. For the first branch, take \(\lfloor t/4\rfloor\) disjoint directed 4-cycles and send any remaining selected vertices into one of those cycles; reversing any 4-cycle leaves (5) unchanged. For the second branch, take \(\lfloor t/3\rfloor\) disjoint directed 3-cycles and attach any remaining selected vertices as in-trees; the \(2^{\lfloor t/3\rfloor}\) orientations split evenly between the two signs. Thus the largest eigenvalue multiplicity is exactly \(2^{L_t}\).

There are \(D=(r-1)^t\) maps \(\phi\). If no eigenvalue is attained more than \(2^{L_t}\) times, there are at least \(\lceil D/2^{L_t}\rceil\) distinct eigenvalues. Combining this with (4) proves (1).

### 3. Transfer to the time-varying observability rows

For each selected index, write the recurrence transition as \(M_i(k)=U_i(k)/(k+1)\), where \(U_i(k)\) has degree one and leading coefficient \(L_i\). The selected tensor transition is
\[
M_I(k)=\bigotimes_{i\in I}M_i(k)
      =\frac{U_I(k)}{(k+1)^t},
\qquad U_I(k)=\bigotimes_{i\in I}U_i(k),
\]
and \(U_I(k)\) has degree \(t\) with leading coefficient \(L_I\).

Let \(O_0(k)=e\) and \(O_j(k)=eM_I(k+j-1)\cdots M_I(k)\). Clearing the common denominator gives
\[
R_j(k)=\left(\prod_{h=1}^j(k+h)^t\right)O_j(k)
      =eU_I(k+j-1)\cdots U_I(k).
\]
It is a polynomial row of degree at most \(tj\), whose coefficient of \(k^{tj}\) is \(eL_I^j\). If \(eL_I^0,\ldots,eL_I^{\rho-1}\) are independent, a nonzero \(\rho\times\rho\) minor of the corresponding leading-coefficient matrix is the leading coefficient of the same minor of \(R_0,\ldots,R_{\rho-1}\). Those polynomial rows are therefore independent over the rational-function field. The full forward-row span has dimension \(s\ge\rho\), giving (2).

## Exact finite audit

The accompanying standard-library Python script enumerates every map \(\phi:I\to[r]\setminus\{i\}\), represents its eigenvalue by the exact signature (edge multiplicities, sign), and checks the maximum-fiber bound for every \(2\le r\le7\) and every \(1\le t\le r\). It uses no floating-point eigenvalue comparisons.

For the full-root case \(t=r\), the exact counts are:

| \(r\) | tensor dimension \(D=(r-1)^r\) | distinct leading eigenvalues | maximum eigenvalue multiplicity |
|---:|---:|---:|---:|
| 2 | 1 | 1 | 1 |
| 3 | 8 | 8 | 1 |
| 4 | 81 | 78 | 2 |
| 5 | 1,024 | 964 | 2 |
| 6 | 15,625 | 14,420 | 2 |
| 7 | 279,936 | 253,896 | 2 |

The complete 27-row census for all \(1\le t\le r\le7\) is saved in `selected_tensor_functional_digraph_rank_audit.csv`. The theorem, not this bounded enumeration, proves the all-\(t\) bound.

### Exact specialization stress test

The generic rank statement cannot be extended to all distinct-root configurations, even when the selected labels are exactly the interior labels of a root hull. Take five collinear distinct roots
\[
(a_1,a_2,a_3,a_4,a_5)=(0,1,2,3,4)
\]
with equal multiplicities, and select the three interior labels (I=\{2,3,4\}). The tensor dimension is (D=4^3=64), and there are 64 maps (phi). At this special configuration their eigenvalues have only the 18 distinct values
\[
\{-18,-12,-9,-8,-6,-4,-3,-2,-1,1,2,3,4,6,8,9,12,18\},
\]
with maximum eigenvalue multiplicity 8. Thus the specialized leading Krylov rank is 18, not the generic full rank 64 predicted for (t=3).

This is an exact specialization calculation, not a Casas–Alvero polynomial: no common-root derivative conditions are asserted. It shows that the fact “all selected labels lie in the relative interior” alone does not protect generic observability rank. Any argument using (1) or (2) at an actual CA tuple must separately rule out these special algebraic collision loci using the CA equations.


## Relation to the unrestricted conjecture and remaining obstacle

The result says that the leading tensor observation is generically close to full rank: its row-Krylov rank is at least \(D/2^{O(t)}\), and it is exactly \(D\) for \(t\le3\). Thus a proposed improvement to the finite-window tensor bound cannot get a substantially smaller observability rank merely by generic algebraic compression of the selected tensor.

There is an essential limitation. The rank statement is over the rational-function field in algebraically independent root coordinates. A hypothetical Casas–Alvero root tuple is a special algebraic point; its coordinates can satisfy relations that make the leading eigenvalues collide or make the relevant minors vanish. The proof does **not** show that the specialized CA tuple has this generic rank. Nor does it show that the CA zero-window equations force a rank drop. Establishing or excluding precisely that special-locus phenomenon remains open.

For the selected-witness finite-window estimate, the remaining options are therefore genuinely CA-specific: prove that the complete equations \(Y_1=\cdots=Y_\delta=0\) are incompatible with the special rank-drop locus, obtain an additional root relation that controls the determinant minor at the CA point, or find a different global obstruction. This note supplies a generic-rank barrier and an exact collision classification, not an unconditional CA proof or a counterexample.

The natural-number optimization step \(3u+4v\le t\Rightarrow \max(0,v,u+v-1)\le L_t\) is formalized without `sorry` or custom axioms in `selected_tensor_cycle_count.lean`. The full directed-graph decomposition, UFD collision classification, and spectral/Krylov argument are not yet Lean-formalized. The repository's Casas–Alvero Lean workflow has queued a compilation run for this file; no successful Lean compilation is claimed until that run finishes. The proof above is self-contained; the Python file is an exact reproducibility check for small parameters.
