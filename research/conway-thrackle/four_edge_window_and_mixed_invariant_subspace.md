# Two additional exact consequences of the full figure-eight system

**Status: proved necessary conditions / research direction only. This does not prove that any \(C_p\vee C_q\) is impossible.** Everything in this note concerns the branch's exact order/ribbon formulation. No bounded-length conclusion is promoted to a uniform theorem.

## 1. Four-consecutive-edge window lemma

Take four consecutive directed edges \(e_0,e_1,e_2,e_3\) of one lobe of length at least six. In the complete-strand blow-up, every pair among these four strands crosses once. The adjacent pairs \(01,12,23\) are the three degree-two endpoint gadgets; the other three pairs are ordinary independent-edge crossings.

At a degree-two vertex, the auxiliary endpoint gadget has one crossing between the two outward germs. Either crossing sign collapses to the same original valence-two vertex when the gadget disk is contracted, so we may choose the three gadget signs independently. Choose them so that the adjacent-pair signs \(01,12,23\) are all \(1\) (negative in the ordered-pair convention).

The endpoint positions force the restricted crossing orders to
\[
e_1:(e_0,e_3,e_2),\qquad e_2:(e_1,e_0,e_3),
\]
\[
e_0:(e_2,e_3,e_1)\ \text{or }(e_3,e_2,e_1),\qquad
e_3:(e_2,e_0,e_1)\ \text{or }(e_2,e_1,e_0).
\]
Only the two end-edge orders are free; the three remaining sign bits (for pairs \(02,03,13\)) are unrestricted.

**Lemma.** The combination
\[
e_0:(e_3,e_2,e_1),\qquad e_3:(e_2,e_1,e_0)
\]
has no planar four-strand realization, for any choices of the three ordinary-crossing signs. For each of the other three combinations there are exactly two planar sign assignments.

The full exact table, in pair order \((01,02,03,12,13,23)\), is:

| Order on \(e_0\) | Order on \(e_3\) | Planar sign bits |
|---|---|---|
| \((2,3,1)\) | \((2,0,1)\) | \((1,0,1,1,0,1)\), \((1,1,0,1,1,1)\) |
| \((2,3,1)\) | \((2,1,0)\) | \((1,1,1,1,0,1)\), \((1,0,0,1,1,1)\) |
| \((3,2,1)\) | \((2,0,1)\) | \((1,1,0,1,0,1)\), \((1,0,1,1,1,1)\) |
| \((3,2,1)\) | \((2,1,0)\) | none |

**Independent exact verification.** The Python checker four_edge_window_exact_check.py builds the four-strand dart rotation system and computes face-boundary vectors over GF(2). The planar condition is that the face boundaries span the full graph cycle space (dimension \(E-V+1=3\)). This is a different implementation from the branch's C++ genus census. It exhausts all \(4\cdot 2^3=32\) admissible order/sign cases and asserts the complete table above.

**Limitation.** This is a uniform local restriction on every four-edge window of either lobe, but it does not exclude an even cycle: the other three order combinations remain available, and the constraints on overlapping windows have not been shown to force the forbidden combination. Nor does the lemma alone control the mixed-lobe crossing orders. It is a local clause, not a closing lemma.

## 2. Invariant-subspace consequence of the full block equations

Retain the block notation
\[
B=\begin{bmatrix}X&0&U\\0&Y&V\\U^T&V^T&L\end{bmatrix}
\]
and the full identities
\[
UV^T=0,\quad XU+UL=U,\quad YV+VL=V,\quad
U^TU+V^TV=L^2+L.
\]
All matrices are over \(\mathbb F_2\), with \(X,Y,L\) symmetric.

Put \(P=U^TU\), \(Q=V^TV\), and
\[
S=\operatorname{im}(U^T)+\operatorname{im}(V^T)\subseteq\mathbb F_2^M,
\]
where \(M=pq-4\).

Then:

1. \(PQ=QP=0\), since \(PQ=U^T(UV^T)V=0\), and transposing gives \(QP=0\).
2. \(P\) and \(Q\) commute with \(L\). For example, left-multiplying \(XU+UL=U\) by \(U^T\) gives
   \[
   U^TXU+PL=P.
   \]
   Transposing gives \(U^TXU+LP=P\), hence \(PL=LP\). The \(V,Y\) calculation is identical.
3. \(S\) is \(L\)-invariant. Indeed the transpose cross-equations give
   \[
   LU^T=U^T(I+X),\qquad LV^T=V^T(I+Y).
   \]
4. Since \(L\) is symmetric, \(S^\perp\) is also \(L\)-invariant. For \(z\in S^\perp\), we have \(Uz=Vz=0\); the mixed diagonal-block equation therefore gives
   \[
   (L^2+L)z=0,\qquad L^2z=Lz.
   \]

Thus **all failure of \(L\) to be idempotent is supported on the \(L\)-invariant interval-generated subspace \(S\)**, while \(L\) acts idempotently on its orthogonal complement. Also \(P,Q\) commute with \(L\) and annihilate one another.

This is a rearrangement of the full system, not an additional assumption. In characteristic two, \(S\) need not be nondegenerate, so do not infer a direct orthogonal splitting \(S\oplus S^\perp\). Any use of this observation must account for \(S\cap S^\perp\), especially in the all-chunk constructions where interval row spaces can be isotropic.

## 3. Precise next algebraic target

The mixed-order matrix \(L\) is the symmetric agreement matrix of the two total orders of the \(M=pq-4\) mixed crossings, with its diagonal fixed by \(L\mathbf1=0\). The interval rows of \(U,V\) generate \(S\). A uniform proof could follow from a theorem that this specific permutation-agreement operator cannot have its non-idempotent part \(L^2+L\) supported on \(S\) while simultaneously satisfying the two intertwining equations and \(UV^T=0\).

No such theorem is proved here. In particular, the local window lemma is not being extrapolated to all four-edge subsets without a global consistency argument, and the invariant-subspace statement is not claimed to force \(L^2=L\) on the whole mixed space.
