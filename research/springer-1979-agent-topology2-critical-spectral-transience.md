# Critical spectral transience and exact two-sided suspension dynamics

Standing assumptions: H is a perfect rational Springer candidate in the minimal-support branch, A its infinite inside-p discrete residual subgroup, H dense at p and in the complementary completion G_A, and H diagonally discrete in G_p×G_A. A is commensurated by H. Our previous tree-recurrence theorem (f2c2108) excludes usual recurrence of the quotient A\T_p using the other dense local projection. This note gives a stronger spectral-boundary restriction and exact homogeneous-space dynamics; none asserts a proof of Springer.

## 1. The residual tree quotient is transient even at its critical spectral parameter

Let P be simple random walk on the connected countable quotient graph Y=A\T_p, induced from uniform nearest-neighbor walk on the regular (p+1)-tree. Multiplicities of quotient edges are retained. Define its convergence norm

    ρ = limsup_n P^n(x,x)^(1/n),

independent of x by irreducibility (possibly bipartite). Put R=1/ρ. Always 0<ρ≤1. The critical Green function is the possibly infinite sum Σ R^n P^n(x,y).

**Theorem.** Under the standing assumptions this critical Green function is finite, i.e. the quotient is R-transient, not just transient at z=1.

We give the details without assuming a discrete spectral ground state theorem.

(a) Finite-index subgroups preserve both ρ and the critical divergence/convergence alternative. For B≤A of finite index the projection Y_B=B\T_p→Y has finite fibers; starting at a chosen lift x', the exact Markov projection identity is

    P_Y^n(x,x) = Σ_{y' over x} P_{Y_B}^n(x',y').

For an irreducible Markov chain, all entries have the same limsup nth-root growth as diagonal entries: fixed positive-probability paths at either end compare them up to constants and fixed time shifts. The finite sum therefore implies equality of the two convergence norms. Multiplying the identity by R^n and summing shows divergence downstairs iff at least one entry diverges upstairs. The same path comparisons show a divergent entry iff each diagonal diverges. Thus critical divergence is also invariant under finite-index passage. Conjugation by a tree isometry clearly preserves both properties.

(b) Suppose critical divergence. For 0<z<R let G_z(x,y)=Σ z^n P^n(x,y). Put f_z(x)=G_z(x,o)/G_z(o,o). Fixed finite positive-probability paths from x to o and back give strictly positive lower and finite upper bounds for f_z(x), uniform for z in a compact interval immediately to the left of R. Indeed each such path contributes z^m times its probability times the appropriate Green sum for the remaining part. By a diagonal subsequence z→R, obtain f(x)>0 for every x. The resolvent equation

    (I−zP) f_z(x)=1_{x=o}/G_z(o,o)

has right side tending to zero by critical divergence. Since the walk has finite degree, passage to the pointwise limit gives Pf=ρf.

The Doob transform Q(x,y)=P(x,y)f(y)/(ρf(x)) is irreducible stochastic and satisfies Q^n(o,o)=ρ^(−n)P^n(o,o), hence recurrent. Any other positive ρ-eigenfunction g gives the positive Q-harmonic function g/f. Positive harmonic functions on an irreducible recurrent chain are constant: stop the nonnegative harmonic martingale at the hitting time of any vertex y, obtaining u(x)≥u(y) by Fatou since hitting is almost sure, then reverse x,y. Thus the positive ρ-eigenfunction on Y is unique up to scalar. This conclusion also holds on every finite-index quotient by (a).

(c) Lift f to an A-invariant positive function on T_p. For h∈H, the h-translated function is positive ρ-eigen for the hAh⁻¹ quotient. Both functions descend to the intersection subgroup C=A∩hAh⁻¹. This is finite index in both groups, and its chain is critically divergent by (a). By uniqueness in (b), the two functions are proportional. Translation is an action, so the proportionality constants define a homomorphism H→R_{>0}. Perfectness makes it trivial. The lifted function is therefore invariant under H and, by density in G_p and local constancy of the vertex action, all G_p. Since PSL₂(Q_p) is transitive on each vertex type, f has two positive constant values c₀,c₁. The neighbor eigen-equations are ρ c₀=c₁ and ρ c₁=c₀, forcing ρ=1 and c₀=c₁. Critical divergence is then usual recurrence, contrary to f2c2108. This proves the theorem.

### Consequence: there is no L² spectral ground state at the top of P

Equip Y with the reversible vertex measure m(x)=1/|A_v| for a lift v, up to a fixed regular-degree constant; A has finite vertex stabilizers. The reversible identity follows by counting oriented quotient edge orbits, or from the compact-open Haar model. The operator P is self-adjoint on ℓ²(Y,m), and its upper spectral endpoint equals ρ. For a brief justification, diagonal matrix coefficients bound ρ by the operator norm. Conversely for any finitely supported vector, matrix coefficients of P^{2n} have nth-root growth bounded by the common return-rate norm (use path comparisons and the finite support sum); the spectral theorem on the dense finitely supported vectors then bounds the norm by ρ. Positivity-preservation gives equality of operator norm and upper endpoint, since |⟨Pf,f⟩|≤⟨P|f|,|f|⟩.

If ρ were an eigenvalue in ℓ², some vertex delta vector would have nonzero spectral mass at ρ. The even return coefficients at that vertex would be at least a fixed positive multiple of ρ^{2n}, so its critical Green sum would diverge, contradicting the theorem. In particular the Laplacian bottom 1−ρ is not an isolated eigenvalue and no positive L² ground state exists. This is an exact new sufficient target: derive existence of a spectral ground state or critical recurrence from full Springer uniqueness; either would contradict the residual branch. No such derivation is known.

### Consequence: convergence at the true critical Poincaré exponent if it is at least half the tree exponent

Let δ(A)=inf{s: Σ_{a∈A}exp(−s d(o,ao))<∞}. The ordinary return Green function on the (p+1)-tree satisfies

    G_{T,z}(o,v) = r(z)^{d(o,v)}/(1−z r(z)),
    r(z)=((p+1)−sqrt((p+1)^2−4p z²))/(2p z),

for 0<z≤R_T=(p+1)/(2sqrt(p)). One elementary derivation uses the first-hit generating function along one edge: it is the smaller solution of r=z(1+p r²)/(p+1); to reach a vertex distance d requires d successive such hits, and the first-return generating function at o is zr, giving the displayed Green kernel. The endpoint value is obtained by monotone convergence, with r(R_T)=p^(−1/2) and 1−R_T r(R_T)>0.

Projection to A\T_p gives

    G_{Y,z}(Ao,Ao) = Σ_{v∈A o} G_{T,z}(o,v),

since the lifted walk returns to the quotient point exactly by landing in its orbit. Finite vertex stabilizer gives the equivalent convergence criterion Σ_{a∈A}r(z)^{d(o,ao)}<∞. The tree radius R_T bounds R from above. The continuous decreasing value −log r(z) ranges from +∞ to (log p)/2. Therefore

    −log r(R) = max(δ(A), (log p)/2):

if R<R_T, convergence for z<R and divergence for R<z≤R_T squeeze this value to δ; if R=R_T, convergence for all z<R_T gives δ≤(log p)/2. Applying the critical-transience theorem yields

    **Σ_{a∈A} exp(−max(δ(A),(log p)/2) d(o,ao)) < ∞.**

In particular if δ(A)≥(log p)/2, A is of convergence type at its own exponent. This strengthens the earlier exponent-log p summability. It does not exclude a sparse convergence-type group with any allowed δ, and does not prove δ≤(log p)/2.

## 2. Each full factor has a unique invariant Radon measure on the mixed quotient

Write X=H\(G_p×G_A). Both right factor actions are minimal: right G_p orbit preimages have complementary coordinates H_A y, dense in G_A, and right G_A orbits similarly use dense H_p projection. In fact either full factor admits only one nonzero invariant Radon measure class, scalar Haar on X.

For example lift a right-G_p-invariant Radon measure ν on X to an H-invariant Radon measure on G_p×G_A using the covering quotient by the discrete H. Local lifts via relatively compact sections or periodization give this lift, and right invariance commutes with it. Right G_p invariance makes the lifted measure Haar_p⊗λ for a Radon measure λ on G_A: integrate against a compactly supported continuous test in the second variable, and use uniqueness of right Haar measure in the first variable to obtain the scalar functional defining λ. H-left invariance and left Haar invariance of the unimodular G_p then make λ invariant under the dense complementary projection of H. Weak-* continuity of compactly supported continuous test functions under translations extends invariance to all G_A, so λ is Haar by uniqueness. The same argument exchanges factors. Thus neither factor has a finite invariant probability measure, as X has infinite Haar covolume from the residual infinite graph.

In particular the right G_p unitary representation on L²(X) has no invariant vectors: invariant measurable functions lift to functions of the complementary variable alone, invariant under dense H_A, hence constant a.e. (translation is continuous in local measure on Haar-measurable functions). Constants are not in L² for infinite measure. Howe–Moore consequently gives

    ⟨R(g)f₁,f₂⟩→0 as g→∞ in G_p,    f₁,f₂∈L²(X).

Primary references: Howe–Moore, *Asymptotic properties of unitary representations* (1979), https://www.sciencedirect.com/science/article/pii/0022123679900788 ; Ciobotaru, *A unified proof of the Howe–Moore property*, https://arxiv.org/abs/1403.0223 , explicitly including isotropic simple nonarchimedean groups. This L² mixing does not imply a uniform spectral gap or finite invariant measure. We do not claim Howe–Moore for the entire infinite restricted product G_A or for each separate outside-place factor.

## 3. No stationary probability for any adapted spread-out law on either full factor

A compact-fiber suspension gives a stronger statement than no invariant probability. Recall the identification

    X ≅ A\(G_p×K_A),

with an equivariant projection onto the transitive infinite-Haar space A\G_p for the right G_p action.

There is a symmetric suspension as well. Let K_p≤G_p be a compact open and D=H∩K_p (p-coordinate preimage). Then D projects discretely into G_A: if its complementary elements approach identity, after a subnet their p-components converge within compact K_p; pairwise differences then approach identity in the mixed product, and mixed discreteness forces eventual equality. More concretely, the intersection of H with K_p×C for a compact neighborhood C in G_A is finite by discreteness and closedness, giving complementary discreteness immediately. Projection is faithful. By dense p-projection, translate every p-coordinate into K_p by some H element, giving

    X ≅ D\(K_p×G_A),

with right G_A-equivariant projection onto D\G_A. Both base spaces have infinite Haar measure since compact fibers can be Haar-normalized.

Here is an elementary general fact. Let L be either full local/restricted-product group, let E≤L be discrete with infinite Haar covolume, and let μ be a probability on L whose support generates L as a closed group and which is spread out (some convolution power has a nonzero absolutely continuous part relative to Haar). Then no μ-stationary probability on E\L exists.

Proof. Let η be stationary and decompose it relative to quotient Haar into absolutely continuous and singular parts. All right translations preserve Haar measure class. Convolution with an absolutely continuous probability on L sends any probability on the homogeneous quotient to an absolutely continuous measure (for each starting point its orbit map is a Haar-class quotient map; then integrate over starting points). If μ^{*n} has absolutely continuous mass c>0, stationarity implies the singular mass s of η satisfies s≤(1−c)s, so s=0.

Write η=f dm, with f≥0 integrable against invariant Haar. Stationarity means f=∫U_g f dμ(g), where U_g are the right translation isometries of L¹. Apply the strictly convex function Φ(t)=t²/(1+t), t≥0, satisfying Φ(t)≤t. Jensen gives Φ(f)≤∫Φ(U_g f)dμ(g). Integrating against invariant Haar gives equality; finite integrability follows from Φ≤f. Strict convexity then forces U_g f=f a.e. for μ-a.e. g, by Fubini. The stabilizer of f in L is closed by strong L¹ continuity; it contains the support of μ and hence all L. A right-invariant L¹ function on a transitive infinite-Haar quotient must be constant zero, contradicting probability mass 1.

Projecting a stationary probability on X to either base suspension would contradict this fact. Therefore **no adapted spread-out probability law on either full factor G_p or G_A admits a stationary probability on X**. This needs no symmetry or semisimple stationary-measure classification. For the natural p-radial walk one may also project directly to the transient quotient tree (use two steps to remain on the projective vertex type).

One cannot apply the usual Benoist–Quint nonescape/homogeneous-stationary theorems for lattices here: H is not a lattice and G_A is an infinite restricted product. The relevant classical results explicitly assume a lattice (Benoist–Quint, *Stationary measures and invariant subsets of homogeneous spaces (II)*, https://www.math.u-bordeaux.fr/~jquint/publications/stationaryII.pdf ). The elementary argument above identifies the actual obstruction, rather than assuming a stationary probability exists. Any proof of existence of such a probability from full uniqueness would already contradict the residual branch; presently no such proof is available.

## 4. Exact convolution norm duality for the Hecke action

The two suspensions also give an exact equality of operator norms, not just an estimate. For any probability convolution μ along G_p, the operator norm of the right convolution P_μ on L²(X) is exactly its norm on L²(A\G_p). To see this, in the suspension A\(G_p×K_A) define

    F(Ag)=||f(g,·)||_{L²(K_A)}

for f∈L²(X), with compact Haar normalized. This is well-defined because A acts by left Haar-preserving translations on K_A, and ||F||₂=||f||₂. Minkowski's integral inequality gives the fiberwise bound

    ||(P_μ f)(g,·)||_{L²(K_A)} ≤ (P_μ F)(Ag).

Thus the total operator norm is at most the base norm; functions constant on compact fibers realize the reverse inequality. The same argument in D\(K_p×G_A) proves that for every probability convolution along G_A the norm on X is exactly its norm on L²(D\G_A).

In particular for a K_A-biinvariant probability μ on G_A, convolution satisfies P_μ=P_{K_A}P_μP_{K_A} with P_{K_A} the orthogonal compact averaging projection. Its norm on X is therefore precisely its norm on the K_A-fixed subspace L²(A\G_p), where it is the ordinary complementary Hecke correspondence. On D\G_A it likewise has norm equal to the induced Markov convolution on the discrete double-coset space D\G_A/K_A. Hence

    **|| complementary Hecke P_μ on L²(A\G_p) ||
       = || corresponding Markov P_μ on ℓ²(D\G_A/K_A) ||**

with the naturally induced reversible weights. In this sense compact-fiber extensions and compact Schlichting kernels cannot change the spectral bottom of these convolutions; the issue is the genuinely discrete complementary double-coset quotient of D. For the p-factor radial two-step walk, the analogous norm is the square of ρ for the tree quotient of A.

A norm gap or coamenability assertion therefore requires information about those base coset quotients, not merely about the ambient local group or abstract representation uniqueness. Infinite volume and mixing exclude invariant vectors but do not exclude almost invariant vectors. In particular ρ=1 could still hold with critical Green convergence (null spectral endpoint with no ground state); the theorem in §1 does not force a positive spectral gap.

## Status

New exact sufficient targets: critical recurrence or an L² ground state of the residual tree chain, or an adapted spread-out stationary probability on either full-factor mixed homogeneous action. All have now been excluded for a hypothetical NIU candidate by rigorous consequences of mixed density/discreteness/commensuration. The missing Springer input is a reason that at least one of these properties must hold; finite-dimensional irreducible uniqueness does not directly control infinite-dimensional regular, quasi-regular, or Hecke representations. No full proof/disproof yet.
