# Minimal local-product obstructions and exact Greenberg–Shalom scope

This audits the conditional Greenberg–Shalom (GS) argument. It establishes a useful unconditional dichotomy and necessary properties of actual finite witnesses for a hypothetical NIU rational group. It is not a proof of GS or of the universal Springer gap.

## 1. Fixed finite witnesses and minimal discrete product

In fact only assume H<=SL2(Q) is Zariski dense and has nondiscrete image at each individual completion (including R), not necessarily that every image is the full local group. The stronger actual Springer assumptions imply these.

Choose e in H real elliptic of infinite order: the closed real image is nondiscrete and Zariski dense, hence its nonzero Lie algebra is an ideal of sl2, so the closure is all SL2(R). The real open region |tr|<2 away from the finite rational torsion trace possibilities supplies e. Choose finitely many H elements generating a Zariski-dense core (Noetherianity, or two hyperbolics with disjoint eigenpairs via density). Let P be the finite denominator support of e. At each p in P choose an infinite-order element b_p in H cap SL2(Z_p): individual nondiscreteness gives infinitely many elements of H in this compact open, while a rational determinant-one matrix of finite order has order in {1,2,3,4,6}. A bounded-exponent subgroup of GL2(C) is finite (Burnside's linear theorem), so this intersection has an infinite-order element. Alternatively for the actual all-place dense H choose b_p in an open integral region with trace not in {-2,-1,0,1,2}.

These finitely many elements form a fixed set F. Every finitely generated J<=H containing F has Zariski-dense image at every place; at infinity e gives a nondiscrete cyclic subgroup; at p outside P the e powers lie in SL2(Z_p), and at p in P use b_p. Thus J has NONDISCRETE image at every individual completion, even primes later introduced by arbitrary other generators.

For J finitely generated let R_J be its finite set of denominator primes. Its diagonal image in SL2(R)×prod_{p in R_J}SL2(Q_p) is discrete, as J<=SL2(Z[1/R_J]). Pass to projective image. Projectivization is a quotient by finite centers and retains discreteness and all the Zariski-dense/nondiscrete assertions. Every nonempty local projection of a rational projective group remains injective.

Choose inclusion-minimal nonempty T within {infinity} union R_J such that the projected projective J is discrete. By the fixed witness, |T|>=2. Zariski density at each distinct local field and minimality give precisely irreducibility in Brody–Fisher–Mj–van Limbeek, *Greenberg–Shalom’s commensurator hypothesis and applications*, arXiv:2308.07785, Definition 3.1 (preprint numbering). Their Proposition 3.4 upgrades this to almost-dense projections onto each proper subproduct. Since our projective images lie in the positive factors PSL2(Q_v), these proper projections are DENSE in the product of those positive factors.

Primary PDF: https://homepages.math.uic.edu/~vanlimbeek/papers/commensurator-hypothesis.pdf (Def. 3.1, Prop. 3.4, Prop. 4.1).

## 2. Why a lattice in the minimal product forces a rational unipotent

Suppose for ANY one such J,T that the projective J is a lattice in product_{v in T} PSL2(Q_v), without assuming GS. Then Bader–Furman, *Super-rigidity and non-linearity for lattices in products*, Theorem 1.2, applies to each omitted-place homomorphism

    J_projective -> PGL2(Q_w),  w not in T,

if its image is unbounded (and Zariski dense, which holds). Indeed the theorem needs dense projections to individual factors, an lcsc ambient product, and adjoint connected simple algebraic target over a complete valued field. All apply. It produces a continuous homomorphism factoring through one local v in T. The source and omitted target places differ, and every such homomorphism is trivial:

* real source to finite-place target: connected image in totally disconnected group is trivial;
* finite-place source to real target: the real Lie target has no small subgroups; some open source subgroup is killed, and topological simplicity forces triviality;
* distinct finite places p and q: an open pro-p subgroup maps to a compact pro-p subgroup inside a q-adic Lie group, whose intersection with a sufficiently small pro-q compact open subgroup is trivial. The image of the pro-p subgroup is therefore finite. Kernel open and topological simplicity again force the whole map trivial.

Thus ALL omitted local projections are bounded. In particular infinity cannot be omitted, since the real image is unbounded by Zariski density plus nondiscreteness (a compact real subgroup is conjugate into a torus, not Zariski dense).

For each finite prime p outside S=T\{infinity}, the bounded image of the rational J in SL2(Q_p) preserves a Z_p lattice in Q_p^2; projective boundedness lifts to boundedness because the finite central quotient is proper. At all but finitely many p we can use Z_p^2 by finite generation. These finitely modified local lattices patch to a rational-basis lattice over Z[1/S]: choose D so D Z_p^2 is contained in the prescribed lattice and the prescribed lattice is contained in D^(-1) Z_p^2 at all modified primes; the CRT finite-index sublattice of D^(-1) Z^2 gives the desired localization. With a rational GL2 basis change, J now lies in SL2(Z[1/S]).

Its diagonal SL2 image remains a lattice, since it is finite-index in the full inverse image of the projective lattice under the finite central covering. The arithmetic SL2(Z[1/S]) is a lattice in the same full local product. Containment of two lattices implies finite index (covolumes scale by index). Hence some nonzero power of [[1,1],[0,1]] lies in the conjugated J. Conjugate back to obtain an actual nonidentity rational trace-two matrix in H.

BF primary PDF: https://arxiv.org/pdf/1802.09931 (Theorem 1.2, exact dense-projection hypotheses).

Consequently conditional on GS, Proposition 4.1 of BFMvL applies to the minimal T and proves the full rational unipotent membership step for every H satisfying section 1. No representation rigidity, perfectness, or no-finite-quotient hypothesis of Springer is used in this conditional implication.

## 3. Exact unconditional slice criterion

When T includes the real place, take t=infinity. When T has only finite places, take ANY t in T. The restriction that all complementary places are finite is essential below; one cannot make the same assertion about an arbitrary finite t in a mixed T.

Let K=prod_{v in T\{t}} K_v, each K_v a compact open subgroup of PSL2(Q_v), and let L=J_projective cap (G_t×K), identified with its faithful t-projection. L is discrete in G_t (compactness of K and discreteness of J in the minimal product), commensurated by J because conjugate compact opens are commensurable, infinite by the nondiscreteness of the complementary projection, and has Zariski closure all G_t by the standard dense-commensurator argument: the connected Zariski closure of an infinite commensurated subgroup is normalized by the dense commensurator and hence is the full simple algebraic group.

If L is a lattice in G_t, J_projective is a lattice in the full minimal product by an elementary domain argument. For a measurable fundamental domain D for L in G_t, D×K is a fundamental domain for J in G_t×prod_{v≠t}G_v: complementary density and openness of K give coverage up to L, and disjointness follows by any overlap forcing the group element into L, then by the D property. This is the second half of the source proof of Prop. 4.1 and does not use GS once L is a lattice. Section 2 then forces U.

Therefore for hypothetical NIU H, EVERY such slice L for EVERY J containing F must be infinite covolume, and there are two useful unconditional exclusions.

* L cannot be finitely generated. For t=infinity this is Greenberg's established finitely-generated Fuchsian dense-commensurator theorem (reviewed in BFMvL introduction). For finite t, take its minimal invariant subtree in the Bruhat–Tits tree. Since L is Zariski dense and discrete it is nonelementary; the minimal subtree is the convex hull of its limit set, unchanged by passage to finite index. Its dense commensurator preserves that closed simplicial subtree, so the whole PSL2(Q_t) preserves it: it must be the full tree. A finitely generated group acting discretely on a locally finite tree acts cocompactly on its minimal subtree (take the translates of the finite union of segments from one vertex to its finite generating translates; connected and invariant, hence contains the minimal tree). Thus L would be a uniform lattice, impossible here.
* L cannot be virtually normal, even up to commensurability, inside ANY local lattice containing a group commensurable with it. Fisher–Mj–van Limbeek, *Commensurators of normal subgroups of lattices*, Theorem 1.3, proves that an infinite normal subgroup N of an irreducible lattice in a characteristic-zero local simple group, with dense commensurator, is finite index. If a commensurable N is normal in such a lattice, the dense J commensurates it too by transitivity of commensurability; then N and L are lattices. It is enough even that L be uniformly commensurated by an ambient lattice Lambda containing L: Schlichting/Bergman–Lenstra theorem yields N normal in Lambda commensurable with L, reducing to the same exclusion. Thus any candidate slice inside a lattice either fails to be commensurated by that lattice or has unbounded conjugacy-intersection index under it; mere density of its commensurator in G_t does not supply finite index or uniform bounds under Lambda.

FMvL Theorem 1.3 primary PDF: https://mathweb.tifr.res.in/~mahan/normalsubgroups.pdf
Bergman–Lenstra theorem primary abstract: https://www.sciencedirect.com/science/article/pii/0021869389902755

## 4. Integer-trace dichotomy sharply separates the unresolved local place

If H contains an infinite-order a with integer trace, append a to F. Its characteristic polynomial X^2−tr(a)X+1 is integral at EVERY finite place; by Cayley–Hamilton powers a^n for both positive and negative n lie in the Z_p-span of I,a, hence are precompact at p even if a itself is not integral in the standard basis. In a finite product over ANY collection of finite primes the infinite cyclic image is then precompact and hence nondiscrete. Thus every minimal T for the larger F necessarily includes infinity. In this branch the conditional implication needs only GS for infinitely generated Fuchsian groups (more precisely, the slices above), not GS at any p-adic group or higher rank.

Conversely, suppose H has NO infinite-order element of integer trace. For any finitely generated J, intersection with product_{p in R_J} SL2(Z_p) has integer traces everywhere (integral outside R_J already by construction). Every element of this intersection is therefore finite-order. The rational torsion orders are uniformly bounded, hence it is a finite subgroup by Burnside's bounded-exponent theorem. Shrinking the compact-open neighborhood to exclude its finitely many nonidentity points shows that the image of J in the finite-place product indexed by R_J is DISCRETE. (If R_J empty then J is finite; this cannot happen for J containing F.) Hence a purely finite minimal T exists, with >=2 factors. In this branch a lattice in the minimal T is already impossible by the omitted-place superrigidity into the real group. GS only for the p-adic slices in these finite products would suffice.

Both branches produce concrete finite-generated rational J witnesses with minimal product discreteness and infinite-rank, infinite-covolume, densely commensurated local slices. They do not prove existence of an integer-trace element in H, finite-generation of any slice, or GS in either remaining case. The all-degree Springer trace rigidity does not yet rule out the necessary infinite-rank/non-virtually-normal slice alternatives. No full theorem is established.


## 5. The necessary counterexample already exists in a two-place product

For arbitrary minimal T as above, choose a two-element subset B of T containing infinity if T is mixed; all factors of T outside B are then nonarchimedean. Let K be their product of compact open subgroups, and let L_B be the subgroup of projective J whose complementary coordinate belongs to K, identified with its faithful projection to G_B. This is discrete in G_B by the compactness argument, and commensurated by J as before.

Moreover its projection to EACH of the two factors G_v (v in B) is dense. Indeed the projection of J to the proper subproduct indexed by {v} union (T\\B) is dense by unconditional Proposition 3.4, since it omits the other factor of B. For any open U in G_v, the product U×K is open and nonempty, and hence is met by that projected J. Its preimage lies in L_B. Therefore L_B is irreducible in the product of those two local groups.

If L_B is a lattice in G_B, the exact D×K fundamental-domain argument of section 3 applies with G_B in place of G_t. This would make J a lattice in its minimal T and force a nonidentity unipotent. Thus every hypothetical NIU H satisfying section 1 gives an actual irreducible, discrete, INFINITE-COVOLUME subgroup already in a TWO-PLACE product (R,p in the mixed branch or p,q in the purely finite branch). This projected subgroup remains rational diagonal and NIU. It need not be finitely generated; finite generation was only needed for J to have a finite denominator support. No claim that these two-factor groups are Springer or that their existence contradicts a proved general theorem. The required GS product-lattice assertion can be restricted to these two-factor obstructions; one need not solve GS for higher rank or arbitrary many factors.
