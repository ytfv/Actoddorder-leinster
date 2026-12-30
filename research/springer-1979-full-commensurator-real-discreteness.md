# Full rational commensuration forces real discreteness (30 Dec 2026)

**Proposition.** Assume the independently checked Wang arithmeticity theorem: every real-dense subgroup of SL2(Q) containing a nonidentity unipotent is, after rational conjugation, congruence over a localization of Z. If L≤PSL2(Q) contains no nonidentity projective unipotent, is Zariski dense, and is commensurated by all G=PSL2(Q), then L is real-discrete.

This applies in particular to the full-rational-commensurator truncation L=H_S in quotient-branch cc9344d, without a hypothesis that L is finitely generated. It does not exclude real-discrete L when the containing H is dense.

## Proof

Let B=G//L with compact open subgroup K=closure(L), and inject G densely into B (L proper and G simple). Write e(x) for the image of the upper unitriangular matrix with parameter x. Since L is NIU, e(Q)∩K={1}. Hence e(Q) is a closed discrete subgroup of B; discreteness implies closedness for subgroups of Hausdorff topological groups. Its intersection with any compact subgroup is finite and therefore trivial because (Q,+) is torsion-free. The same applies to every G-conjugate. Consequently the rational pullback of **any** compact subgroup of B is NIU.

Take u=e(1). A rational diagonal conjugates u to u^4. Willis scale is invariant under conjugacy and s(g^n)=s(g)^n for positive n, so s(u)=s(u^{-1})=1. A compact open subgroup V tidy for u is therefore normalized by u. (Willis tidy subgroup theorem; see Shalom–Willis, https://arxiv.org/abs/0911.1966.) Put N=G∩V. The density of G in B shows N is commensurable with L: the intersections of V and K have finite index in both compact open groups, and dense rational intersections realize each open coset. N is normalized by u and NIU.

If L were real-dense, N would likewise be real-dense. Indeed the closure of a finite-index subgroup of a dense subgroup has finite index in the ambient connected group, since finitely many closed cosets cover it; the subgroup must be the whole connected group. Let J=⟨N,u⟩. It is real-dense, contains a nontrivial unipotent, and N is normal in J. As J/N is cyclic and u has infinite order modulo N, it is infinite cyclic.

Apply Wang to the inverse image of J in SL2(Q). This inverse image is real-dense (the covering is finite and the connected ambient group has no proper finite-index closed subgroup). After rational conjugacy it is a congruence subgroup over R=Z[1/P] for a prime set P, containing some principal congruence subgroup of level m≥1. P is nonempty, because a subgroup of a rational conjugate of SL2(Z) is real-discrete.

Here is a direct contradiction, requiring no normal subgroup theorem. In the arithmetic coordinates let u have nontrivial lift U of trace 2, so U=P0 e0(1) P0^{-1} for a rational invertible matrix P0, with e0 the literal upper unitriangular matrices. Choose q∈P. Clear the denominators in the linear map M↦P0 M P0^{-1} by a positive integer d. Remove from md the factors that are units in R, writing the remaining positive integer as a; in particular q∤a. Choose k≥1 with q^k≡1 mod a (if a=1 choose any k). Then q^k−1 and q^{-k}−1 lie in mdR. Therefore

D = P0 diag(q^k,q^{-k}) P0^{-1}

has D−I in m M2(R), determinant one and entries in R. Thus D belongs to the principal congruence subgroup and its projective image d0 belongs to J. Since J/N is abelian,
 
[d0,u] = e(q^{2k}−1) ∈ N

in the original coordinates. This is a nonidentity projective unipotent, contrary to N being NIU.

Finally a Zariski-dense subgroup of PSL2(R) with nondiscrete closure is dense: the nonzero Lie algebra of its closed real closure is invariant under the adjoint action of the Zariski-dense subgroup, hence is a nonzero ideal of sl2 and equals sl2. Therefore L is real-discrete. ∎

## Consequence for the full-commensurator branch

The finite-exceptional-set result cc9344d constructs a subgroup L=H_S=H∩∏_{p∈S}K_p, commensurated by all G, dense at every p outside S, and contained in the putative NIU H. Its local density guarantees Zariski density. The proposition forces L to be real-discrete; thus the graph of H in PSL2(R)×∏_{p∈S}PSL2(Q_p) is discrete (intersect the open product of the compact vertex groups with a sufficiently small real identity neighborhood). In particular a proof that H has nondiscrete graph over every finite mixed real/p-adic set would exclude the full-commensurator branch.

This improves the old statement that the truncation might or might not be real-discrete: it MUST be real-discrete. It does not establish that the full commensurator is impossible, nor solve the exact unipotent existence gap. We still need an obstruction to this discrete mixed graph (or a proof of U in the other branches).
