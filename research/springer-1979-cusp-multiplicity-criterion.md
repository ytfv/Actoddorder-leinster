# Exact cusp multiplicity criterion in the unipotent branch

Status: unconditional structural theorem assuming the already established reductions and cyclic-root alternative. Gives a strictly stronger finite splitting criterion; no proof of finite splitting from Springer uniqueness.

Let H<=SL2(Q) be Zariski dense, have no nontrivial finite quotients, and contain a nonidentity unipotent. Assume full finite-adelic density (established separately in this branch), so Gamma=H intersect SL2(Z) is congruence-dense: the closure of Gamma in the finite integral compact product is full. Work projectively below, writing bars implicitly. This handles signs without requiring -I in H.

Suppose H is proper and invoke the separate noncyclic-root theorem: any noncyclic rational root subgroup forces H=SL2(Q), hence each nonzero ordinary root parameter subgroup is cyclic. The same holds projectively: if A^proj={t : +/-U_v(t) in H}, doubling maps A^proj injectively into the ordinary root parameter subgroup, so A^proj is cyclic. Thus all nonzero projective root parameter subgroups are cyclic.

## 1. Canonical cusp parameters

For primitive integral column v define U_v(t)=I+t v(v^T J) with J=[[0,1],[-1,0]], and A_v={t in Q: projective U_v(t) belongs to projective H}. It depends only on the rational line once v is primitive, since changing v to -v does not change N_v. Let a_v be the positive rational generator of A_v when A_v nonzero. The cusp set is the set of such lines.

If h v=c v' for primitive integral v' and rational c !=0, the determinant-one identity h^T J h=J gives h U_v(t) h^-1=U_v'(c² t), hence
  a_v'=c² a_v.
Gamma preserves primitive integral vectors up to sign, so a_v is invariant on Gamma cusp classes. The projective Gamma cusp stabilizer at v is precisely the cyclic group U_v(w_v Z), where w_v is the positive generator of a_v Z intersect Z, i.e. the numerator of a_v in lowest terms. Indeed an integral projective matrix preserving v acts by +/-1 on the primitive integral vector, and after choosing an integral determinant-one basis with first column v is a signed upper unipotent.

In particular v_p(w_v)=max(0,v_p(a_v)). More generally for noncyclic A_v one has v_p(w_v)=max(0,inf v_p(A_v minus zero)): clear other denominators by p-unit integer multiplication and combine with w_v. Therefore bounded p-width along a sequence with content v_p(c)→+infinity forces a noncyclic root and the full group. In the proper cyclic case widths grow exactly as dictated by the above square-content identity.

Full finite-adelic density permits content |c|=q for any prescribed positive rational q (choose at each exceptional prime a matrix contracting/expanding v by the required p-power locally, and require integrality elsewhere; these are open conditions in the restricted product). Thus each H cusp orbit has represented parameters a q² for every positive rational q.

Fix one H cusp orbit C, and for each represented a>0 set
  m(a)=number of Gamma-orbits in {v in C:a_v=a},
a cardinal in N union {infinity}. We prove that EVERY m(a) is infinite.

## 2. Local Hecke lift geometry

Fix a prime p (any prime projectively; one can take p odd to avoid sign discussion) and n>=1. By full finite-adelic density choose h in H integral outside p, with local Cartan decomposition h=k1 diag(p^n,p^-n) k2 in SL2(Q_p), k_i in SL2(Z_p). Its base-vertex displacement is 2n on T_p.

Let o denote the standard vertex Z_p², L=SL2(Z_p), and put Gamma'=Gamma intersect h^-1 Gamma h, Gamma''=Gamma intersect h Gamma h^-1. Since h integral outside p, Gamma' is exactly the subgroup of Gamma fixing h^-1 o, and Gamma'' the subgroup fixing h o. (An integral p-adic matrix whose determinant is one preserves a lattice exactly, not just up to homothety.) Gamma p-density means Gamma acts transitively on the sphere of radius2n around o, because each point condition is open and L is transitive. Thus left cosets
  Gamma' gamma -> gamma^-1 h^-1 o
identify with that sphere, and similarly Gamma'' cosets using h o.

The sphere of even radius2n is parametrized by primitive projective directions in P1(Z/p^(2n)): a line represented by primitive v corresponds to the lattice Z_p v+p^(2n) Z_p² up to homothety. In particular h^-1 o corresponds to k2^-1 e1 modulo p^(2n), since diag(p^-n,p^n) o after scaling by p^n gives Z_p e1+p^(2n)Z_p².

A fixed Gamma cusp class Gamma[v] splits into Gamma'-classes parametrized by double cosets Gamma'\Gamma/Gamma_v; these are the orbits of Gamma_v on the sphere just identified (right multiplication by delta in Gamma_v sends the sphere vertex by delta^-1). This is a set bijection, not an approximation.

Write u=k2 gamma v, a primitive p-integral vector. If h gamma v=c v' with v' globally primitive integral, then h gamma integral outside p gives |c| a power of p, and
  v_p(c)=min(n+v_p(u1), -n+v_p(u2)).
Hence content exponent +n (maximal contraction) occurs exactly when u2 is divisible by p^(2n) and u1 is a p-unit, i.e. when gamma^-1 k2^-1 e1 is the direction of v modulo p^(2n). This is exactly ONE sphere vertex, on the ray to v. Gamma_v fixes it (it preserves the rational line and is integral at p). Thus each source Gamma cusp class has exactly ONE Gamma'-lift with maximal contraction.

Likewise exponent -n (maximal expansion) occurs exactly when u2 is a p-unit, equivalently the sphere direction gamma^-1 k2^-1 e1 is not equal to [v] modulo p. After an integral determinant-one basis change taking v to e1, these sphere points are exactly the opposite affine chart [x:1], x in Z/p^(2n), of cardinality p^(2n). The cusp group in this basis is U(w_v Z), acting on that chart by translations x -> x+w_v (or inverse translations under the above coset identification). Consequently the number of orbits of this subgroup on the expansion chart is
  p^min(2n,v_p(w_v))
  = p^min(2n,max(0,v_p(a_v))).
This computation is exact and applies also to h^-1 (whose Cartan depth is the same).

## 3. Multiplicity recurrence

Conjugation by h sends Gamma' to Gamma'' and induces a bijection of the corresponding cusp lifts inside the fixed H cusp orbit C. For a lift of source parameter a and maximal contraction +n, we have |c|=p^n, so target parameter is a p^(2n). Applying h^-1 to that lift has content exponent -n, maximal expansion. Conversely every inverse-expansion lift of target parameter a p^(2n) arises uniquely this way. (If h gamma v=c v', then h^-1 v'=c^-1 gamma v.)

The source lifts are precisely one from each Gamma cusp class counted by m(a). The target inverse-expansion lifts are precisely
  p^min(2n,max(0,v_p(a)+2n))
from each Gamma cusp class counted by m(a p^(2n)), by Section 2. Counting the bijection gives the cardinal equality
  m(a) = p^min(2n,max(0,v_p(a)+2n)) m(a p^(2n)).
No finite counting hypothesis was used to establish this equality. Since a is represented, the target parameter is represented (already by its unique contracting lift, or by adelic density). For n tending to infinity, the multiplicative factor tends to infinity. Thus m(a) cannot be finite positive.

**Consequence:** under the proper cyclic-root alternative, every represented canonical parameter in every H cusp orbit occurs in infinitely many distinct Gamma cusp classes. Finite multiplicity of even ONE represented parameter within ONE orbit implies that the cyclic-root alternative fails, hence by the separate noncyclic-root theorem H is the full SL2(Q). This is stronger than merely saying there are infinitely many distinct cusp widths. No finite multiplicity assumption follows here from Springer uniqueness, and no claim is made that all rational lines are cusps.

## 4. Further canonical-vector condition

Within a single cusp orbit choose a base parameter a0. The vectors x_v=sqrt(a_v) v, up to sign, form an H-invariant signed set; after dividing by sqrt(a0) they are rational because all parameter ratios are rational squares. There is exactly one pair of these normalized vectors per represented rational line. The associated transvection I+x_v(x_v^T J) is the canonical positive generator of that projective root subgroup, and all such transvections belong projectively to H.

If x,y are two normalized cusp vectors in the original scaling and d=det(x,y) (rational for a single orbit), one gets an elementary reciprocal-determinant obstruction. In a real determinant-one basis with x=e1 and y=(r,d), the two canonical transvections send y by integer slope translations and send x to (1-rd,-d²), respectively. If d=+/-1/q with integer q>1, the latter is collinear with U_x(-q²)y, but its second-coordinate magnitude is d² rather than |d|, giving two distinct normalized vectors on the same line, contrary to cyclic roots. Such determinants therefore force the noncyclic-root alternative. Finding an exact reciprocal determinant in the rational orbit is not guaranteed by local density, which controls only finitely many prime valuations at once.

The Hecke multiplicity theorem and this vector obstruction supply concrete new conditional criteria. They do not prove that Springer uniqueness yields finite multiplicity or an exact reciprocal determinant. Any appeal to Greenberg–Shalom for lattice arithmeticity remains conditional; the recent Wang preprint on rational unipotent groups is not used as an established theorem here.

## 5. Invariant cusp residue in virtual first cohomology (precise missing lift)

Under the proper cyclic-root alternative, the multiplicity theorem gives infinitely many distinct cusp classes in Gamma, even for a single represented parameter. The rational homology classes of positive cusp loops, one for each Gamma cusp class, are linearly independent.

Proof: first for torsion-free Gamma, its quotient surface is oriented and has infinitely many cusps. For any finite selected set of cusp loops choose a different spare cusp. For each selected cusp, a proper oriented arc joining it to the spare cusp, avoiding neighborhoods of the other selected cusps, gives a homological intersection functional on compact 1-cycles. Its values on the selected peripheral loops are +/-1 on the selected endpoint and zero on the others (orient the arc appropriately). Thus no finite relation among those classes. For general Gamma pass to a torsion-free finite-index subgroup Gamma0 (subgroup of a sufficiently deep torsion-free modular congruence group). Each original cusp loop transfers to a nonzero sum of positive peripheral loops over its own cusp, with disjoint peripheral supports for distinct original cusps. The cover still has infinitely many cusps. A relation upstairs would contradict their independence, so transfer proves independence downstairs.

Let V be the virtual rational character space of Gamma: the direct limit of Hom(Gamma',Q) under restriction to finite-index subgroups Gamma'. The commensurator H acts on V by conjugation on finite-index intersections. For any actual character phi of Gamma', and a rational cusp line v in the cusp set, let U_v(m a_v) be the positive generator of the projective Gamma' cusp subgroup, where m is a positive integer. Define its normalized residue
  res_phi(v)=phi(U_v(m a_v))/m.
This is well-defined on rational lines, constant on Gamma' cusp orbits, unchanged by further finite-index restriction (both numerator and m multiply by the subgroup index in the cyclic cusp group), and H-equivariant because conjugation preserves the canonical positive generators after primitive basis rescaling.

Thus the residue map res:V -> Q^{cusp set} is a well-defined H-module map with the natural permutation action on functions, using projective rational groups. Choose one H cusp orbit C. Its characteristic function 1_C is H-invariant and is in the image of res: by peripheral homology independence choose a homomorphism phi:Gamma->Q taking value w_v/a_v on each positive Gamma cusp generator for v in C and zero on all other cusp generators. Extend this prescription linearly from the independent peripheral subspace of H1(Gamma,Q) to the rest. Then res_phi=1_C.

This exhibits a nonzero invariant vector in the quotient V/ker(res). It does NOT exhibit an invariant vector in V: conjugation may mix nonperipheral homology, so an arbitrary lift of 1_C need not be invariant. The precise module obstruction is the lifting class in H^1(H,ker(res)); neither perfectness (which only gives H^1(H,Q)=0) nor uniqueness of finite-dimensional irreducibles proves this infinite-dimensional obstruction vanishes. An arbitrary virtual character does not extend to H. The next section proves extension for an actual invariant class, isolating the invariant-lift obstruction.

## 6. Actual invariant virtual characters extend to H

Under full finite-adelic density, the extension step for an actual H-invariant class v in V is unconditional.

For a finite prime set S, write H_S=H intersect SL2(Z[1/S]) projectively. Its local projection to the product over S is dense (choose an adelic open set requiring integrality outside S). It acts on the product of Bruhat–Tits trees with a strict fundamental cube Q: each local group preserves the two vertex types and is transitive on vertices of each type and on edges; density gives the same transitivity on every tuple of product cells. Hence each cell orbit has exactly one representative in the chosen cube, and all points of that representative are fixed by cell stabilizers (no inversions). Vertex stabilizers A are commensurable with Gamma (both preimages of compact-open local subgroups, with integrality outside S).

Represent v by phi on a finite-index subgroup Gamma'. For any such A (indeed any subgroup of H commensurable with Gamma), choose finite-index normal N in A contained in A intersect Gamma'. For a in A, invariance of v says phi|N and its a-conjugate agree on some finite-index subgroup of N. They agree on N itself, since restriction of Hom(N,Q) to any finite-index subgroup is injective (each element has a positive power in that subgroup, and Q has no torsion). Thus phi|N is A-invariant. The rational transfer homomorphism H1(A,Q)->H1(N,Q), divided by [A:N] and followed by phi|N, gives a unique character phi_A:A->Q extending phi|N. (Transfer of an element of N to the abelianization of N is the sum of its conjugates over coset representatives; invariance gives precisely [A:N] times its phi value.) It is independent of N by finite-index restriction injectivity. If A,B are adjacent vertex stabilizers, phi_A and phi_B agree on their edge intersection, since both represent the same virtual class there.

The group H_S is the colimit of its vertex stabilizers with identifications of the edge stabilizers for the strict fundamental cube. Here is a direct justification. Form the abstract colimit C of the vertex groups with those edge identifications; each vertex group injects into C because the natural map C->H_S restricts to its original embedding. Form the C-indexed cube complex by identifying face copies using the corresponding face subgroups (all inclusions consistent across edges). The map to the actual product of trees given by C->H_S is locally isometric: direction cosets are exactly the actual edge-stabilizer cosets, and product-direction links are full by local density of the actual vertex stabilizer (intersection of H_S with the local compact-open stabilizer is dense therein). The resulting connected cube complex has finite links and unit cubes, hence complete; its CAT(0) universal cover embeds isometrically in the target by the local-isometry property, so the deck group is trivial and the cube complex itself embeds. Any kernel element of C->H_S fixes the base corner in this complex, hence lies in the corresponding vertex group, where the map is injective. Surjectivity follows from generation by the vertex stabilizers: follow an edge path from the base vertex to its h-image and at each step use the appropriate translated stabilizer to move the representative cube to the next edge, using local edge transitivity; the final discrepancy fixes the base vertex. Thus the colimit assertion holds.

Consequently the compatible phi_A glue to a homomorphism phi_S:H_S->Q. Its restriction to Gamma is the unique actual Gamma character representing v. The construction is compatible as S grows: all vertex stabilizers of the smaller localization remain commensurable with Gamma in the larger localization, and the extension on each is unique. Their generated groups H_S exhaust H, so phi_S glue to phi_H:H->Q. Perfectness of H forces phi_H=0 and hence v=0.

Therefore any nonzero invariant virtual character yields a contradiction under the reductions. In Section 5 the invariant *quotient* residue class is nonzero; lifting it to an invariant virtual character is now the sole missing step in this cohomological route. No vanishing of the lifting obstruction is asserted.
