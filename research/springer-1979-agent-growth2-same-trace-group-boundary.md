# Group-theoretic boundary for same-trace commutator forcing

Companion to 1ecaa727 arithmetic power exclusions. No forcing implication found. The construct3 rank-zero theorem states that rational A,B with tr A=tr B=tr[A,B]=t must have t=2 (its elliptic curve 37b3 proof separately recorded).

## 1. Ambient SL₂(Q) itself excludes the self-trace commutator target

The construct3 conclusion t=2 actually implies [A,B]=I **even allowing unipotents**: Fricke quadratic in z=tr AB becomes (z−2)^2=0, hence z=2. If A=E(a), a≠0, then tr AB−tr B=a B₂₁=0, so B upper triangular trace2 det1 and same unipotent root subgroup, commute. If A identity trivial. Rationally conjugate any nontrivial trace2 A to this form. In the projective trace version choose signs of A,B to match actual tr comm, since signs do not change commutator. Thus no nonidentity projective equal-input/equal-output trace class relation in *all* SL₂(Q).

This ambient group has full Springer irreducible uniqueness, perfectness, no finite quotients, and even uniform bounded normal generation by each noncentral conjugacy class (with inverses). Elementary bound ≤16:

* Split semisimple noncentral a rationally diagonalized diag(λ,λ⁻¹), λ²≠1. [a,E(t)]=E((λ²−1)t) yields entire upper root group as product of two conjugates of a/a⁻¹; likewise lower. Gauss decomposition uses ≤4 root factors for any matrix (if lower-left nonzero, EFE; otherwise first multiply suitable F), so width≤8.
* Nonsplit a has c=a₂₁≠0. Fricke gives tr[a,E(t)]=2+c²t². Choose nonzero rational c t such that 4+c²t² square (parametrize difference of two squares). Then commutator split hyperbolic noncentral. It is product of two conjugates of a/a⁻¹, so split width gives ≤16. Rational GL-conjugation suffices for width calculation (automorphism preserving SL₂Q).
* Noncentral unipotent (or negative unipotent) conjugate to ±E(u), u≠0. Differences of two nonzero rational squares cover Q (parameterize (s−r)(s+r)); conjugating by split diagonal λ yields E(λ²u), so upper root elements are products of two same-sign inverse-class factors with central sign cancelling. Lower via Weyl, width≤8.

Therefore **even uniform width by a single arbitrary noncentral class does not imply the desired exact commutator self-trace equality.** Any forcing theorem must use absence of unipotents essentially, not just perfectness, no finite quotients, full simple counts, or bounded normal generation. Bounded products of conjugates may exist with no such single commutator relation at all.

## 2. Exact rational NIU model with short equal-conjugacy-class product

Consider
    A = [[3,0],[0,1/3]],
    B = [[5/6,1],[13/12,5/2]].
Both determinant1, trace A=trace B=trace AB=10/3; trace AB^-1=70/9.

At p=3 translation lengths of A,B,AB all 2; AB^-1 length4. Axes overlap exactly one edge: if no overlap, both products have lengths ≥4; if overlap at least2, choose orientation corresponding to shorter product AB (or AB^-1), and length-two segment in overlap gives fixed vertex for that product; but both products hyperbolic, one length2. Thus strict overlap <min lengths, standard tree ping-pong gives free discrete action (cf. Conder, [Discrete and free two-generated subgroups of SL2 over nonarchimedean local fields](https://doi.org/10.1016/j.jalgebra.2020.02.015)). Alternatively real Fricke triple (10/3,10/3,10/3) has κ=−154/27<−2 and coordinates >2, hence discrete faithful convex-cocompact one-holed torus (Goldman, [Trace Coordinates on Fricke spaces](https://arxiv.org/abs/0901.1404)); either proves NIU, first also no integral traces of infinite-order elements because p-discrete.

All A,B,AB split rational with eigenvalues 3,1/3, hence conjugate in SL₂Q (GL conjugator determinant corrected by split centralizer). This already shows equal-trace product relation tr A=tr B=tr AB does not force unipotent or integral trace.

Stronger: put C=(AB)⁻¹, and
    J=[[-1/4,3/2],[-13/24,-3/4]].
Direct multiplication verifies det J=1, trace −1, J³=I and JAJ⁻¹=B, JBJ⁻¹=C, JCJ⁻¹=A. (Obtained from cyclic free-group automorphism A→B→(AB)⁻¹ with invariant trace triple; rational intertwiner up to scalar.) Hence F=<A,B,J> is semidirect product F₂⋊C₃, finite extension of the NIU free group F₂. If nontrivial unipotent in F, its cube gives nontrivial unipotent in F₂, contradiction. Also p-discrete since finite extension of p-discrete subgroup, so any infinite-order element has p-nonintegral trace. Yet
    A (JAJ⁻¹) (J²AJ⁻²)=I,
a genuine short product relation of three mutually conjugate nonidentity elements **inside** exact rational NIU group. This rejects arbitrary length-three same-trace/same-conjugacy product relation as arithmetic contradiction. F is not perfect/no finite quotients (quotient C₃ nontrivial), and no Springer counterexample claimed.

In general the trace constraint on product of k regular conjugacy-class elements is only one equation on 2k-dimensional product; quotient by simultaneous conjugation dimension generically 2k−4. A single commutator of two equal input classes and output constrained to same trace is very special Fricke curve, not equivalent to general bounded product condition. Padding by inverse class factors can create trivial short relations in either setting; exact shape matters.

## 3. Cyclic same-class relation forces torsion conjugator

For any rational semisimple NIU situation, the cyclic word
    ∏_(i=0)^(k−1) g^i a g^(−i)=I
is equivalent to (a g)^k=g^k. Conjugate the product relation by g and compare cycles; obtain g^k a g^-k=a. If g^k noncentral, semisimple g and its noncentral power have same torus centralizer, so g commutes a, giving a^k=I. If g central similarly. Thus for infinite-order a in a nontrivial cyclic relation, g must have nontrivial projective finite order dividing k. Rational projective torsion orders are 2 or3 (rational SL₂ finite orders1,2,3,4,6). In particular if projective H has neither torsion type, no cyclic relation of this shape; for k coprime6 no nonidentity a possible even with torsion, because then g projective trivial and a^k=I forces a=I. The model of section2 realizes the k=3 torsion exception. No known bounded normal generation theorem forces this cyclic shape.

## 4. Abstract torsionfree CSA perfect no-finite-quotient model for self-conjugate commutator avoidance

Take direct limit of free groups F_n of ranks 2^n (start rank≥2), maps sending each generator x_i to [y_i,z_i]^((n+1)!) in a distinct rank-two free factor of F_(n+1). These maps inject by normal forms of free products. The direct limit G is torsionfree locally free, hence CSA (universal malnormal abelian centralizer condition witnessed on finite free stages). It is perfect since every earlier generator becomes a commutator power. It has no finite nontrivial quotient: for any finite group of order≤N, choose transition factorial divisible by its exponent; images of all generators in that earlier stage vanish, and every fixed element can be moved into such a stage.

No nonidentity a can satisfy a=[a^x,a^y] in G: the finite tuple sits in one free stage, residual nilpotence gives finite largest lower-central-series depth of nontrivial a there, conjugation preserves depth, and commutator of two conjugates lies in at least doubled depth. Likewise any conjugate/power of a on RHS with nonzero exponent has same depth in torsionfree free lower-central quotients, so excluded. This model exhibits perfectness+no finite quotients+CSA alone without the target relation, not bounded normal width or rational two-dimensional embedding. The ambient example handles full abstract Springer plus bounded width separately.

## 5. Actual unresolved implication

The commensurated residual A's bounded normal generation expresses each h as a bounded product of conjugates of elements from a finite-index subgroup B of A. It gives neither equality of those input traces nor a single commutator, nor cyclic conjugator structure, nor equality with a prescribed power of an input. Even replacing B by a single class would not imply the rank0 target (ambient width counterexample). Companion 1ecaa727 further proves for a nonsplit real-hyperbolic element a in actual H, sufficiently large even powers h have no equal-input-trace commutator with trace class of h^k for ANY k≠0. Thus universal forcing on all elements is mathematically incompatible with known rational arithmetic, and any success must identify a specific special element using NIU geometry. No method presently does.
