# Modular-depth obstruction, congruence reductions, and rank-two locally finite images

Workstream: Springer 19.79, central nonidentity-unipotent gap. Assume a hypothetical faithful rational image (H\leq\mathrm{SL}_2(\mathbb Q)) with all Springer irreducibles, no finite quotients, perfectness, Zariski-density, and no nonidentity unipotents (NIU). The Wang one-unipotent arithmeticity bridge is already verified and is not at issue. Nothing below proves existence of a unipotent.

This note sharpens the modular lifting criterion in `springer-1979-agent-character-modular-lifting.md` and rules out a wider natural source of modular detecting representations.

## 1. Fixed finite obstruction to arbitrarily deep modular lifts

Fix a prime (p), degree (d\ge 1), and finite set (F\subset H). There exist a finitely generated stage (K_0\le H) containing (F) and an integer (N\ge1) such that the following holds:

> For every (K_0\le K\le H), every perfect field (k) of characteristic (p), and every homomorphism (K\to\mathrm{GL}_d(W_N(k))), its reduction in (mathrm{GL}_d(k)) kills (F).

In fact (W_N(k)) may be replaced by any commutative local ring of characteristic exactly (p^N) and residue characteristic (p).

Here (W_N(k)) is the truncated Witt ring. This is stronger than requiring a compatible Witt lift: even unrelated approximations at arbitrarily large finite depths (and varying residue fields) would contradict the Springer hypothesis.

### Finite algebraic certificate

Choose (h\in H) with (v_p(\operatorname{tr}h)<0), possible since all local projections are unbounded/dense. Enlarge (F\cup\{h\}) into a fixed finitely generated core (F_1\le H) containing finite commutator witnesses so that (F\subset F_1^{(d)}), where superscript denotes the derived series. Perfectness of (H) permits this by iterating finite commutator expressions. The finite-stage character contraction recalled in the modular-lifting note gives a finitely generated (K_0\supset F_1) such that the restriction of every degree-(d) complex representation of (K_0) to (F_1) has the character of a direct sum of standard symmetric powers of total dimension (d).

Let (P_j(X)\in\mathbb Q[X]) be the finite list of characteristic polynomials of (h) from these allowed sums. The polynomial from (d) trivial constituents is ((X-1)^d). Every other polynomial has at least one coefficient of negative (p)-valuation: an eigenvalue (lambda) of (h) has (v_p(\lambda)\ne0), since (\lambda\lambda^{-1}=1) and its trace is nonintegral, and each nonzero symmetric power contains one of (\lambda^r,\lambda^{-r}) of negative valuation. A monic (p)-integral polynomial cannot have such a root (extend (v_p) to an algebraic closure). In particular the all-trivial polynomial is not one of the nontrivial cases.

Use polynomial coordinates for the images of a fixed finite generating set of (K_0) and their inverses; inverse equations enforce invertibility, and the group relations give an ideal (I_\mathbb Z) in the integral polynomial ring. Let (C_i) denote the coefficient polynomials of the characteristic polynomial of the word representing (h). For each nontrivial allowed case (j), choose a coefficient (a_j/b_j) in lowest terms with (p\mid b_j), (p\nmid a_j), in position (i_j), and put
[
 P=\prod_{j\text{ nontrivial}}(b_j C_{i_j}-a_j)
\quad\in\mathbb Z[\text{matrix coordinates}].
]
(The empty product is one.) Thus on every integral matrix tuple, (P) is a unit in every local ring with residue characteristic (p).

For each (f\in F) and each matrix entry of (\rho(f)-I), write (E) for the corresponding integral polynomial in the generator coordinates (using inverse coordinates for inverse letters). Every complex (K_0)-representation satisfies (PE=0). Indeed, if its prescribed characteristic polynomial of (h) is from a nontrivial allowed constituent sum then (P=0). Otherwise the permitted semisimplification of its restriction to (F_1) is all trivial, hence the image of (F_1) is conjugate into the upper unitriangular group, of derived length at most (d), and kills (F\subset F_1^{(d)}). We use the usual character independence/Brauer–Nesbitt argument in characteristic zero on (F_1); the power traces determine the characteristic polynomial.

By Noetherianity we may use only finitely many integral relators and inverse equations to generate (I_\mathbb Q). The Nullstellensatz (and contraction of ideals through the flat extension (mathbb Q\to\mathbb C)) supplies an (m\ge1) and a nonzero integer (c) with
[
       c(PE)^m\in I_\mathbb Z.
]
Explicitly, express the power in the rational relation ideal and clear denominators of the finitely many coefficients occurring in that expression. Choose (N>v_p(c)) for every selected certificate (there are finitely many entries and elements of (F)). In a local ring of exact characteristic (p^N), a representation reducing to a nonidentity value of (f) has some (E) which is a unit; (P) is also a unit. The displayed identity would force (c=0), impossible because its (p)-valuation is (<N).

This gives a finite obstruction depth from a finite polynomial certificate, not necessarily an effective uniform function of (d,F,p) independent of the actual group. For a specified finite presentation/witness, that depth can in principle be computed using polynomial ideal membership. Geometrically, the open portion of the degree-(d) representation scheme on which (P) and (E) are invertible is annihilated by a power of (p) after localization at (p). Thus a detecting vertical component is not just nonliftable to characteristic zero: its mixed-characteristic thickness is bounded at a finite stage.

### An independent compactness proof (for Witt rings)

Suppose there were no such (K_0,N). Exhaust the countable group (H) by finitely generated (K_i), and choose representations into (W_{n_i}(k_i)), (n_i\to\infty), detecting a fixed (f\in F) and a fixed entry modulo (p) along a subsequence. In a nonprincipal ultraproduct of these rings, quotient by the ideal of elements divisible by (p^r) for every standard (r). A nonzero class has a finite valuation: the integer truncated valuations stabilize on an ultrafilter-large subset. Products add finite valuations (the lengths tend to infinity), hence the quotient is a domain of characteristic zero with a valuation extending (v_p). The persistent entry detection has valuation zero. Each group element is in the domain of the representations eventually, so all group relations hold in the quotient and yield an integral characteristic-zero representation of (H) detecting (f). The countable field generated by its matrix entries embeds abstractly in (mathbb C). By Springer uniqueness all nontrivial constituents are symmetric powers of the natural representation, whose (h)-eigenvalues have negative valuation for one weight. Since the matrix of (h) is integral, no such constituent occurs. All constituents are trivial, so the image is solvable unitriangular and perfectness gives a trivial image. Contradiction.

**Missing implication:** NIU does not yet supply any modular detecting representations with this much finite lifting depth. This proof makes that requirement finite, and avoids asking for unobstructedness or an actual infinite Witt lift; it is not an existence argument. In particular a characteristic-(p) representation into an infinite locally finite group does not yield a characteristic-zero representation automatically.

## 2. Bounded-degree modular congruence representations cannot supply detection

Fix (p,d). There is a finitely generated stage (K_1\le H) such that every degree-(d) representation over characteristic (p) of a larger finitely generated stage (K\le H), **factoring through congruence reductions on lattices invariant under (K) at any finite collection of primes**, is trivial.

We explicitly exclude claiming that all representations or all finite quotients are congruence ones.

Choose a fixed finitely generated Zariski-dense core (A\le H). Strong approximation for (mathrm{SL}_2) over (mathbb Q) (Matthews–Vaserstein–Weisfeiler, *Congruence Properties of Zariski-Dense Subgroups I*, Proc. LMS 48 (1984), 514–532; primary [PDF](https://weisfeiler.com/boris/papers/1984-plms.pdf)) gives a finite set of primes (S) outside which the closure of (A) in the product of the standard maximal compact groups is the full product. In detail the restricted-product closure contains an open compact product, and outside a finite enlarged (S) the projection equals the full (prod_{q\notin S}\mathrm{SL}_2(\mathbb Z_q)).

Enlarge (S) by (p) and all (q\le2d+1), and choose (K_1\supset A) containing an element with nonintegral trace at every prime in the enlarged (S). A later (K) cannot preserve a (q)-adic lattice at any such prime. At every available (q\notin S), any invariant lattice of (K) is homothetic to the standard lattice, because (overline A) contains (mathrm{SL}_2(\mathbb Z_q)) there. For example, a lattice invariant under that maximal compact and the elementary unipotents has equal coordinate ideals and is a scalar fractional-ideal multiple of the standard lattice. Equivalently the maximal compact fixes a unique vertex in the Bruhat–Tits tree. Thus (K\subset\mathrm{SL}_2(\mathbb Z_q)) at every prime used in the reductions. Since (A\subset K), the image of simultaneous reductions at a finite collection of those primes is the full product (prod_q\mathrm{SL}_2(\mathbb Z/q^{r_q}\mathbb Z)).

**Elementary cross-characteristic lower bound.** Let (q\ne p), and let (\tau:\mathrm{SL}_2(\mathbb Z/q^r\mathbb Z)\to\mathrm{GL}_d(\overline{\mathbb F}_p)). The matrix (U(1)) in the upper unipotent group has order (q^r), so its image is diagonalizable with eigenvalues (q)-power roots of unity. If its image is nontrivial, take an eigenvalue of maximal exact order (q^k>1). Conjugation by (mathrm{diag}(a,a^{-1})) for units (a) sends (U(1)) to (U(a^2)), so the eigenvalues contain the orbit of that primitive root under the square units modulo (q^k). For odd (q), this orbit has size
[
       |(\mathbb Z/q^k\mathbb Z)^{\times 2}|=q^{k-1}(q-1)/2\ge(q-1)/2.
]
Consequently if (q>2d+1) the image of (U(1)) is identity. It then kills every (U(t)) and, by conjugation, every lower elementary (L(t)). These generate (mathrm{SL}_2) over the local ring by elementary Gauss reduction. Thus each factor of every product available to (K) is killed by any degree-(d) characteristic-(p) representation.

This is an obstruction even to **modular** congruence representations, not only unitary or characteristic-zero congruence reps: a fixed bad characteristic (p) cannot be used as its own reduction prime, and all usable cross-characteristic primes eventually annihilate bounded-degree modules.

### Varying characteristic also cannot create an exotic bounded-dimensional limit by congruence reductions

If (p_i\to\infty) is allowed to vary, take (S) independent of (p_i) by excluding the fixed core's exceptional primes and (q\le2d+1) as above. For sufficiently large stages every available factor (q\ne p_i) is again killed. If (p_i) itself is an available integral prime, a degree-(d<p_i) representation of (mathrm{SL}_2(\mathbb Z/p_i^r\mathbb Z)) factors through (mathrm{SL}_2(\mathbb F_{p_i})): (U(1)) has unipotent image, and its (p_i)-th power is identity because its Jordan blocks have size at most (d). Thus (U(p_i)) and (L(p_i)) vanish. The principal congruence kernel is normally generated by them. To verify the latter, any element congruent to (I) admits Gauss decomposition (L(c/a)D(a)U(b/a)) with (a\equiv1\pmod{p_i}), (b,c\equiv0\pmod{p_i}). The diagonal identity
[
 D(a)=U(1)L(a-1)U(-1/a)L(-a(a-1))
]
kills its image as well, since the remaining upper parameters add to (1-1/a\in p_iR). Here (R=\mathbb Z/p_i^r\mathbb Z) and (D(a)=\mathrm{diag}(a,a^{-1})).

The simple defining-characteristic modules of (mathrm{SL}_2(\mathbb F_{p_i})) over (overline{\mathbb F}_{p_i}) are (mathrm{Sym}^r) for (0\le r<p_i), of dimension (r+1); see Steinberg, [*Representations of algebraic groups*, Nagoya Math. J. 22 (1963), 33–56](https://www.cambridge.org/core/journals/nagoya-mathematical-journal/article/representations-of-algebraic-groups/02AE5498AF62BCAB6B313C75016E6015), and explicit SL2 specialization in the primary paper [Nebe, orthogonal representations of SL2(q) in defining characteristic](https://link.springer.com/article/10.1007/s13366-024-00763-w). Thus only standard symmetric-power constituent dimensions (le d) occur. In an ultraproduct over distinct characteristics tending to infinity, choose an ultrafilter-frequent constituent dimension multiset (there are finitely many). On any fixed rational word of (H), its rational natural traces and the corresponding symmetric traces reduce compatibly eventually. Hence the ultraproduct has exactly the ordinary standard semisimple character, not an exotic degree-(d) irreducible. This statement does not exclude exotic modular reps **not** factoring through congruence reductions.

## 3. Exact form of any nontrivial rank-two locally finite modular image of H

Let (H) be perfect with no nontrivial finite quotient (as in Springer). Suppose (\rho:H\to\mathrm{GL}_2(\overline{\mathbb F}_p)) is nontrivial. Then after conjugacy its image is
[
                   \mathrm{SL}_2(k)
]
for an infinite subfield (k\subset\overline{\mathbb F}_p).

Proof. The determinant is trivial by perfectness, so work in (mathrm{SL}_2). The projective image (L\subset\mathrm{PGL}_2(\overline{\mathbb F}_p)) is locally finite (each finite set of entries lies in a finite field), perfect, and infinite: a finite projective image would give a finite quotient, after which a scalar image is abelian and perfectness forces triviality.

Use the finite subgroup classification of Dickson/Klein, in precise up-to-conjugacy form for (p)-irregular groups given by Faber, [*Finite p-irregular subgroups of PGL2(k)*, arXiv:1112.1999](https://arxiv.org/abs/1112.1999) / [published theorem](https://link.springer.com/content/pdf/10.1007/s44007-023-00051-4.pdf). Finite solvable subgroups in this classification have a uniformly bounded derived length (cyclic, dihedral, elementary-abelian-by-cyclic, (A_4,S_4), and small PSL/PGL groups). If all finite subgroups of (L) were solvable, local finiteness would make (L) solvable of that same bounded derived length, contrary to its nontrivial perfectness. Take a finite nonsolvable subgroup; arbitrarily large finite overgroups exist since (L) is infinite locally finite. At sufficiently large order, the nonsolvable possibilities are only conjugates of (mathrm{PSL}_2(\mathbb F_q)) or (mathrm{PGL}_2(\mathbb F_q)), (q\) a power of (p). Hence (L) contains a conjugate of (mathrm{PSL}_2(\mathbb F_{q_0})) of order (>60); conjugate once to make this standard, call it (F).

Every finite subgroup (J\supset F) of (L) is conjugate to (mathrm{PSL}_2(\mathbb F_q)) or (mathrm{PGL}_2(\mathbb F_q)) for a finite (q). If a Möbius map (b) conjugates it into the standard (q)-field group, it sends each of (infty,0,1) to a point rational over (mathbb F_q). Indeed these are unique fixed points of order-(p) elements of (F), and nonidentity order-(p) Möbius transformations in (mathrm{PGL}_2(\mathbb F_q)) have their unique fixed point over (mathbb F_q) (finite fields perfect). A Möbius map carrying (0,1,\infty) to three (mathbb F_q)-points is itself projectively defined over (mathbb F_q). Thus (J) was already the standard PSL or PGL group over that field. Moreover (mathbb F_{q_0}\subset\mathbb F_q), either by the same fixed-point argument or by noting its upper elementary parameters are in that field. The directed system of finite overgroups of (F) therefore yields a directed union (k) of finite fields: inclusion is preserved by enlarging groups, again by the upper elementary parameters for their PSL subgroups. In particular
[
 \mathrm{PSL}_2(k)\subset L\subset\mathrm{PGL}_2(k).
]
The quotient in the right-hand group by PSL is abelian (determinant square class); (L) is perfect, so (L=\mathrm{PSL}_2(k)). Since this is infinite, (k) is infinite.

Lift the conjugator to (mathrm{GL}_2(\overline{\mathbb F}_p)). The original determinant-one image lies in the inverse image of (mathrm{PSL}_2(k)), which is exactly (mathrm{SL}_2(k)) (each projective class has a determinant-one representative over (k), and any other differs by a scalar (z\) with (z^2=1)). Its projectivization is surjective. For odd (p), the projective image of (egin{pmatrix}0&-1\\1&0\end{pmatrix}) has order two, but either lift squares to (-I), so the original image contains (-I) and must be the full preimage. For (p=2) the center is already trivial. This proves the classification.

This shows exactly why absence of finite quotients does **not** automatically rule out modular representations: the remaining candidate image is an infinite locally finite defining-characteristic group over a genuinely infinite algebraic field. In particular any nontrivial modular rank-two representation must have infinite trace field (trace surjectivity onto (k) via companion matrices). If one could force its traces into a fixed finite field by finite-stage pinning uniformly across the whole group in characteristic (p), it would be trivial. Characteristic-zero pinning does not give such a uniform special-fiber statement: §1 instead supplies finite-depth obstructions at that same prime.

## Remaining exact targets

- A single fixed dimension (d) and fixed core element (f) with modular detection at *arbitrarily high* finite Witt truncation depth in late stages of an NIU rational subgroup with Springer uniqueness would suffice. No compatibility of lifts or (H^2=0) is required. But §2 shows this must be a genuinely noncongruence construction for fixed bad (p).
- A theorem ruling out an infinite locally finite rank-two quotient (mathrm{SL}_2(k)) of such an (H), or giving deep integral finite lifts of an appropriate modular detector, could connect modular theory to the NIU gap. There is no proof of either here.
- The proofs above apply in both finite-adelic branches and do not infer rigidity in characteristic (p) from rigidity in characteristic zero without an actual lift or a finite algebraic certificate.


## 4. Finite-depth obstruction even for trace laws rather than matrix lifts

There is a further strengthening of §1 for **trace detection**. Fix \(p,d,F\) as there. A degree-\(d\) trace-law function on a group \(K\) with values in a commutative ring \(R\) means a function \(T:K\to R\) satisfying \(T(1)=d\), \(T(xy)=T(yx)\), and the fundamental alternating trace identity
\[
 \sum_{\sigma\in S_{d+1}}\mathrm{sgn}(\sigma)
 \prod_{\text{cycles }(i_1,\ldots,i_r)\text{ of }\sigma}
 T(g_{i_1}\cdots g_{i_r})=0
\]
for all \(g_1,\ldots,g_{d+1}\in K\). We require only these polynomial identities, even in small characteristic where a trace law need not be realized by a matrix representation. Over an algebraically closed characteristic-zero field, Taylor's pseudocharacter theorem gives the trace of a unique semisimple \(d\)-dimensional representation; see the definition and theorem in Chenevier's primary [*The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*, arXiv:0809.0415](https://arxiv.org/abs/0809.0415). The trace law extends linearly to the group algebra; the identity is multilinear, so the theorem applies to arbitrary abstract groups.

**Theorem.** Some finitely generated \(K_0\le H\) containing \(F\) and \(N\ge1\) have the property that, for every \(K_0\le K\le H\), every commutative local ring \(R\) of exact characteristic \(p^N\) and residue characteristic \(p\), and every degree-\(d\) trace-law function \(T:K\to R\), one has \(T(f)=d\) in the residue field for all \(f\in F\).

Proof. Choose \(h\in H\) with \(v_p(\operatorname{tr}h)<0\). Its eigenvalues \(\lambda,\lambda^{-1}\) in a quadratic extension have valuations \(-b,b\), respectively, with \(b>0\), and choose an integer \(L\) so that \(Lb>\log_p d\). For any nontrivial characteristic-zero constituent sum of symmetric powers of total degree \(d\), let \(r\ge1\) be the maximal symmetric-power exponent and \(m_r\in\{1,\ldots,d\}\) its multiplicity. The trace of \(h^L\) is an integral Laurent polynomial in \(\lambda^L\). Its term \(m_r\lambda^{rL}\) has strictly smaller valuation than every other term: its valuation is \(v_p(m_r)-rbL\), whereas every other term has valuation at least \(-(r-1)bL\). Its valuation is negative. These traces are rational because they are polynomials in \(\operatorname{tr}(h^L)\). There are finitely many possible nontrivial constituent sums.

Write their trace values on \(h^L\) as \(a_j/b_j\) in lowest terms, \(p\mid b_j\) and \(p\nmid a_j\). In the universal integer polynomial algebra with variables \(T_g\) for all \(g\in H\), form
\[
        P=\prod_j(b_j T_{h^L}-a_j),\qquad E_f=T_f-d.
\]
Let \(I_{\mathbb Z}\) be the ideal generated by the trace-law relations above (integer polynomial relations). Every complex solution has \(P E_f=0\): in the nontrivial semisimple character cases \(P=0\), while in the all-trivial case \(E_f=0\). The first implication uses precisely full Springer uniqueness and the natural symmetric-power list, not merely the absence of finite quotients.

The rational algebra \(\mathbb Q[T_g:g\in H]/I_{\mathbb Q}\) is countable. If \(PE_f\) were not nilpotent in it, its localization at that element would be nonzero and have a maximal ideal. The residue field is a countable field of characteristic zero and embeds in \(\mathbb C\). This would give a complex trace-law solution with \(PE_f\ne0\), a contradiction. Thus some power \((PE_f)^{e_f}\in I_{\mathbb Q}\), with a finite witness as a polynomial linear combination of trace-law relations. Clear their coefficient denominators to find \(c_f\in\mathbb Z\setminus\{0\}\) with
\[
          c_f(PE_f)^{e_f}\in I_{\mathbb Z}.
\]
Only finitely many group elements occur in the witnesses for all \(f\in F\), so choose \(K_0\) to contain those elements and all tuple arguments of those trace laws. Choose \(N>\max_f v_p(c_f)\). Every trace-law solution on \(K\) satisfies the finite certificate (all products therein are in \(K_0\)). On evaluation in \(R\), \(P\) is a unit (each factor is congruent to \(-a_j\) in the residue field). If \(E_f\) were nonzero in the residue field, it too would be a unit. The certificate would make \(c_f=0\), impossible in exact characteristic \(p^N\). This proves the theorem.

This argument is entirely finite at the end, even though the original trace algebra is infinitely generated. It requires no matrix-lifting theorem, no characteristic-\(p\) realization of pseudocharacters, and no cohomological vanishing. It is valid for traces of actual representations, but detects only a residue **trace** different from \(d\), not an arbitrary nonidentity unipotent matrix having trace \(d\).

Thus the original modular sufficient condition can be weakened: **arbitrarily high finite depth trace laws** on stages in fixed \(d,p\), detecting a fixed core element by trace modulo the maximal ideal, contradict the hypothesis even if they are not compatible and never arise from matrices. The existence of such deep trace laws for NIU groups is still wholly unproved. It is not valid to conclude trace-law liftability merely from residual semisimplicity or from the existence of a locally finite modular quotient.


## 5. Infinite locally finite modular quotients must ignore every joint-dense finite-place topology

Continue with a nontrivial rank-two modular representation of \(H\), and pass projectively to the surjection
\[
                 \pi:H\twoheadrightarrow L=\mathrm{PSL}_2(k)
\]
with \(k\) an infinite algebraic subfield of \(\overline{\mathbb F}_p\), as proved in §3.

First, every **infinite commensurated subgroup** \(B\le L\) equals \(L\). The identity component of the Zariski closure of \(B\) over \(\overline{\mathbb F}_p\) is normalized by \(L\), since finite-index subgroups have the same connected Zariski closure. It is positive dimensional (the subgroup is infinite), hence by Zariski-density of \(L\) and simplicity of projective SL2 it is the entire algebraic group. Thus \(B\) is Zariski-dense. The Dickson argument of §3 now applies without requiring \(B\) perfect: if all its finite subgroups were solvable, uniform derived length from Dickson's list would make \(B\) solvable, contrary to density. Starting with a large standard finite PSL2 contained in \(B\) after conjugation, the directed finite overgroups give
\[
       \mathrm{PSL}_2(k_0)\le B\le\mathrm{PGL}_2(k_0)
\]
up to that conjugation, for an infinite algebraic field \(k_0\) (viewed in \(\overline{\mathbb F}_p\); the conjugated group on the left is contained in the original \(L\)). Its derived subgroup is the conjugated \(\mathrm{PSL}_2(k_0)\): it is perfect and the PGL/PSL determinant-class quotient is abelian. This derived subgroup has index at most two in \(B\). Indeed \(k_0^\times/(k_0^\times)^2\) is a directed limit of finite-field square-class groups of cardinal at most two. Thus the derived subgroup \(B'\) is commensurated by \(L\), and is infinite simple. Infinite simple groups have no proper finite-index subgroups, so its commensurator in \(L\) is its normalizer: finite-index intersections with conjugates equal both groups. Hence \(B'\) is normal in simple \(L\), giving \(B'=L\) and \(B=L\).

Now fix a rational prime \(q\), unrelated to the modular characteristic \(p\). Let \(A=H\cap K_q\) where \(K_q\) is a maximal compact vertex stabilizer in \(\mathrm{SL}_2(\mathbb Q_q)\). It is commensurated in \(H\), so \(\pi(A)\) is commensurated in \(L\). If \(\pi(A)\) were finite, the image of the adjacent vertex stabilizer would also be finite since their common edge stabilizer has finite index on both sides. Density of \(H\) in the local group gives the usual single-edge quotient of its type-preserving tree action and the Bass–Serre amalgam; the two vertex stabilizers generate \(H\). Thus two finite subgroups would generate the infinite locally finite group \(L\), impossible. Consequently \(\pi(A)\) is infinite and therefore equals \(L\). Every finite-index subgroup of \(A\) also maps onto \(L\), since its image has finite index in \(L\), which has no proper finite-index subgroups. In particular every \(q\)-adic compact-open neighborhood intersected with \(H\) maps onto \(L\): intersect it with \(A\) to find finite index in \(A\).

The same proof works for a finite set \(S\) of primes with **joint-dense projection** of \(H\) into \(\prod_{q\in S}\mathrm{SL}_2(\mathbb Q_q)\). Let \(A\) be the stabilizer in \(H\) of a product of chosen base vertices. It is commensurated, and there are finitely many canonical vertex stabilizers \(A_\varepsilon\) (one for each type tuple in a fixed product cube), all commensurable with \(A\). They generate \(H\): if the group they generate sends the canonical vertex of type \(\varepsilon\) to a vertex \(v\), then any coordinate-neighbor \(w\) of \(v\) is reachable from the canonical vertex of its type using that conjugator and the canonical vertex stabilizer's transitivity on coordinate-neighbors. This local transitivity follows from joint density and openness of vertex and edge stabilizers. Connectedness of the product's one-skeleton proves every vertex of each type is reached; applying this to the image of the base vertex under any \(h\in H\) proves generation, because the remaining difference lies in \(A\). If \(\pi(A)\) were finite, all \(\pi(A_\varepsilon)\) would also be finite, and \(L\) would again be finitely generated locally finite, hence finite. Thus \(\pi(A)=L\). Intersecting with arbitrary compact-open boxes gives surjectivity from every such intersection.

**Conclusion:** \(\ker\pi\) is dense in the induced topology of every joint-dense finite local subproduct. For any \(h\in H\) and basic neighborhood \(U\) of identity choose \(a\in H\cap U\) with \(\pi(a)=\pi(h)^{-1}\); then \(ha\in\ker\pi\) lies in \(hU\). In particular every nontrivial rank-two modular quotient is necessarily maximally discontinuous in every single finite-place topology. This statement does not assert full finite-adelic joint density or cofinal density for restricted-product topologies.

This gives an additional precise limitation: one cannot obtain the desired modular representations from continuous local quotients, or even maps having finite images on a local maximal compact intersection. It does not preclude discontinuous infinite locally finite quotients, nor does it supply the finite-depth trace laws in §4.
