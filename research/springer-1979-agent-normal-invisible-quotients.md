# Invisible normal quotients, projective lifting, and integral quotient reductions

**Scope:** Let \(H\le\mathrm{SL}_2(\mathbb Q)\) be the faithful rational Zariski-dense image under the full Springer uniqueness hypothesis. Thus the only finite-dimensional irreducibles are \(\rho_r=\mathrm{Sym}^r\) for \(r\ge0\), \(H\) is perfect and has no nontrivial finite quotient. Let \(N\triangleleft H\) be noncentral, and \(Q=H/N\). This note investigates what full uniqueness really gives concerning normal generation, quotient representations and rigidity of \(N\). It does not establish that \(N=H\) or NIU.

## 1. All projective representations of \(H\) lift uniquely

**Proposition.** Every abstract homomorphism \(\eta:H\to\mathrm{PGL}_d(\mathbb C)\) lifts uniquely to \(\widehat\eta:H\to\mathrm{SL}_d(\mathbb C)\).

**Proof.** Let \(G=\overline{\eta(H)}^{Zar}\), connected because the algebraic component group quotient is finite and \(H\) has no finite quotient. Its algebraic abelianization is trivial by perfection and density. Let \(U=R_u(G)\) and choose an algebraic Levi subgroup \(L\), so \(G=U\rtimes L\), with \(L\) connected semisimple.

The projection of \(\eta\) to \(L\) has Zariski-dense image. Compose with a faithful algebraic representation \(L\hookrightarrow\mathrm{GL}_n\). This is completely reducible as an algebraic representation of \(L\), and irreducibility of its constituents is preserved upon restricting to the dense image of \(H\). All those constituents are the prescribed \(\mathrm{Sym}^r\). Consequently the composed representation extends algebraically to \(\mathrm{SL}_2(\mathbb C)\) (take a direct sum of symmetric powers with an overall change of basis). Because it maps the dense subgroup \(H\) into the closed algebraic subgroup \(L\), it defines a surjective algebraic homomorphism \(\lambda:\mathrm{SL}_2(\mathbb C)\to L\). Surjectivity uses the fact that images of algebraic group homomorphisms are closed. If \(L=1\), then \(\eta(H)\) is solvable, hence trivial by perfection, and the statement is immediate. Otherwise \(L\) is an algebraic central quotient of \(\mathrm{SL}_2\).

Write \(\eta(h)=u(h)\lambda(h)\); since \(H\) is literally a subgroup of \(\mathrm{SL}_2(\mathbb C)\), it has an exact lift to \(\widetilde G=U\rtimes_\lambda\mathrm{SL}_2(\mathbb C)\) by \(h\mapsto(u(h),h)\). This is a homomorphism by the cocycle identity for the unipotent coordinate of a hom into a semidirect product.

The algebraic group \(\widetilde G\) has no nontrivial connected central isogeny onto it. Indeed for any such isogeny, its source's unipotent radical maps isomorphically to \(U\) (finite central kernel intersects a characteristic-zero unipotent group trivially); the induced central isogeny of reductive quotients onto the simply connected \(\mathrm{SL}_2\) is an isomorphism, too. Hence the original central isogeny is an isomorphism. Pull back \(\mathrm{SL}_d\to\mathrm{PGL}_d\) along \(\widetilde G\to G\to\mathrm{PGL}_d\). The identity component of the pullback maps onto \(\widetilde G\) by a connected central isogeny, so is isomorphic to it. This gives an algebraic lift \(\widetilde G\to\mathrm{SL}_d\), and composing gives the desired group homomorphism from \(H\). Any two lifts differ pointwise by a scalar character of \(H\), necessarily trivial by perfection. \(\square\)

**Consequence (central extensions).** If \(E\) is perfect and \(E\twoheadrightarrow H\) is a central extension, every finite-dimensional complex irreducible of \(E\) factors through \(H\). Indeed its projectivization descends to \(H\) by Schur's lemma on the central kernel. The proposition lifts it to a linear representation of \(H\). The original representation differs from its pullback by a scalar character on \(E\), trivial by perfection. Hence every perfect central extension has exactly the same irreducible counts as \(H\). This illustrates the invisibility of central extensions to the hypothesis (without asserting faithfulness of a degree-two representation of \(E\)).

## 2. Exact finite-orbit irreducible spectrum of every noncentral normal subgroup

The normal subgroup \(N\) is Zariski dense in \(\mathrm{SL}_2\): its Zariski closure is normal in the closure of \(H\), and a proper normal algebraic subgroup of \(\mathrm{SL}_2\) is central.

**Proposition.** For every \(d\ge1\), the complex irreducibles of \(N\) of dimension \(d\) with finite conjugation orbit under \(H\) are precisely
\[
 \theta\cdot \rho_{d-1}|_N,\qquad
 \theta\in\operatorname{Hom}(N/[H,N],\mathbb C^\times).
\]
Distinct \(\theta\)'s give inequivalent representations.

**Proof.** A finite orbit is fixed pointwise because the corresponding finite permutation action of \(H\) is trivial. For an invariant irreducible \(\sigma:N\to\mathrm{GL}_d(\mathbb C)\), Schur's lemma makes each intertwiner implementing conjugation by \(h\) unique up to nonzero scalar. Their projective classes define a homomorphism \(\eta:H\to\mathrm{PGL}_d(\mathbb C)\) restricting on \(N\) to the projectivization of \(\sigma\). By §1, lift it to \(\widehat\eta:H\to\mathrm{SL}_d(\mathbb C)\). Its restriction to \(N\) differs from \(\sigma\) by a scalar character \(\theta\) of \(N\); in particular restriction is irreducible, and so is \(\widehat\eta\). Thus \(\widehat\eta\simeq\rho_{d-1}\) by the Springer hypothesis. The scalar character is \(H\)-invariant by the intertwining relation, so it factors through \(N/[H,N]\).

Conversely, each such twist is irreducible since \(N\) is Zariski dense, and is invariant by construction. If two twists are equivalent, their intertwiner projectively centralizes the \(\rho_{d-1}\)-image of \(N\), hence that of all \(\mathrm{SL}_2(\mathbb C)\) by density. The scalar commutation factor on this algebraic group is an algebraic character and must be trivial (the group is perfect); the intertwiner is then scalar by Schur's lemma, and the twists are identical. The degree-one case is immediate. \(\square\)

Several conditional consequences follow.

- If \(N=[H,N]\), its finite-orbit irreducibles are exactly the symmetric powers.
- If \(N\) is representation-rigid (finitely many irreducibles of each dimension), every conjugation orbit is finite. Its degree-one character group is then finite and invariant under \(H\); abelian characters separate points of an abelian group because \(\mathbb C^\times\) is a divisible injective cogenerator. Thus \(N_{\rm ab}\) is finite and \([H,N]=[N,N]\). Explicitly, finiteness of the character group bounds each character's order and the abelianization embeds in a finite product of finite character images. Our proposition gives exactly \(|N_{\rm ab}|\) irreducibles in each positive dimension. If such \(N\) is also perfect, it has the full Springer uniqueness property itself.
- Every \(H\)-invariant finite-image irreducible of \(N\) is one-dimensional: a nontrivial symmetric power on a Zariski-dense subgroup has infinite projective image, unchanged by twisting. More directly, if \(M\triangleleft N\) is finite index and has finite orbit under \(H\), then \(M\triangleleft H\) and the action on \(N/M\) through the finite group of automorphisms is trivial, so \(N/M\) is a central abelian quotient of \(H/M\). No conclusion that arbitrary finite quotients of \(N\) have finite orbit is available.
- The obstruction to untwisted extension is controlled by the Schur multiplier of \(Q\). Indeed \(H/[H,N]\) is a perfect central extension of the perfect group \(Q\), with central kernel \(N/[H,N]\). It is a quotient of the universal central extension of \(Q\): the image of the universal central extension together with the central kernel generates the extension, and perfection makes that image everything. Thus \(N/[H,N]\) is a quotient of \(H_2(Q,\mathbb Z)\). In particular if \(Q\) is centrally closed (\(H_2(Q,\mathbb Z)=0\)), then \(N=[H,N]\). This recovers, by a general argument, the earlier centrally closed modular-quotient restriction. General invisible quotients need not have trivial Schur multiplier.

The proposition does not establish that \(N\) is representation-rigid or that the indicated coinvariant abelian group is zero.

## 3. Every finite-dimensional algebraic image of \(N\) is as large as that of \(H\)

Every finite-dimensional irreducible complex representation of \(Q\) is trivial: otherwise its pullback is a nontrivial symmetric power of the standard representation and has kernel contained in the center, contradicting noncentrality of \(N\). Since \(Q\) is perfect, in fact every finite-dimensional complex representation is trivial: if all its irreducible factors are trivial, its image is conjugate into an upper triangular unipotent (hence solvable) group.

**Proposition.** For every finite-dimensional complex representation \(\rho\) of \(H\), including nonsemisimple ones,
\[
 \overline{\rho(N)}^{Zar}=\overline{\rho(H)}^{Zar}.
\]
Proof: the left closure \(T\) is closed normal in the right closure \(G\) by density and normality. The algebraic quotient \(G/T\) is an affine algebraic group and hence has a faithful finite-dimensional algebraic representation. Composing \(H\to G/T\) yields a dense representation of \(Q\), which must be trivial by the preceding assertion. Thus \(T=G\). \(\square\)

Consequently restriction from finite-dimensional representations of \(H\) to those of \(N\) is fully faithful and preserves and reflects invariant subspaces, irreducibility and semisimplicity. Intertwining conditions are algebraic equations on the images (use closure of the direct-sum image for a pair of representations), so equations true on \(N\) extend to \(H\). In proalgebraic language the completion map induced by \(N\hookrightarrow H\) is surjective in the sense of algebraic quotient maps. It need not be injective: \(N\) may have irreducibles with infinite \(H\)-orbit, among others.

A cohomological conditional consequence: for a finite-dimensional \(H\)-module \(V\), the natural action of \(H\) on \(H^j(N,V)\) factors through \(Q\), since the inner action of \(N\) on group cohomology with its coefficient action is trivial. Whenever that space is finite-dimensional, the \(Q\)-action is trivial. For a nontrivial symmetric power \(V\), \(V^N=0\) by density and irreducibility; the Hochschild–Serre five-term sequence then gives
\[
 H^1(H,V)\ \cong\ H^1(N,V)^Q.
\]
In particular finite-dimensional \(H^1(N,V)\) would imply all its classes extend to \(H\). No such finite-dimensionality is assumed or proved here.

## 4. Concrete rational NIU countermodel to residual finite-dimensionality passing to quotients

The preceding density-under-all-representations property does not force a normal subgroup to equal its ambient group, even for a torsion-free faithful rational NIU ambient group with residually finite-dimensional group ring.

Take a rational Schottky free group \(F\le\mathrm{SL}_2(\mathbb Q)\) on four generators (rational conjugates of large powers of a diagonal split hyperbolic element with disjoint real ping-pong intervals). It is torsion-free, Zariski dense, and all nonidentity elements are real hyperbolic, hence NIU. It surjects onto the Higman group
\[
 Q_0=\langle a,b,c,d\mid
 b^{-1}ab=a^2,\ c^{-1}bc=b^2,\ d^{-1}cd=c^2,\ a^{-1}da=d^2\rangle.
\]

For completeness, \(Q_0\) is infinite and has no nontrivial finite quotient. For infinitude, write it as the amalgam of \(\langle a,b,c\mid b^{-1}ab=a^2,c^{-1}bc=b^2\rangle\) and \(\langle c,d,a\mid d^{-1}cd=c^2,a^{-1}da=d^2\rangle\) along the free group on \(a,c\). Each factor is itself an amalgam of two Baumslag–Solitar groups \(BS(1,2)\) along the shared cyclic generator. The subgroup generated by the two outer generators is free by the amalgam normal form (nonzero powers of each outer generator are outside the amalgamated cyclic subgroup, as seen in \(BS(1,2)\cong\mathbb Z[1/2]\rtimes\mathbb Z\)). Thus the final amalgam embeds its infinite factors. To rule out a nontrivial finite quotient, choose the smallest prime \(p\) dividing the order of any nontrivial generator image. Those orders are odd because each image is conjugate to its square. If \(p\) divides the order of one generator, the multiplicative order of \(2\bmod p\) divides the order of the next generator (conjugation acts on the cyclic group by squaring), and divides \(p-1\). It exceeds 1, so one of its prime divisors is smaller than \(p\), a contradiction. Finally \(Q_0\) has no nontrivial finite-dimensional complex representation: a finitely generated linear image in characteristic zero is residually finite by Malcev's theorem, which would give a nontrivial finite quotient.

Let \(N_0=\ker(F\to Q_0)\). It is noncentral normal and Zariski dense. The group algebra \(\mathbb C[F]\) is residually finite-dimensional, already by the symmetric powers of its faithful rational inclusion (polynomial matrix coefficients separate any finitely many distinct matrices). But the quotient algebra \(\mathbb C[Q_0]\) has only the augmentation as a nonzero simple finite-dimensional representation, and the intersection of annihilators of these representations is its nonzero augmentation ideal. Thus residual finite-dimensionality does not pass to this group-algebra quotient.

Exactly as in §3, every finite-dimensional representation of \(F\) has the same algebraic image closure on \(N_0\) as on \(F\), because \(Q_0\) is invisible. So even full simultaneous representation-Zariski density (not merely density in the standard rational image) can coexist with an infinite invisible quotient of a faithful rational torsion-free NIU group. **Limitation:** \(F\) has many finite quotients and irreducibles; this countermodel does not meet the full Springer uniqueness hypothesis or rule out a more special theorem using it.

## 5. Local density and reduction to an integral quotient with commensuration invariance

For the original \(H,N\), \(N\) is dense in every local factor where \(H\) is dense. Indeed its topological closure is normal in the corresponding full local group by density of \(H\) and normality. It contains a noncentral matrix and is therefore all of the local \(\mathrm{SL}_2\) by simplicity modulo center and perfection. In particular \(N\) is not finitely generated: a finitely generated rational linear subgroup is integral outside finitely many primes, contrary to density at every prime. Every finite-index subgroup of \(N\) is likewise locally dense, because its closure has finite index in those full local groups, which have no nontrivial finite quotients.

Suppose additionally \(A=H\cap\mathrm{SL}_2(\mathbb Z)\) is infinite. It is commensurated by \(H\), by the rational-denominator argument. The connected component of its Zariski closure is normalized by \(H\) (finite-index subgroups have the same connected component), positive dimensional, and hence all of \(\mathrm{SL}_2\). Thus \(A\) is Zariski dense.

Set \(M=N\cap A\). This is noncentral normal in \(A\): choose noncentral \(n\in N\), and choose \(a\) in the finite-index dense subgroup \(A\cap n^{-1}An\). Then \([n,a]\in N\cap A\). Not all such commutators can be central, since otherwise \(n\) would centralize the Zariski-dense projective image of that subgroup. Hence \(M\) is Zariski dense.

Strong approximation for a finitely generated Zariski-dense subgroup of \(M\le\mathrm{SL}_2(\mathbb Z)\) gives an open closure of that subgroup in \(\prod_p\mathrm{SL}_2(\mathbb Z_p)\). (Such a finitely generated core exists; e.g. pick a hyperbolic element and another element outside the proper algebraic groups preserving its eigenline set.) Reference: Matthews–Vaserstein–Weisfeiler, [Congruence properties of Zariski dense subgroups I](https://weisfeiler.com/boris/papers/1984-plms.pdf). Therefore the closure \(C\) of \(N\) in the finite-adelic group contains an open compact subgroup. For each \(p\), \(C\cap\mathrm{SL}_2(\mathbb Q_p)\) is open in that factor and is normalized by the dense local projection of \(N\), hence is the entire factor. Finite products of the local factors are dense in the restricted product, so \(N\) is finite-adelically dense.

For any \(h\in H\), choose \(n\in N\cap h\prod_p\mathrm{SL}_2(\mathbb Z_p)\). Then \(n^{-1}h\) has integral rational entries at every prime, hence belongs to \(A\). We obtain the exact group-theoretic reduction
\[
 H=N A,\qquad Q=H/N\cong A/M.
\]

In particular:
- every finite-index subgroup of \(A\) maps onto \(Q\), since its image has finite index and \(Q\) has no finite quotient;
- for each \(n\in N\), conjugation defines a virtual automorphism of \(A\) on the finite-index intersection \(A\cap n^{-1}An\), and induces the identity on \(Q\) there;
- \(M\) is normal in the integral virtually free group \(A\) and congruence-dense (indeed finite-adelically dense in the integral compact group by intersecting the dense \(N\) with that open compact).

This describes the residual invisible-quotient issue quite concretely when \(A\) is infinite. But congruence density of a normal kernel of a free group can coexist with a nontrivial no-finite-quotient image, and the partial-commensuration invariance is the new condition that would have to be exploited. I found no theorem forcing \(M=A\) from this combination for infinitely generated integral subgroups.

**Status:** all-degree uniqueness gives exact projective lifting, exact finite-orbit irreducibles of every noncentral normal subgroup, full representation-Zariski density, and (when the integral intersection is infinite) reduction to a congruence-dense integral normal kernel with a strong commensuration invariance. These are structural consequences, not proof that every noncentral normal subgroup equals \(H\). The rational Schottky/Higman example shows why residual finite-dimensionality alone cannot exclude invisible quotients.
