# Radical of the edge-crossing cut space

**Status: exact structural lemma; not an exclusion proof.** This note extracts a canonical incidence-space invariant from the full rooted interlacement system. It does not weaken the planar-realization criterion and does not claim that the remaining matrix equations are impossible.

## Setup

Let \(G=C_p\vee C_q\), with \(p,q\ge 6\) even, and let \(m=p+q\). Index the \(m\) original edges in the Euler traversal order: first all edges of the \(p\)-cycle, then all edges of the \(q\)-cycle. Let \(H\) be the graph whose vertices are these original edges, with two vertices adjacent exactly when the corresponding original edges are independent (disjoint). Thus the edges of \(H\) are exactly the formal crossing symbols.

Let \(S\in\mathbb F_2^{m\times c}\) be the unsigned vertex-edge incidence matrix of \(H\), where \(c=|E(H)|\) is the number of ordinary crossings. Put
\[
G_0=SS^{\mathsf T},\qquad W=\operatorname{im}(S^{\mathsf T})\subseteq\mathbb F_2^c.
\]
The cut space \(W\) is equipped with the standard dot product on crossing coordinates. Its radical is
\[
\operatorname{rad}(W)=W\cap W^\perp.
\]

Write \(\chi_A,\chi_B\in\mathbb F_2^m\) for the indicator vectors of the first- and second-lobe edge sets. The vector \(a\in\mathbb F_2^c\) from the rooted interlacement criterion is the mixed-crossing indicator: \(a_i=1\) precisely when crossing \(i\) joins an \(A\)-edge to a \(B\)-edge.

## Lemma

For every even \(p,q\ge6\):

1. \(H\) is connected, so \(\ker(S^{\mathsf T})=\langle\mathbf1_m\rangle\) and \(\dim W=m-1\).
2. \(\ker(G_0)=\langle\chi_A,\chi_B\rangle\). In particular, \(\operatorname{rank}(G_0)=m-2\).
3. The cut-space radical is exactly
   \[
   \operatorname{rad}(W)=\langle a\rangle.
   \]

In particular, the mixed-crossing vector is not just an auxiliary root constraint: it is the unique nonzero radical direction of the edge-crossing cut space.

## Proof

**Connectivity of \(H\).** Choose an edge \(e_A\) internal to the first lobe and an edge \(e_B\) internal to the second lobe, neither incident with the common vertex. These are disjoint, so they are adjacent in \(H\). Every edge of the first lobe is disjoint from \(e_B\), and every edge of the second lobe is disjoint from \(e_A\). Therefore every vertex of \(H\) is connected to the edge \(e_Ae_B\), and \(H\) is connected.

**Kernel of \(SS^{\mathsf T}\).** Every vertex of \(G\) has degree two except the common vertex, which has degree four. If \(e=uv\) is an original edge, the number of other original edges adjacent to \(e\) is
\[
(\deg u-1)+(\deg v-1),
\]
which is either \(2\) or \(4\). Since \(m\) is even, the degree of \(e\) in \(H\), namely \(m-1-(\deg u+\deg v-2)\), is odd. Hence \(G_0\) has diagonal entries \(1\); for distinct edges \(e,f\), its \(ef\)-entry is \(1\) exactly when \(e,f\) are disjoint.

For \(x\in\mathbb F_2^{E(G)}\), put
\[
t=\sum_{e\in E(G)}x_e,\qquad s_v=\sum_{e\ni v}x_e.
\]
The preceding description of \(G_0\) gives, for every edge \(e=uv\),
\[
(G_0x)_e=t+s_u+s_v. \tag{1}
\]
Indeed, the edges excluded from the \(e\)-coordinate sum are exactly those other edges incident with \(u\) or \(v\), and their \(x\)-sum is \(s_u+s_v\).

The graph \(G\) is connected and bipartite. Put \(h=m/2\); its bipartition classes have sizes \(h-1\) and \(h\). If \(G_0x=0\), equation (1) says \(s_u+s_v=t\) on every edge \(uv\). Consequently \(s\) is constant, say \(r\), on the class of size \(h-1\), and equals \(t+r\) on the class of size \(h\). Summing \(s_v\) over either bipartition class counts every edge-coordinate exactly once, so
\[
t=(h-1)r,\qquad t=h(t+r)\quad\text{in }\mathbb F_2.
\]
If \(h\) is even, these equations give \(t=r=0\); if \(h\) is odd, they again give \(t=r=0\). Thus every \(s_v=0\), so \(x\) is an Eulerian edge set of \(G\), i.e. an element of its binary cycle space.

Conversely, if \(x\) is in the cycle space, all \(s_v=0\), and summing over one bipartition class gives \(t=0\). Equation (1) then gives \(G_0x=0\). Since \(G\) is connected with cycle rank
\[
|E(G)|-|V(G)|+1=m-(m-1)+1=2,
\]
its cycle space is spanned by the two lobe cycles. This proves \(\ker(G_0)=\langle\chi_A,\chi_B\rangle\) and the rank assertion.

**Radical.** Since \(W=\operatorname{im}(S^{\mathsf T})\), a vector \(S^{\mathsf T}y\in W\) is orthogonal to all of \(W\) exactly when
\[
S(S^{\mathsf T}y)=G_0y=0.
\]
Therefore
\[
\operatorname{rad}(W)=S^{\mathsf T}(\ker G_0).
\]
By the first part, \(\ker(S^{\mathsf T})=\langle\mathbf1_m\rangle\). Also \(\chi_A+\chi_B=\mathbf1_m\), and
\[
S^{\mathsf T}\chi_A=S^{\mathsf T}\chi_B=a,
\]
because a crossing-pair column has one endpoint in each lobe exactly when it is mixed. Thus the image of the two-dimensional space \(\langle\chi_A,\chi_B\rangle\) is the one-dimensional space \(\langle a\rangle\). There are mixed crossings, so \(a\ne0\). Hence \(\operatorname{rad}(W)=\langle a\rangle\), as claimed. \(\square\)

## Consequence for the full matrix system

Let \(B=A+D\) be a solution of the exact rooted criterion, so \(B=B^{\mathsf T}\), \(B^2=B\), and \(Ba=0\). Define the \(c\times m\) matrix
\[
T=BS^{\mathsf T}.
\]
Then
\[
T^{\mathsf T}T
 =SB^{\mathsf T}BS^{\mathsf T}
 =SBS^{\mathsf T}
 =ST. \tag{2}
\]
This is an exact \(m\times m\) compressed consequence of the full idempotence equation. Moreover,
\[
T\mathbf1_m=0,\qquad T\chi_A=T\chi_B=0.
\]
Because \(\ker(S^{\mathsf T})=\langle\mathbf1_m\rangle\),
\[
\operatorname{rank}(T)
 =m-1-\dim\bigl(W\cap\ker B\bigr)
 \le m-2. \tag{3}
\]
Equality in (3) holds precisely when \(W\cap\ker B=\langle a\rangle\), i.e. when the projection \(B\) kills no vector of the cut space beyond its forced radical.

Equations (2)–(3) are compatible with the existing block equations and do not, by themselves, yield a contradiction. They isolate a more specific remaining question: how much larger than \(\langle a\rangle\) must \(W\cap\ker B\) be, if anything, under the crossing-order constraints? No claim that it must be larger is made here.

## Reproducibility

Run:

\`\`\`sh
node edge_cut_radical_certificate.js
node edge_cut_radical_certificate.js 6 8
\`\`\`

The script builds the crossing incidence matrix directly, computes \(SS^{\mathsf T}\) over \(\mathbb F_2\), checks that the two lobe vectors lie in its kernel, verifies its rank is \(m-2\), checks the prescribed bipartition sizes, and checks connectivity of \(H\). The uniform proof above—not the finite sweep—is what establishes the lemma for all even \(p,q\ge6\).
