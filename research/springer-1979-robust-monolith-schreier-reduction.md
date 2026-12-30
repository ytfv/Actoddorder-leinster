# Reduction of the canonical invisible kernel to the locally compact Schreier question

30 Dec 2026. Assume the full rational commensurator branch of a hypothetical Springer NIU image. As in fa0c3bf3/cf2e1c44, take a canonical simple quotient T∈S of the invisible kernel; thus T is non-discrete compactly generated topologically simple and tdlcsc. Let L⊂Aut(T) be the (closed) image of D acting by automorphisms, K the compact normal image of P. The established constraints are

    L/K ≅ ∏_{p∈F} PSL₂(Q_p),  0<|F|<∞,
    I:= L ∩ Inn(T) ⊂ K.

No assumption on closedness of Inn(T) in Aut(T) is made.

**Theorem.** There is a compactly generated robustly monolithic tdlcsc group Q whose monolith is itself in S, and such that

    Q / Mon(Q) ≅ L / closure_L(I).

In particular Q/Mon(Q) is compact-by-a-nonempty-finite-product of local PSL₂(Q_p), and is not regionally elementary. Every active p∈F belongs to the local prime content η(T), and thus every compact open of T contains an infinite pro-p subgroup for each such p.

Consequently a positive answer to Question 8.3.5 of Caprace–Reid–Wesolek, *Approximating simple locally compact groups by their dense locally compact subgroups*, https://arxiv.org/pdf/1706.07317 (p.51 in preprint), would exclude this full commensurator branch. A hypothetical Springer NIU image in that branch would yield a negative answer to the published question, even with compactly generated monolith and finite-product local quotient. This is a conditional reduction, not an unconditional answer to either problem.

## Proof: construction of Q

Use E=T⋊L with the continuous given automorphism action. Its closed normal subgroup C=C_E(T) is the graph of the pairs (t,α) satisfying α=Ad(t⁻¹). Indeed an element centralizes T exactly when its T-conjugation followed by α fixes T pointwise. In particular C has trivial intersection with T since T is centreless; its image under E→L is exactly I. These properties do not imply that I is closed, and no closedness of I is used.

Let Q=E/C, and denote by T' the injective normal image of T in Q. Its topology as a subgroup may be strictly weaker than the original topology of T, so we do not identify these topologies. The centralizer C_Q(T') is trivial: if q centralizes T', lift q to e∈E; for every t∈T the commutator [e,t] lies in C and in T, hence is 1, so e∈C.

Write M=closure_Q(T'). It is closed normal in Q and non-discrete: if M were discrete, the continuous injective map T→M would have open trivial kernel and T would be discrete. Any closed normal subgroup R of M has preimage R∩T' closed normal in the original T, because the inclusion from that topology is continuous. If the intersection is nontrivial, topological simplicity of T gives T'⊂R and R=M. If the intersection is trivial, the commutator [R,T'] lies in R∩T' (T' normal in Q), so R centralizes T', hence R=1 by the preceding paragraph. This proves topological simplicity of M.

For compact generation choose a compact generating set S of T; its image in M is compact. If U≤M is a compact open subgroup, <U∪image(S)> is an open and hence closed subgroup containing T'; density gives all M. Since M is non-discrete compactly generated topologically simple, it is in S. It is regionally expansive: any compact open subgroup has trivial core in the noncompact simple group, and M itself can serve as the compactly generated open subgroup.

Every nontrivial closed normal subgroup R of Q intersects T' nontrivially: a trivial intersection would give [R,T']=1 and contradict C_Q(T')=1. By the same preimage argument, such R contains M. Therefore M=Mon(Q), and Q is robustly monolithic by Definition 1.1.1 of CRW. CRW Corollary 5.3.2 also gives robustness of this semidirect-centralizer quotient directly. All groups are tdlcsc, being closed subgroups, products or closed quotients of the established tdlcsc groups. Also L is compactly generated, since L/K is compactly generated and K compact (compact preimages of compact generating sets are compact). Hence E and Q are compactly generated.

Under E→L (continuous open quotient by T), TC is the full preimage of I. Its closure is the full preimage of closure_L(I) by openness of the projection. Under E→Q (also open), the preimage of M=closure_Q(T') is precisely closure_E(TC). Therefore

    Q/M ≅ L/closure_L(I)

as topological groups. Since I⊂K and K compact normal, closure_L(I)⊂K and this quotient admits L/K as a nontrivial continuous Hausdorff quotient with compact kernel K/closure_L(I). Each G_p=PSL₂(Q_p) is a non-discrete compactly generated topologically simple tdlc group; it is not regionally elementary (CRW Proposition 6.3.2 and S⊂R, or the standard elementary-group exclusion). A regionally elementary quotient Q/M would force its quotient L/K and then each coordinate G_p to be regionally elementary, contradiction.

## Local prime support: F⊂η(T)

Apply CRW Theorem 8.3.2 to the continuous embedding L→Aut(T) and T∈S⊂R: η(L)⊂η(T), and L is locally pro-η(L), where η(G) denotes primes p for which G contains an infinite pro-p subgroup. For p∈F take a compact open subgroup V of L which is pro-η(L). Its image in L/K is compact open (the quotient is open), so its intersection with the pure p-local factor contains an open subgroup of G_p and in particular an infinite pro-p root subgroup. That intersection preimage within V is profinite. If p were not in η(L), every quotient of V would be pro-η(L) and could not contain an infinite pro-p subgroup; contradiction. Thus p∈η(L)⊂η(T). For every p∈η(T) any compact open of T contains an infinite pro-p subgroup (intersection with a compact open is open in that infinite pro-p group and remains infinite). This is sharper than the mere finite valency upper bound on F; it uses the intrinsic prime content of T.

In particular if a candidate T is locally pro-p, its only active factor is p itself. This includes potentially highly nonlinear locally pro-p simple groups; it does not require finite generatedness or analytic structure.

## Limitation and literature boundary

CRW explicitly formulate Questions 8.3.4 and 8.3.5 as locally compact analogues of the Schreier outer automorphism problem; the result above is a direct reduction to their latter question, even for a very specific monolith quotient. A search for a primary proof settling 8.3.5 did not locate one. Their proven local-prime theorem permits F⊂η(T) (and does not force F empty), so it is not by itself a contradiction. Likewise our construction does not supply a genuine locally compact subgroup of Aut(T) whose map to Out(T) is injective: I may be nontrivial and not closed. Accordingly we do not claim a counterexample to Question 8.3.4. No U or unconditional Springer proof results.
