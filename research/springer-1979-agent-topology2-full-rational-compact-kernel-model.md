# Exact simple-product compact kernels already occur for the full rational group

This note tests whether the compact-kernel obstruction of 434549d is specific to a faithful NIU rational subgroup. It is not: the exact full-product compact kernel, even a split wreath completion with a faithful dense rational section, occurs already for the desired full SL₂(Q) quotient. We also obtain an exact arithmetic interpretation of the class stabilizer in the general residual case.

## 1. Correction on A₇ and the modular group

Projectively PSL₂(Z)=C₂*C₃ does not surject onto A₇; A₇ is one of the exceptional alternating groups that are not (2,3)-generated. An elementary check suffices. An involution in A₇ is a double transposition. An element of order three is either one 3-cycle or two disjoint 3-cycles. A single 3-cycle and a double transposition cannot act transitively on seven points (their orbit connectivity graph has only four linking edges). If the element of order three has two 3-cycles and one singleton, a transitive pair needs the two transpositions to join the three orbit blocks, in a path with the singleton at an end (the singleton cannot meet both disjoint transpositions). Relabel to b=(1 2 3)(4 5 6), a=(7 1)(j 4), where j=2 or 3. Each pair preserves a proper seven-triple family:

    j=2: 123, 347, 157, 267, 146, 245, 356;
    j=3: 123, 247, 357, 145, 167, 256, 346.

Thus neither generates A₇. These are the two possible Fano-plane actions, each in fact of order 168. The failure of A₇ specifically is merely the two-generator presentation of the modular group, not a prohibition on noncongruence simple quotients.

For a concrete larger simple quotient use A₉. The permutations

    a=(4 5)(3 9)(1 2)(8 6),
    b=(2 1 4)(3 7 8)(5 6 9)

have orders 2 and 3 respectively and generate A₉. I verified the order 181440 by exact breadth-first enumeration of the generated permutation group (closure under composition with a and b, starting at the identity). This example is also recorded in the finite-generation literature. Since q(q²−1)/2=181440 has no integral solution q (q=71,72 straddle the target), A₉ is not a PSL₂(F_q) composition factor for any prime q. Accordingly its quotient of PSL₂(Z) is noncongruence.

Alternatively the sporadic Janko simple group J₁ is (2,3)-generated (standard generators a,b with ab of order 7, ababb of order 19), has order 175560 and no outer automorphism. The ATLAS records the generators: https://brauer.maths.qmul.ac.uk/Atlas/spor/J1/ ; the primary standard-generator paper is R. A. Wilson, *Standard generators for sporadic simple groups*, https://webspace.maths.qmul.ac.uk/r.a.wilson/pubs_files/sgensweb.pdf ; the triviality of the outer automorphism group is also explicitly recorded by Key–Moori, *Codes, designs and graphs from the Janko groups J₁ and J₂*, https://www.math.clemson.edu/~keyj/psfiles/jenjamJC.pdf . Its order likewise is not q(q²−1)/2 for any integer q.

## 2. General class stabilizer = finite quotient extension criterion

Retain the general complementary construction: H is faithful rational and dense in G (the restricted product of projective local groups outside S), K is the product compact open, A=H∩K, φ:A→F is a surjection onto a nonabelian finite simple F not occurring in any continuous finite quotient of K, and B=ker φ. The earlier result gives compact kernel N≅F^J of G_B→G_A≅G, where J is a transitive quotient of I=H/A and is identified with G/L', L' an open subgroup containing K.

Let π₀:N→F be the base-block coordinate map. It is the restriction to N of the quotient map \bar A→\bar A/\bar B≅A/B=F. The equivalence relation on blocks was defined by the graph of an isomorphism of two F coordinates. Equivalently two block coordinates are identified exactly when their kernels in N coincide (both are surjective to the same simple F). Hence the preimage π⁻¹(L') in G_B is exactly the normalizer of ker π₀. Conjugation on N/ker π₀ therefore gives a continuous homomorphism

    π⁻¹(L') → Aut(F).

On A this homomorphism is the inner automorphism determined by φ(a): in the quotient \bar A/\bar B one has φ₀(a n a⁻¹)=φ₀(a)φ₀(n)φ₀(a)⁻¹. Thus the homomorphism extends the original inner quotient of A to H∩L'.

Conversely let L₀ be any open subgroup of G containing K. If there is a homomorphism

    ψ:H∩L₀ → Aut(F)

whose restriction to A equals Inn∘φ, then its kernel contains B. Consequently it is continuous for the permutation topology of H⊂G_B and extends uniquely to the closure of H∩L₀, namely π⁻¹(L₀). This extension is finite-valued, and its restriction to \bar A is the inner quotient map, by density of A. On N its kernel is therefore exactly ker π₀ (F is centerless). This kernel is normalized by all π⁻¹(L₀); hence L₀≤L'.

We have established the exact equivalence:

    L₀≤L'  ⇔  Inn∘φ extends to a finite homomorphism H∩L₀→Aut(F).

In particular the class partition identifies some local q-direction precisely when the noncongruence simple quotient extends as an inner automorphism quotient to the subgroup allowing denominators at q in addition to the original residual support. This is a firm arithmetic characterization of the compact-kernel coordinate geometry; it does not require a split extension or assumption that F is complete.

## 3. Full PSL₂(Q): the kernel is the *entire* product over all adelic cosets

Take H=PSL₂(Q), with A=PSL₂(Z) and K the full finite-adelic product of projective compact opens. Diagonal H is dense in G by strong approximation; concretely additive Q is dense in the finite adeles and elementary root groups generate each local SL₂, whose finitely supported products are dense in the restricted product. H has no nontrivial finite quotient since its rational upper and lower elementary additive groups are divisible abelian and generate H. It is perfect for the same elementary commutator reason (a nontrivial rational diagonal conjugation produces every root parameter as a commutator).

Choose φ:A→F with F=A₉ or J₁ as above. The earlier construction applies, giving N=F^J. In fact J=I=H/A. If the class stabilizer L' contained the full q-local factor for any prime q, §2 would yield a homomorphism on

    PSL₂(Z[1/q]) = H∩(G_q × ∏_{r≠q} K_r)

to Aut(F) whose restriction to A contains Inn(F)≅F. Its image would therefore have F as a nonabelian simple composition factor (for A₉, Aut(F)=S₉; for J₁, Aut(F)=F). But the classical Serre/Mennicke congruence subgroup theorem for SL₂(Z[1/q]) says every finite-index subgroup is congruence. Thus any finite quotient factors through a congruence reduction modulo an integer prime to q, whose nonabelian simple factors are among PSL₂(F_r). This excludes F. Primary source: J.-P. Serre, *Le problème des groupes de congruence pour SL₂*, Ann. of Math. 92 (1970), 489–527, https://annals.math.princeton.edu/1970/92-3/p06 ; author's PDF https://www.college-de-france.fr/media/jean-pierre-serre/UPL8543926451197744553_Serre_Pb._Congruence_SL2.pdf .

By the earlier description of open subgroups containing K, the absence of any full q-local factor implies L'=K. Therefore the exact compact kernel is

    N = F^{H/A},

with all coordinate quotients independent. This is within the actual full faithful rational group, not merely the abstract semidirect countermodel.

Even exact A₇ occurs for the full rational H if one starts at the smaller congruence compact open A₀=projective Γ(2): it is free of rank two and maps onto A₇ (e.g. the generators (1 2 3),(3 4 5 6 7) from the ATLAS https://brauer.maths.qmul.ac.uk/Atlas/alt/A7/). Its compact closure is open in the finite-adelic K. The same compact-kernel argument produces a full infinite product of copies of A₇ over a transitive quotient of H/A₀. A fixed finite-index shrink of the base compact opens does not affect the nature of this phenomenon.

## 4. A split wreath completion with a faithful dense rational section

Choose F=J₁ in §3, so F is centerless and Aut(F)=Inn(F). For any set I, every continuous automorphism of F^I permutes the coordinate factors and acts on each coordinate by an automorphism of F. Indeed its projection to one coordinate is a continuous surjection to F, so kills an open subgroup and depends on finitely many coordinates. Such a surjection from a finite product to simple nonabelian F uses exactly one factor, by commuting normal images. Applying the same to the inverse proves that the resulting coordinate map is a permutation.

For the extension G_B of G by N=F^I, conjugation by g∈G_B therefore decomposes uniquely as

    α_g = Inn(c(g)) ∘ σ_{π(g)},

where σ is the permutation action of G on I, which already describes the coordinate action, and c(g)∈F^I is unique because N is centerless and F has no outer automorphisms. Uniqueness gives the cocycle identity c(gh)=c(g)σ_{π(g)}(c(h)), and c(n)=n for n∈N. Hence

    g ↦ (c(g),π(g))

is a homomorphism G_B→F^I⋊G, injective since on N it is the identity, and surjective since each lift of π(g) can be adjusted by an element of N. It is continuous: for each target coordinate, the source coordinate permutation is locally constant (I is discrete) and the inner automorphism is determined by conjugation on finitely many elements of that factor, whose images in the finite target F vary continuously. The inverse is continuous by the open mapping theorem for locally compact second-countable groups (or by restriction to compact-open preimages). Thus the completion is the actual topological split wreath product F^I⋊G.

Restrict this isomorphism to the dense subgroup H=PSL₂(Q). Projection to G is its faithful diagonal inclusion, and H is exactly a dense graph of a cocycle into F^I (over its own rational projection). Consequently neither the split compact extension, the existence of a dense faithful rational section on the rational subgroup, nor the exact independent finite-coordinate lamp behavior can be prohibited by Springer uniqueness or rational faithfulness alone.

The cocycle is the familiar coinduced one: with coset representatives r_i and r_{i₀}=1, one can label fibers so that c(h)_{hi}=φ(r_{hi}⁻¹ h r_i). Its rational-domain definition does not extend continuously to G, as expected from noncongruence of φ. This is precisely what creates the large compact kernel in its graph closure.

## 5. What remains specific to the NIU minimal-support branch

The full rational example above has no inside-S discrete residual factor (S is empty here). If instead S contains a prime p, full rational H has A=SL₂(Z[1/S]) (projectively), which is neither discrete inside p nor a source of such noncongruence simple quotients, by the same S-arithmetic congruence theorem. Thus the distinguishing information in the actual NIU residual branch is not abstract kernel size, split structure, dense graph section, or BNG: it is the **simultaneous discrete inside-p embedding of the infinite-rank residual A**.

For a putative NIU H, minimal-support discreteness means H is itself discrete in the mixed product G_p×G_A, although both projections are dense: choose a p-identity neighborhood meeting A discretely in {1} and multiply by the complementary compact open K, whose rational preimage is A. Adding a compact kernel to the complementary completion preserves this diagonal discreteness. That is a geometric distinction from the full rational S=∅ example. However the compact kernel acts only on the complementary fiber; the inside-p action of H is discontinuous for the complementary topology, so no automatic extension produces a compact action on the p-tree or an algebraic representation. In fact A remains p-discrete while dense in its compact-open complementary closure; a continuous extension of the p-projection on that closure would have compact image, impossible for infinite discrete A.

Consequently the abstract extension criterion of §2 supplies a precise new arithmetic target: determine which of the noncongruence simple quotient maps of the inside-p discrete A extend to H with one complementary denominator prime added. If none extend, the kernel is the full product just as in the true rational model. If some extend, the corresponding class directions collapse. Neither behavior currently contradicts the Springer hypotheses. A proof that the mixed discrete dense embedding forces congruence subgroup rigidity of A (rather than merely of the arithmetically larger full S-integer group) would contradict its already proved infinitely generated free-product structure. That further arithmetic step is still missing.
