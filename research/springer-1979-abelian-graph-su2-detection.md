# Compact detection for NIU graphs of abelian groups

**Proved restricted result.** This extends the preceding virtually-free compact detection theorem to a class containing nonvirtuallyfree groups. It does not settle general rational NIU stages.

## Theorem

Suppose a countable group Gamma is the fundamental group of a finite connected graph of finitely generated abelian groups, and admits a faithful homomorphism rho:Gamma→SL_2(C) for which every element is semisimple. Then Gamma admits a faithful homomorphism into SU(2).

In particular, this applies to any such subgroup of SL_2(Q) satisfying NIU (no nonidentity unipotents): a nondiagonalizable determinant-one 2×2 matrix has eigenvalue +1 or −1 repeated; in the former case it is a nonidentity unipotent, and in the latter its square is a nonidentity unipotent. Hence NIU implies every element semisimple.

## Proof

Fix the graph-of-groups description and a spanning tree. Write vertex groups A_v additively. Each vertex group is represented by commuting semisimple matrices, simultaneously diagonalizable over C. Choose P_v in SL_2(C) and a character chi_v:A_v→C^× such that the vertex inclusion is conjugate by P_v to diag(chi_v(a),chi_v(a)^(-1)). This also works for central vertex images, which are simply ±I.

For each oriented edge e, denote the origin and terminal injections by i_e and j_e. In the original faithful representation, the edge transport between the two diagonalized vertex representations is some T_e∈SL_2(C): on a tree edge it is P_o^(-1)P_t, and on a non-tree edge it is P_o^(-1)rho(stable_e)P_t, with stable-letter orientation sending terminal edge subgroup to origin. Therefore

    T_e diag(chi_t(j_e(a)), chi_t(j_e(a))^(-1)) T_e^(-1)
       = diag(chi_o(i_e(a)), chi_o(i_e(a))^(-1))

for every edge element a.

If the edge image is noncentral, it contains a diagonal matrix with distinct eigenvalues, so T_e preserves or exchanges the two coordinate lines. Thus T_e lies in the diagonal torus normalizer: diagonal if epsilon_e=+1, antidiagonal if epsilon_e=−1. For all edge elements,

    chi_o(i_e(a)) = chi_t(j_e(a))^(epsilon_e).

If the edge image is central, its group has order≤2 by faithfulness; set epsilon_e=+1, and the same character relation holds, while T_e is unrestricted.

Let L be the finitely generated abelian quotient of the finite direct sum ⊕_v A_v by the signed edge relations i_e(a)−epsilon_e j_e(a), for all edge elements a. The original characters give a character chi:L→C^×. By the structure theorem L≅Z^r⊕T with T finite. Fix the character on T to its original values, and allow arbitrary characters on the free basis; this gives a connected algebraic parameter space (C^×)^r containing the original tuple. Its compact subset U(1)^r is Zariski dense and connected, because values on the fixed torsion part are roots of unity and hence unitary. Each parameter character induces vertex diagonal representations sigma_v.

For a central edge, all edge elements are torsion order≤2. Their original ±1 character values are preserved on the fixed-torsion component of the parameter space, so sigma_o i_e and sigma_t j_e agree and are central. Choose an arbitrary transporter T_e∈SL_2(C). For a noncentral edge, choose arbitrary

    T_e = n_e diag(t_e,t_e^(-1)),  t_e∈C^×,

where n_e=I for epsilon_e=+1 and n_e=[[0,1],[-1,0]] for epsilon_e=−1. The signed character relations ensure that each such T_e is a valid transporter, even if a particular parameter choice makes the edge image central. Every original transporter is included.

Root the spanning tree. Normalize original rho by a global conjugation to have P_root=I. Recursively choose Q_root=I and Q_t=Q_o T_e for each tree edge oriented toward the child. Represent vertex v by Q_v sigma_v Q_v^(-1). For each non-tree edge, represent its stable letter by Q_o T_e Q_t^(-1). These assignments satisfy every graph-of-groups relation. As independent parameters vary, the family includes the original faithful representation: take original characters, original tree transports P_o^(-1)P_t, and original stable-letter transports P_o^(-1)rho(stable_e)P_t.

The full complex parameter space is a product of the chosen (C^×)^r character component, one C^× for each noncentral edge, and one SL_2(C) for each central edge. The compact subset is the product of U(1)^r, circles, and SU(2) factors, connected real-analytic and Zariski dense. All assignments on this compact subset are unitary, including the exchange matrices n_e.

For each g≠1, the matrix equation rho_parameter(g)=I is algebraic on the complex product and not identically true since the faithful original tuple occurs. Thus it is not identically true on the compact subset. Real-analyticity on the connected compact product implies its closed zero set has empty interior. Countability and Baire yield one compact tuple for which every nonidentity element survives, giving a faithful SU(2) representation.

## Consequence for the Springer trace-forcing framework

In the current rational-image problem, a hyperbolic h and dimension-two algebraic trace forcing give a finitely generated stage Gamma_2 in H such that every U(2) representation kills h. Therefore Gamma_2 cannot be a finite graph of finitely generated abelian groups under the NIU assumption. The theorem includes graphs with infinite abelian vertex groups (unlike the virtually-free case), so does not require bounded-index free subgroups.

The theorem makes no claim that general NIU subgroups of SL_2(Q) have such decompositions. Bruhat–Tits vertex stabilizers can be nonabelian, even Zariski dense, and may be infinitely generated; the character parameterization here then fails. Thus unrestricted trace-2 existence remains unresolved.
