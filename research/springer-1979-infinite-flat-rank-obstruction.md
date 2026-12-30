# Full rational commensurator forces infinite flat rank and excludes rational split elements in the core

Follow-up to the exponential p-small commensuration escape note and the full-rational truncation L=H_S. This is a new rigorous obstruction in the full commensurator case, not a proof of unipotent existence in H.

Work projectively, G=PSL₂(Q). Let A≤G be Zariski dense, NIU (no nonidentity projective unipotent), real discrete, and commensurated by all G. The root's 6e5a264d argument supplies real discreteness for the relevant full-commensurator Zariski-dense NIU truncation. Put B=G//A, the Hausdorff Schlichting completion, and K=closure(A). The natural map G→B is injective by simplicity and properness of A, has dense image, and K is compact open with preimage A. B is unimodular, since its continuous modular homomorphism is trivial on the dense perfect G.

Write u(x)=[1 x;0 1] and d(t)=diag(t,t⁻¹) projectively. Use the Hecke index I(g)=[A:A∩g⁻¹Ag]=[K:K∩g⁻¹Kg] (the latter equality follows by density of A in K and openness of the relevant compact-open intersection). 

## 1. Real small unipotents have polynomially large index

There exist C, β>0 depending only on A such that for every sufficiently small nonzero rational x,

    I(u(x)) ≥ C |x|^(−β).

Proof. Lift to SL₂(R), taking the full preimage of A (still discrete). Fix ε>0 so that a matrix of the lift within ε of I in the Euclidean operator norm equals I. Write A_R for projective elements of A with operator norm ≤R. This norm is well defined on projective determinant-one matrices. In dimension two ||a⁻¹||=||a||. The number F(R)=|A_R| is finite by real discreteness. A contains two free generators by Zariski density and Tits' alternative; hence for fixed M>1 bounding their norms, F(R)≥2^floor(log R/log M) for R≥1, since distinct positive words of that length lie in A_R. (Choose M>1 even if generator norms happened to equal one.)

Partition A_R into left cosets of A∩g⁻¹Ag, with g=u(x). If a,b occupy the same left coset (coset written Lb), y=ab⁻¹ is in L and has norm ≤R². Its commutator ygy⁻¹g⁻¹ belongs to A projectively: y∈A and gyg⁻¹∈A. On the determinant-one lifts,

    ||ygy⁻¹g⁻¹−I|| ≤ (||y||²+1)||g−I||||g⁻¹||
                     ≤ 4R⁴|x|    if |x|≤1 and R≥1.

Choose R=(ε/(8|x|))^(1/4)≥1. Then the commutator lift equals I. The projective centralizer of a nontrivial rational unipotent consists only of the same upper unipotent root group (this follows directly by comparing matrix entries; an anticommuting lift is impossible by trace 2). Since A is NIU, y=1 projectively. Every coset thus contains at most one element of A_R, not merely O(log R) as in the regular semisimple p-small bound. This proves I(u(x))≥F(R)≥C|x|^(−β), for β=(log 2)/(4 log M)>0.

## 2. Every nonidentity rational split diagonal has nontrivial scale, quantitatively

Denote Willis' scale on B by s. For all positive rational t≠1,

    log s(d(t)) ≥ β |log t| > 0.                    (∗)

To verify, use the symmetric index metric δ(V,W)=log([V:V∩W][W:V∩W]) on compact open subgroups. It satisfies the triangle inequality by the elementary index inequalities and is invariant under simultaneous conjugation. Since B is unimodular, δ(K,gKg⁻¹)=2 log I(g). Choose a tidy compact open subgroup V for d(t). Willis' scale formula for powers gives δ(V,d(t)^n V d(t)^(−n))=2|n|log s(d(t)); the scale of d⁻¹ equals the scale of d by unimodularity. Comparing V and K using the metric triangle inequality yields

    log I(d(t)^n) ≤ |n| log s(d(t)) + δ(V,K).

For g,h∈B, the same triangle inequality gives log I(gh)≤log I(g)+log I(h), where the Hecke index extends to B by the compact-open formula, and I(g⁻¹)=I(g). Assume t>1, replacing it by t⁻¹ otherwise. Now

    g_n=d(t)^(−n) u(1) d(t)^n=u(t^(−2n)).

The bound in §1 gives log I(g_n)≥ 2β n log t+O(1). The subadditivity and tidy estimate give log I(g_n)≤2n log s(d(t))+O(1). Divide by 2n and let n→∞ to obtain (∗).

In particular no nonidentity rational split semisimple element can belong to A or to any subgroup commensurable with A. Indeed such an element is conjugate over GL₂(Q) to d(t) projectively for positive t≠1, and is also conjugate to this within PSL₂(Q) after rescaling one eigenvector (rescale its basis determinant to one). An element lying in a compact subgroup of B is uniscalar: it normalizes some compact open subgroup, obtained by intersecting the finitely many conjugates of any compact open subgroup under that compact subgroup. A subgroup commensurable with A has relatively compact image in B because finitely many cosets of A suffice to cover it. Thus (∗) excludes all such split elements. Together with NIU this makes the projective rational Borel subgroup disjoint from A, and therefore a closed discrete subgroup of B (intersection with K trivial). The same holds for every rationally conjugate Borel.

## 3. Infinite flat rank; infinite asymptotic dimension when compactly generated

Take any m distinct primes p₁,…,p_m. Their diagonal subgroup T_m=⟨d(p₁),…,d(p_m)⟩ is isomorphic to Z^m, by unique prime factorization. Its inner automorphisms commute, so there is a common tidy compact-open subgroup: Willis, [Tidy subgroups for commuting automorphisms](https://arxiv.org/abs/math/0302201), or the finitely generated nilpotent case of Shalom–Willis. The uniscalar subgroup of this flat group is trivial by (∗), for each nonzero exponent vector. Hence its flat rank is m, and

    flat-rk(B)=∞.

For the full-rational truncation B=G//H_S already shown compactly generated in quotient note a1d90923, this also implies infinite asymptotic dimension. Here are the metric details. The orbit of the common tidy compact-open subgroup V under T_m is isometric for δ to Z^m with the flat-group norm; this norm extends to a genuine norm on R^m, hence is equivalent to ℓ¹. See Baumgartner–Rémy–Willis, [Flat rank of automorphism groups of buildings](https://arxiv.org/pdf/math/0510290), §1.3. For the orbit of K instead of V, distances differ by at most 2δ(K,V).

Choose a Cayley–Abels graph of B with vertex set B/K and finitely many edge orbits, which exists by compact generation. The stabilizer map bK↦bKb⁻¹ is Lipschitz for δ: each edge orbit has one fixed δ length by equivariance, and the maximum of these finitely many lengths bounds δ along graph paths. Therefore graph distances between the T_m orbit vertices are bounded below by c||n−n'||₁−C, where n,n' are exponent vectors. An upper bound is D||n−n'||₁: use the fixed finite list of diagonal generators and the isometric B-action. Thus the graph contains a quasi-isometrically embedded Z^m for every m. Monotonicity of asymptotic dimension under quasi-isometric embeddings and asdim(Z^m)=m give asdim(B)=∞. In particular B cannot be Gromov hyperbolic or have any finite-asymptotic-dimensional Cayley–Abels geometry. The flat-rank obstruction also excludes continuous completion models with compact kernel and finite flat-rank quotient, since scale is unchanged under passage to a quotient by compact normal subgroups (lift compact open subgroups and compare indices; a compact normal subgroup can be adjoined to any compact open subgroup).

## 4. Why this is not yet a contradiction

Compact generation alone does NOT imply finite flat rank. Explicit countermodel: let P=SL₂(Q_5), P₀=SL₂(Z_5), and let

    W=(∏'_{i∈Z}(P,P₀)) ⋊ Z

where Z shifts the coordinates of the restricted product. W is a tdlc group, with compact open ∏ P₀. It is compactly generated by this compact open subgroup, one diagonal diag(5,1/5) at coordinate 0, and the shift and its inverse: conjugating the single diagonal by shifts gives it at each coordinate, and P is generated by P₀ and that diagonal by Cartan decomposition. For any m chosen coordinates the corresponding diagonals generate a free abelian rank-m subgroup. No nonidentity element of this subgroup is uniscalar in W: if it normalized a compact open subgroup V, then V∩the restricted-product base would be invariant and compact open in the base; projecting to a coordinate with a nonzero exponent would yield a compact open subgroup of P normalized by a nontrivial diagonal power. This is impossible because that subgroup contains a neighborhood of identity in the local upper/lower root groups, and one sign of iterated conjugation expands a fixed nonidentity element without bound. The same common-tidy argument gives flat-rank(W)=∞. Therefore the infinite-flat-rank restriction excludes a substantial collection of known geometric models but does not eliminate every compactly generated tdlc group.

The above proof depends on actual full rational commensuration of a real-discrete NIU core. It does not apply merely to an arbitrary H-commensurated A lacking the rational root and diagonal elements in the commensurator. Nor do the existing Springer representation hypotheses force finite asymptotic dimension of its full-commensurator completion. The actual unipotent existence gap remains.

