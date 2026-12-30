# Finite-adelically discrete branch: support hitting sets and minimal products

Status: new structural criteria for the hard branch Gamma=H intersect SL2(Z) finite. No uniform core-detecting quotient, no contradiction to Springer.

Assume H<=SL2(Q) Zariski dense, no nontrivial finite quotient, no nonidentity unipotent, and Gamma finite, hence H is discrete in finite adeles. Local p-projections are dense by the established Lie-closure argument. Work projectively when discussing finite stabilizers (finite rational subgroups cyclic of order <=3; ordinary SL2 finite torsion orders bounded also suffice).

## 1. Hyperbolic support and proper finite-product action

For each infinite-order g in H define S(g)={p : v_p(tr g)<0}. This is finite and nonempty. Indeed if the trace is integral at every finite place, then by Cayley–Hamilton the cyclic subgroup is locally bounded everywhere, and integral outside finitely many primes (powers remain integral there); thus its finite-adelic closure is compact. Since H is discrete in finite adeles, intersection with this compact closure is finite, contradicting infinite order. Equivalently a rational matrix with integral trace acts elliptically on every Bruhat–Tits tree.

For a subgroup K<=H and a finite prime set P, K acts properly on the product of T_p over P iff P meets S(g) for every infinite-order g in K. Necessity: otherwise g fixes a vertex in each factor, infinite stabilizer. Sufficiency: the stabilizer of a base tuple then consists only of torsion, hence is finite (bounded exponent rational linear group by Burnside–Schur; projectively finite cyclic <=3). All other vertex stabilizers are commensurable via finite spheres in the locally finite product, and a finite basepoint stabilizer implies proper action.

Every fg K has such a finite P: choose all denominator primes of its generators. Then outside P it is compact-bounded, so its intersection with a compact tuple stabilizer over P is a finite-adelically compact subset of discrete H.

## 2. Bounded factor count implies a fixed finite product for H

Suppose there is m<infinity such that each fg K<=H has a proper product certificate using at most m primes (allowed to depend on K). By Section 1, every finite subfamily of the nonempty finite sets S(g) has a hitting set of size <=m. Then the entire family has such a hitting set P. One elementary compactness proof branches finitely on choosing a prime in a first uncovered finite S(g): at depth at most m a branch hits the finite initial subfamily; König's lemma/finite-branching compactness over an increasing list yields one global branch. Equivalently induct on m: choose a fixed S(g0); some p in it survives as part of hitting sets for arbitrarily large initial subfamilies; remove all sets containing p and induct on m-1.

Hence H acts properly on a fixed finite product of trees. Conversely if H acts properly on a fixed finite product, all subgroups do. Therefore:
- Either H projects discretely to a fixed finite product;
- Or along every fg exhaustion the minimal proper factor count is unbounded (nondecreasing under inclusion, so tends to infinity).

This does not itself give a uniform-dimensional quotient in the first branch; a discrete infinitely generated rational group acting on several trees need not be covered by Malcev finite generation.

## 3. Structure of a minimal fixed finite product

Suppose P is minimal by inclusion such that the projection of H to the product over P is discrete. Necessarily |P|>=2 (dense single-place projection cannot be discrete).

For any finite set Q of distinct primes, let C be the closed projection closure, with dense individual coordinate projections. Such a closed subgroup splits off full local factors until the remaining product projection is discrete. Proof: intersect with a product of torsion-free compact open pro-p groups U_p. A closed subgroup of a product of pro-p groups for distinct primes decomposes as product of its coordinate subgroups: approximate the p-primary component of any element by integer powers using CRT in finite coprime-order quotients, then take limits. Thus if C nondiscrete, some C intersect the single local factor is infinite (indeed nondiscrete compact intersection). This intersection is a closed normal subgroup of the local factor, since normalized by C and its coordinate projection is dense. Topological simplicity of PSL2(Q_p) forces it to be the entire factor. Split it off and iterate. A remaining nonempty discrete projection is a proper finite-product discrete projection of H.

Minimality of P therefore implies that the projection closure over EVERY proper subproduct Q of P is the FULL product (otherwise split off full factors and find a smaller discrete projection).

Fix p in P and let L_p be the H stabilizer of a base tuple at all factors P minus {p}. It is infinite (dense proper-subproduct projection, open stabilizer), commensurated by H, and Zariski dense (the connected part of the Zariski closure of an infinite commensurated subgroup is normalized by Zariski-dense H, hence full). Its action on T_p is proper: any additional compact vertex condition makes a compact intersection in the discrete full P projection. Thus L_p is a discrete p-tree subgroup, virtually free in the sense of a graph of finite cyclic groups; projectively its finite vertex groups have orders 1,2,3.

Its minimal T_p subtree is full: finite-index subgroups of a non-elementary tree group have the same minimal subtree, so commensuration by H preserves the subtree, and dense local H action forces the full tree. If L_p were finitely generated, its action would be cocompact on that minimal tree (translate a finite subtree spanning generator displacements). The H action on the other factors has finite cube quotient by their full joint density; stabilizers of the finitely many cube vertices are commensurable with L_p, hence also cocompact on T_p. Thus H acts properly and cocompactly on the full finite product, so is finitely generated (Milnor–Svarc), then residually finite by Malcev, contradicting no nontrivial finite quotients.

Hence in every minimal fixed finite product each codimension-one residual stabilizer L_p is an infinitely generated discrete subgroup of the remaining local tree, with dense commensurator and full minimal subtree. This would contradict the local rank-one Greenberg–Shalom hypothesis, if known there. The hypothesis remains conditional; analogous statements for arbitrary tree automorphism groups can fail. This is a structural reduction of the finite-product branch, not an unconditional proof.

## 4. Escape branch gives denominator-disjoint Zariski-dense groups

Suppose instead no finite product projection of H is discrete. For each finite S, the subgroup A_S of H integral at all p in S (base tuple stabilizer) is infinite, since the nondiscrete local projection has infinitely many points in compact-open base stabilizer. It is commensurated (finite sphere indices) and therefore Zariski dense by the connected-closure argument.

Recursively choose finitely generated Zariski-dense K_1<=H; let S_1 be all its denominator primes. Choose fg ZD K_2<=A_{S1}; its denominator set S_2 is disjoint from S_1. Continue with A_{S1 union ... union Si}. Thus H contains infinitely many fg Zariski-dense subgroups with pairwise disjoint denominator prime sets. Each acts properly on its own finite-tree product, and fixes the standard vertices in every other prime set.

This is an exact useful structure but does not force commutation. Given g,h with disjoint denominator sets, choose n so that at each prime outside the denominator set of h where g is not integral, h^n fixes both the base vertex and g^-1 of it (h is integral there, its cyclic closure compact, each finite sphere action finite). At primes where both are integral the commutator is integral automatically. Then [g,h^n] is elliptic outside the denominator set of h; similarly [h,g^m] elliptic outside that of g. To make a commutator elliptic at both active sets simultaneously by powers requires mutually growing congruence precision as hyperbolic translation lengths grow, and the above independent argument does not give simultaneous control. Aligning split local apartments by conjugation may avoid powers, but needs exact joint control of the two changing axes without introducing new denominator primes. No such construction obtained.

## 5. Support union lemma

For any two infinite-order g,h in NIU H there exist positive k,m with
  S(g^k h^m) contains S(g) union S(h).

Proof: at each prime in S(h), h has eigenvalues mu,mu^-1 with |mu|_p>1 after ordering, and is split over the local field (or use its eigenbasis in a quadratic extension; nonintegral trace implies one expanding eigenvalue). Since g is nonidentity infinite-order semisimple, its eigenvalue ratio is not a root of unity. Each diagonal entry of g^k in the h eigenbasis is an exponential expression a lambda^k+b lambda^-k, with a+b=1 at k=0, hence can vanish for at most one integer k (or never). Choose k>0 outside the finitely many excluded values to make both diagonal entries nonzero at all primes in S(h). Then tr(g^k h^m)=alpha mu^m+beta mu^-m, with alpha!=0, is nonintegral at every such prime for all sufficiently large positive m. At p in S(g) minus S(h), h is elliptic with compact cyclic closure. Choose m arbitrarily large multiples of a common period deep enough that h^m is near I at these finitely many primes. The trace of g^k h^m remains nonintegral there, since tr(g^k) is nonintegral (g hyperbolic at p and k>0). This proves the inclusion; additional primes may appear.

Since H is unbounded at every p and Zariski dense, one can find elements hyperbolic at each chosen p (dense projection), and iterate to find a single element whose support contains any prescribed finite prime set. This does not bound the minimal proper factor count and does not contradict Springer uniqueness, which imposes no uniform denominator-support bound.

## 6. Remaining gap

The fixed-product branch now has explicit infinite-rank local residual stabilizers with dense commensurator. The escape branch has disjoint-denominator fg ZD subgroups. Neither yields a nontrivial finite quotient or alternative fixed-dimensional representation on a fixed core. Proper actions on products of several trees alone cannot imply residual finiteness: there are finitely generated simple irreducible product-of-trees lattices (not rational-linear). Conversely infinite rank linearity alone does not imply residual finiteness. The needed bridge must exploit rational arithmetic and/or Springer finite-stage rigidity beyond these geometric properties.

## 7. Conditional exclusion of the entire branch via local Greenberg–Shalom

Assume the rank-one p-adic case of Greenberg–Shalom: a discrete Zariski-dense subgroup of SL2(Q_p) with dense commensurator is a lattice. Then every finitely generated Zariski-dense subgroup K of a finite-adelically discrete rational H must be virtually free.

Indeed choose a minimal finite proper tree product for K, which exists by its finite set of denominator primes. Bounded local projections may be discarded: they have a finite base-vertex orbit, so properness of the full product implies properness of the remaining factors. If the minimal product P has at least two factors, then every proper subproduct projection is nondiscrete by minimality. In particular each local projection is nondiscrete and unbounded; its nonzero Lie algebra is normalized by Zariski-dense K, hence closure open and full. The pro-p closure decomposition in Section 3 then implies full density in every proper subproduct of P. As in Section 3, the residual vertex stabilizer at all but one factor is discrete and Zariski dense in the remaining tree factor, and commensurated by the dense local projection of K. The assumed local GS gives a lattice. In the rational case its torsion subgroup stabilizers have uniformly bounded order, so a tree lattice has finite quotient (each vertex orbit contributes a reciprocal stabilizer bounded below to the covolume sum); hence cocompact on that tree. Full proper-subproduct density of K gives a finite cube quotient in the other factors. Thus K is a uniform lattice in the product of the p-adic factors in P.

The lattice is irreducible by minimality/full proper-subproduct density. Its rank sum is at least two. Margulis superrigidity forbids its unbounded real Zariski-dense rational representation: a continuous homomorphism from a p-adic projective simple factor to a real Lie group is trivial, since a sufficiently small compact open subgroup maps into a neighborhood with no nontrivial subgroup, giving an open normal kernel; compact error cannot account for the unbounded real image. Contradiction. Therefore |P|=1, so K acts discretely on one tree and is virtually free.

The Zariski-density qualification is important (e.g. rank-two diagonal tori can act properly on two trees). In a Springer exhaustion one fixes a Zariski-dense core, so every later fg stage is Zariski dense. Under local GS these stages are all virtually free, and the previously established fixed-dimensional compact-character obstruction for such exhaustions rules out this discrete-adelic branch. This is a conditional reduction of BOTH the fixed-product and unbounded-factor branches to the single-factor GS question. No unconditional local GS theorem has been proved here.
