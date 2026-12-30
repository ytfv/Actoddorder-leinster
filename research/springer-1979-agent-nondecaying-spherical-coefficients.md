# Nondecaying positive-definite spherical coefficients

**Status:** exact new constraints on spherical/Hecke methods; not a proof of NIU impossibility. Continue with full-Comm primitive G=SL₂(Q), H≤M=N_G(H) maximal NIU, X=G/M, o=M, original Λ≤H ZD and commensurated by all G. H is dense in every finite joint local projection. Λ has finite orbits on X, and H has precisely one finite orbit {o}. Previous work excludes finite-dimensional global Hecke subspaces in c₀(X) and ℓ²(X).

Let π be a unitary representation of G with cyclic unit vector v fixed by M, and \(\varphi(g)=\langle\pi(g)v,v\rangle\) its positive-definite M-bi-invariant coefficient on X. Every positive-definite M-bi-invariant function normalized to 1 has such a cyclic GNS model. Depending on the application, remove the invariant-vector component of v if necessary.

## 1. Hecke rank and the tensor-square obstruction

Let \(v_g=\pi(g)v\). The Λ-orbit of v_g is finite: Λ∩gMg⁻¹ fixes it and has finite index in Λ. Write \(P_\Lambda^\pi\) for orthogonal projection to Λ-invariants. On these finite-orbit vectors it is their ordinary average.

Coefficient functions \(f_w(gM)=\langle v_g,w\rangle\) give an injective (possibly conjugate-linear) map from the cyclic Hilbert space to functions on X. Hecke averaging translates of φ corresponds under this map to the finite-orbit averages \(P_\Lambda^\pi v_g\) (the adjoint/inverse convention changes only the indexing of g). Their span is dense in the Λ-invariant space, by cyclicity and continuity of the projection. Thus finite-dimensional global Hecke span of φ is equivalent to finite dimension of this Λ-fixed space.

**Theorem.** If the positive-definite coefficient \(|\varphi|^2\) has finite-dimensional global Hecke span, then π is finite dimensional. In particular for G=SL₂(Q), φ is identically 1.

Proof. On the Hilbert space of Hilbert–Schmidt operators on the π-space, G acts unitarily by conjugation. Let Q_g be the rank-one orthogonal projector onto v_g (unit). The coefficient of the cyclic Q_o-subrepresentation is \(\operatorname{tr}(Q_gQ_o)=|\varphi(g)|^2\). Each Q_g has finite Λ-orbit, and
\[
R_g=P_\Lambda^{HS}Q_g
\]
is its positive finite-rank average. By the above injective cyclic coefficient map, the assumed finite Hecke span means the linear span of all R_g is finite dimensional. Choose a finite basis R_{g_1},…,R_{g_s} from this family. Every R_g has range in the finite-dimensional space E formed by the sum of their ranges. But the range of R_g is the span of its finitely many Λ-translated vectors v_g, since a sum of positive rank-one projectors has kernel equal to their common kernel. In particular v_g∈E for all g. Cyclicity gives the whole π-space equal to E.

Finally every finite-dimensional complex representation of SL₂(Q) is algebraic (the rational root logarithm argument in the earlier torsion-parity note); no nontrivial such representation is unitary. For example a diagonal rational torus has an eigenvalue of modulus different from 1 in every nontrivial symmetric power. Hence a finite-dimensional unitary π is trivial, and cyclic v yields φ=1. QED.

Consequences:

* Any nontrivial positive-definite spherical coefficient of finite Hecke rank has **infinite Hecke rank of its pointwise modulus square**.
* No pointwise-product-closed, conjugation-closed family of finite-Hecke-rank functions can contain a nontrivial normalized positive-definite spherical coefficient.
* Finite Hecke rank is not a finite-group-representation condition; it cannot generally be passed to tensor products. The projector argument shows precisely what extra multiplicative closure would be sufficient.

This theorem does not require primitivity or the singleton H-orbit; it uses finite Λ-orbits and positivity of the tensor-square projectors.

## 2. No bounded-degree Λ-type compression

**Proposition.** In any nontrivial cyclic unitary π as above, the finite Λ-orbit modules
\[
E_g=\operatorname{span}_\mathbb C\{\pi(\lambda)v_g:\lambda\in\Lambda\}
\]
have irreducible constituents of unbounded dimension.

Each E_g is a finite-image Λ-module because Λ permutes the finite orbit of v_g. Suppose all irreducible constituent degrees were at most D. Jordan's theorem gives J(D) such that a finite subgroup of GL_d(C), d≤D, has an abelian normal subgroup of index at most J(D) (e.g. [Collins, Bounds for finite primitive complex linear groups](https://doi.org/10.1016/j.jalgebra.2005.11.042), introduction). Take N=J(D)!. On each such constituent, every λ^N lies in the abelian normal subgroup of its image. Thus [λ^N,μ^N] acts trivially on every E_g, for all λ,μ∈Λ. By cyclicity these commutators lie in kerπ. A nontrivial representation of SL₂(Q) has central kernel, by simplicity of PSL₂(Q) and perfectness of SL₂(Q).

Choose infinite-order λ,μ∈Λ with different maximal tori (available since Λ is ZD and contains infinite-order elements, in particular the infinite integral branch). Their powers remain noncentral semisimple, with nonzero trace. If their commutator were central, then conjugation by λ^N sends μ^N to ±μ^N; the minus sign is impossible by nonzero trace. The plus sign would make them commute and have the same torus, contrary to choice. Contradiction.

In particular Λ-orbit dimensions and finite Λ-orbit sizes are unbounded. This goes beyond the elementary unbounded orbit-size observation and excludes uniformly bounded-degree finite-image type extraction even inside a hypothetical finite-Hecke-rank unitary representation. It does not contradict finite dimension of the Λ-*trivial* type.

## 3. Quantitative discontinuity on every root and finite local topology

Fix any one rational root subgroup U≅(Q,+), and any nonempty finite collection of places S (real and/or p-adic), with the induced joint topology on Q and G. Define the displacement
\[
d_v(g)=\|\pi(g)v-v\|.
\]
It is subadditive under multiplication by unitarity. Let δ be the limsup of d_v(u(t)) as rational t→0 in the joint S-topology.

Since H is ZD, choose h∈H moving the rational eigenline of U. The distinct root subgroup hUh⁻¹ has the same displacement limsup δ in its conjugate rational root parameter, since h fixes v. By conjugating the matrix coordinates by a fixed rational invertible matrix (and rescaling root parameters by nonzero constants), the two roots become the standard upper and lower root groups E,F. This coordinate argument does **not** require the conjugating matrix to fix v or even belong to SL₂(Q).

For rational matrices g=[[a,b],[c,d]] tending to I jointly locally, choose rational x,y with xy=a−1 and x,y jointly tending to 0. Existence follows from weak approximation: when a−1≠0 choose a nonzero rational x with real magnitude comparable to \(\sqrt{|a-1|}\) if the real place is present, and with valuation \(\lfloor v_p(a-1)/2\rfloor\) at each included finite place, then y=(a−1)/x. If a=1 take x=y=0. Direct Gaussian multiplication gives
\[
g=F((c-y)/a)\,E(x)\,F(y)\,E((b-x)/a).
\]
Indeed \(D(1+xy)=F(-y/(1+xy)) E(x)F(y)E(-x/(1+xy))\), and combine with \(g=F(c/a)D(a)E(b/a)\). All four root parameters tend to zero. Consequently
\[
\limsup_{g\to I} d_v(g)\le4\delta.
\]
For any fixed k∈G, joint local density of H provides \(h_n^{-1}k\to I\) with h_n∈H, and \(d_v(k)=d_v(h_n^{-1}k)\) since H fixes v. Hence d_v(k)≤4δ for all k.

If π has no nonzero G-invariant vector, the closed convex hull of the orbit of the unit vector v contains 0 (its unique minimal-norm point is invariant). If \(\sup_k d_v(k)<\sqrt2\), all orbit vectors have uniformly positive real inner product with v and this convex hull excludes 0. Thus
\[
\delta\ge \sqrt2/4,\qquad
\liminf_{t\to0}\operatorname{Re}\varphi(u(t))\le 15/16.
\]
If v has invariant component v₀, apply the argument on its orthogonal complement, giving δ≥√2‖v−v₀‖/4 and the bound \(1-\|v-v_0\|^2/16\) for the liminf.

In particular any nonconstant spherical φ must be discontinuous at the identity on **every** rational root group in **every** finite local-product topology. Mere continuity on one root would force all-G invariance, not just continuity of the entire representation. This is a quantitative discontinuity statement, not a decay theorem.

A simpler normalizer version: if M contains a noncentral split torus element D(a) normalizing U, then φ(u(a²t))=φ(u(t)). At any place where |a|≠1, ordinary continuity on U would force φ=1 on U by contraction. The verified maximal pair-generation property gives ⟨H,U⟩=G, so again φ trivial. If instead φ|_U vanishes at infinity on the *discrete* rational additive group, scaling invariance forces φ(u(t))=0 for every t≠0 (the a^{2n}t are distinct). This latter possibility is compatible with nontrivial spherical representations; it is not a contradiction.

## 4. Why Schlichting contraction is different from local contraction

In the relative Schlichting completion of (G,Λ), modulo the core if necessary, the closure of Λ is compact open and its inverse image in rational G is Λ. Since Λ is NIU, this compact-open neighborhood contains no image of a nonidentity rational unipotent (the core is central). Hence no sequence of nonidentity rational unipotents can converge to the identity there. In particular a split rational normalizer cannot contract a nontrivial rational root element to the identity in this topology, even though it contracts it at a chosen local place.

On the other hand, a cyclic M-fixed unitary representation as above is smooth for this topology on the algebraic span of its translated cyclic vectors: each vector is fixed by a finite intersection of conjugates of Λ, an open subgroup. It extends continuously to the completion (strong convergence on this dense span and unitarity). Therefore the completion's topology cannot be silently identified with the local topology for the purpose of a Mautner/scale contraction argument.

Any such representation factoring continuously through the ordinary local or finite-adelic quotient is trivial on its cyclic M-fixed vector by H density (and the proposition above). Thus a nontrivial spherical representation continuous for the Schlichting completion must detect the additional completion kernel, if using that quotient. No theorem currently proves this kernel compact or forces its representations to decay; indeed compact kernel would already clash with the open dense-image subgroup generated by H in the full-commensurator residual branch.

## 5. Countermodel in the actual rational group: rank-one Hecke coefficient, nondecaying

Let G=SL₂(Q) itself, Λ=M=SL₂(Z), fix a prime p, and K_p=SL₂(Z_p). This Λ has full rational commensurator. On the compact space Z=P¹(Q_p), take the unique K_p-invariant probability μ (push forward compact Haar under the transitive K_p-action).

The SL₂(Q_p)-action on Z is quasi-invariant for μ. Indeed for any g, the compact open group K_p∩gK_pg⁻¹ has finitely many orbits on Z, each clopen (it has finite index in K_p). Both μ and g_*μ are invariant under this group and have full support; on every orbit they are positive multiples of its unique compact-orbit invariant probability. Thus they are equivalent.

Use the usual unitary half-density representation on L²(Z,μ):
\[
(\pi(g)f)(z)=\left(\frac{d g_*\mu}{d\mu}(z)\right)^{1/2}f(g^{-1}z).
\]
Restrict to rational G at the p-place and take the cyclic space generated by v=1. The K_p-invariant subspace of the full L²-space is exactly the constants, by transitivity. The SL₂(Z)-invariants equal the K_p-invariants, because SL₂(Z) is dense in K_p (surjectivity of elementary reduction modulo p^n) and the compact action is strongly continuous (first on continuous functions, then by L² density). Hence v is M-fixed and its cyclic representation has a **one-dimensional Λ-fixed subspace**. The normalized positive-definite coefficient φ therefore has Hecke rank one.

This φ is nonconstant: the diagonal D(p) acts on Z by z↦p²z, and takes the clopen set pZ_p to the proper clopen subset p³Z_p. Full support implies μ(p³Z_p)<μ(pZ_p); hence D(p)_*μ≠μ. The half-density coefficient
\[
\varphi(D(p))=\int\sqrt{dD(p)_*\mu/d\mu}\,d\mu
\]
is strictly less than 1 by strict Cauchy–Schwarz (norms both 1, nonconstant derivative).

Nevertheless φ is **not c₀ on G/M**: for a prime q≠p, every D(q)^n lies in K_p locally, so φ(D(q)^n)=1. These are infinitely many distinct cosets modulo SL₂(Z) because their q-denominators differ. By §1, \(|\varphi|^2\) necessarily has infinite Hecke rank.

This example is entirely within the actual rational group and uses a globally commensurated Λ. It does not satisfy NIU or the singleton H-orbit and all-local-density conditions: M itself is the integral commensurated subgroup, whose suborbits are finite. It specifically shows why finite Hecke rank plus rational commensuration and normalizer scale do not force decay. The additional actual-H hypothesis would rule out this locally continuous representation, but no theorem extends that local continuity to an arbitrary Schlichting-smooth spherical coefficient.

## Remaining gap

The nondecaying algebraic Hecke quotient branch is now constrained by the tensor-square rank explosion, unbounded finite Λ-type degrees, and uniform root discontinuity. None implies that a nontrivial positive-definite finite-Hecke-rank spherical representation must be locally continuous, nor that its square must have finite rank. Such a continuity or multiplicative closure mechanism would resolve this particular route, but is not demonstrated.


## 6. No finite-state Markov factor, even without decay or positive-definiteness

An additional finite-dimensional extraction sometimes considered is a pointwise algebra of functions rather than a mere linear Hecke module. In the actual primitive X, **no nonconstant finite-dimensional unital complex pointwise subalgebra W⊂C[X] is invariant under every T_g**.

Indeed any finite-dimensional algebra of complex-valued functions is reduced (has no nonzero nilpotent), hence is a finite product of copies of C. Its primitive idempotents are indicators of the parts of a finite partition of X; since the algebra is unital, these partition indicators sum to 1. Write B_o for the part containing o.

For x∈B_o, any part C of this partition, and any g∈G, Hecke invariance gives
\[
(T_g 1_C)(x)=(T_g1_C)(o)=1_C(g^{-1}o)\in\{0,1\},
\]
since Λ fixes o. The left is an average of zeros and ones over the finite Λ-orbit of x (after applying g⁻¹). If the average equals 0 or1, every term equals that value, in particular \(1_C(g^{-1}x)=1_C(g^{-1}o)\). Thus x and o have all their G-translates in identical partition parts.

Define a G-invariant equivalence relation by x∼y iff for all g∈G, gx and gy belong to the same part. If B_o contains another point, the relation is nontrivial; primitivity then forces the universal relation, i.e. W consists of constants. Otherwise B_o={o}, so δ_o belongs to W, and its Hecke translates are the infinitely many independent normalized Λ-orbit indicators, contradicting finite dimension.

This excludes every finite-state Markov lumping (finite partition preserved by these orbit averages) even when its coefficient functions are nondecaying. It does not apply to a mere finite-dimensional linear quotient or to a projected, non-pointwise product on such a quotient. Primitivity is essential in this argument; no inference about arbitrary nonprimitive Hecke pairs is intended.
