# Hopf completion does not by itself give discrete equation transfer

These are precise obstructions to inferring the fixed finite equation transfer property from tensor-compatible group-like completion points. Neither is a counterexample to Springer 19.79.

## 1. Compatible exact solutions in every symmetric-power quotient

Let H≤S(Q)=SL₂(Q) be Zariski-dense, and V the rational natural module. Define
[
 B_d=\prod_{r=0}^{d}\operatorname{End}_{\mathbb Q}(\operatorname{Sym}^r V),
\qquad
 \pi_d:\mathbb Q[H]\to B_d.
]
The map is surjective. Over C the modules are pairwise inequivalent simple modules (Zariski density and ordinary SL₂ representation theory), so simultaneous Jacobson density, equivalently the semisimple structure of the finite-dimensional image algebra, gives the entire product of matrix algebras. Over Q the rank of any finite rational matrix is unchanged by scalar extension; since the complex span is the whole finite-dimensional target, a finite set of rational group elements already spans the target over Q.

Take any tuple in S(Q) satisfying finitely many group equations over parameters in H. In particular use the four-equation system and explicit eight-conjugate ambient witness of `Springer/EquationIsolation.lean`, with x=U(1). For each d and each unknown s of the ambient solution, lift its block tuple (Sym^r(s))_{r≤d} through π_d to a finite-support element of Q[H]. Lift inverses as well. All the group equations and inverse equations are then exact in B_d, and their block classes are compatible under B_{d+1}→B_d. The trivial r=0 block makes each lift have augmentation one.

There is also exact tensor compatibility, not just character compatibility. If r+s≤d, the tensor product Sym^r V⊗Sym^s V is a direct sum of Sym^j V for j≤d by Clebsch–Gordan. Thus a lift X of the ambient unknown g satisfies
[
 (\rho_r\otimes\rho_s)(\Delta X)
 =\rho_r(g)\otimes\rho_s(g)
 =\rho_r(X)\otimes\rho_s(X)
]
in all such tensor blocks, where Δ(h)=h⊗h. This is the genuine truncated group-like equation. The compatible classes define the ambient evaluation point in the full symmetric-power completion; all coordinates and traces are rational, and the associated coordinate-function moment matrix has rank one (evaluation is multiplicative).

Now take H to be a rational Zariski-dense Schottky free subgroup, all of whose nonidentity elements are hyperbolic at the real place. It has no nonidentity unipotents, so the fixed four-equation system with a nonidentity parameter cannot have a solution in H. Yet it has the exact compatible rational block-algebra solutions above, satisfying tensor/group-like identities to arbitrary degree. These lifts do not include the other nonalgebraic irreducible representations of the free group; the example specifically refutes an inference based only on symmetric powers, exact finite truncations, tensor compatibility, rationality, and rank-one moment kernels.

### Quantitative support obstruction

The above lifts of an external point g∉H necessarily have support growing with d. If X has support at most k≤d, choose for each support point h_j a rational linear coordinate polynomial vanishing at h_j but not at g (the matrices differ). Their product has degree ≤k, vanishes on every h_j, and is nonzero at g. Polynomial functions of degree ≤d are linear combinations of matrix coefficients of tensor powers of V of degree ≤d, hence of the symmetric powers in B_d. Equality π_d(X)=π_d(g) is therefore impossible. In particular support is ≥d+1 for an external g.

A related intrinsic finite-support test: suppose X=Σ_{i=1}^k c_i h_i (distinct support) has augmentation one and satisfies the group-like identity after tensoring representations through degree k−1 in each factor. Polynomial interpolation of the k support points gives coordinate polynomials f_i of degree ≤k−1 with f_i(h_j)=δ_ij. Apply f_i⊗f_j to ΔX=X⊗X: c_i c_j=0 for i≠j, c_i²=c_i. Thus one coefficient is 1 and all others zero, so X is an actual group element. This finite-degree criterion needs a bound on support, which does not follow from rank-one moment data or arbitrary-depth tensor compatibility; evaluation at an external g is already a rank-one counterexample.

If the full finite-dimensional representation category of a candidate H is semisimple under Springer, then its natural symmetric powers exhaust that category and restriction from rational algebraic S(C)-representations gives the same tensor category. Its Tannakian reconstruction is S(C), not the original discrete group H. The missing step is precisely a discrete membership/support theorem beyond reconstruction of the algebraic closure.

## 2. Full irreducible uniqueness and full-category rational completion: equation transfer can fail without faithful rank two

A stronger countermodel to a blanket all-category completion-to-group inference is available, with all dimensions of irreducible representations controlled.

Let S=SL₂(Q) and let A=ker(ε:Z[S]→Z) be the augmentation ideal, considered as an additive abelian group with S acting by left multiplication. Set G=A⋊S.

For completeness S has no nontrivial finite quotient since upper and lower rational shears are divisible additive groups and generate S. It is perfect since conjugation of U(q) by diag(2,1/2) multiplies q by 4, so each U(q) is a commutator with diag(2,1/2), and similarly for lower shears.

Its abstract finite-dimensional complex representations are the ordinary algebraic SL₂ representations. An elementary argument: the image of each shear is conjugate to all of its n²-th powers. Its finite eigenvalue multiset is invariant under squaring twice, so all eigenvalues are roots of unity; choosing n divisible by all their orders shows all eigenvalues equal one. Thus upper and lower shears have commuting unipotent images; their logarithms are additive in q∈Q and hence Q-linear. Write the images as exp(qX) and exp(qY) for two fixed nilpotent matrices. On the open cell c≠0, a rational determinant-one matrix factors as
[
 U((a-1)/c)L(c)U((d-1)/c).
]
Therefore the representation agrees there with a rational map of complex SL₂, because these exponentials are polynomial. The group law for this map holds on the Zariski-dense rational points of its domain of definition in S×S, so holds rationally. Translating the open cell extends this rational group homomorphism to an everywhere regular algebraic homomorphism (on a translate use the group law and an inverse of a fixed image, with agreement of the local maps on overlaps by density). Ordinary characteristic-zero SL₂ representation theory then gives semisimplicity and exactly one simple module of every positive dimension, Sym^{r} V.

### The simple representations of G are exactly those of S

The coinvariants A_S=A/[S,A] vanish: modulo [S,A], the assignment s↦s−1 is an additive group homomorphism out of S because st−1=(s−1)+s(t−1). It is zero by perfectness, and these elements generate A.

In a finite-dimensional irreducible complex representation of G, the commuting matrices of the normal abelian A have finitely many joint generalized characters (simultaneous triangularization). S permutes those characters, trivially because it has no finite quotient. Each character is then invariant and factors through A_S, so is trivial. A therefore acts by commuting unipotent matrices with a nonzero common fixed vector; their full fixed space is G-invariant by normality, and irreducibility makes it the whole space. Thus G has exactly the same irreducible representations as S, and exactly one per positive dimension.

### Full tensor-compatible completion includes rational divisible hull

In ANY finite-dimensional complex representation of G (not necessarily semisimple), every composition factor kills A by the previous argument. Thus every a∈A acts unipotently, and these unipotents commute. Their polynomial logarithms give an additive map on A, equivariant for conjugation by S. Extend this map Q-linearly to A_Q=A⊗_Z Q, then exponentiate. This gives a canonical extension of the entire representation to G_Q=A_Q⋊S.

Extension respects all linear intertwiners, direct sums, duals and tensor products. In particular logarithm of the tensor product of commuting-in-their-respective-factors unipotents is log(U)⊗I+I⊗log(V), by exponentiating commuting nilpotents. Thus every element of G_Q supplies a genuine tensor-compatible group-like family in the full finite-dimensional representation completion of G, including its nonsemisimple representations, not merely simple blocks. Rational representations extend over Q since log and exp have rational coefficients here. All character values at (a_Q,s) are those of the corresponding composition factors of s, so rational.

These families distinguish elements of G_Q. The projection to S is detected by the natural representation. For the A_Q-coordinate use the rational affine representations into End(Sym^r V)⊕Q given by the equivariant additive maps
[
 \sum_s n_s s\longmapsto \sum_s n_s\operatorname{Sym}^r(s),
]
with S acting by left multiplication on the matrix space. If every such sum vanishes, all polynomial matrix-coordinate evaluations against the finite support vanish by tensor-power decomposition, impossible by interpolation unless the sum is zero. Thus G itself is residually finite-dimensional and G_Q embeds into its full representation completion.

### Exact equation failure with nonidentity natural projection

Choose s∈S of order three, e.g. [[0,-1],[1,-1]], and t∈S outside the order-six group <−s>. Put a=t−1∈A and h=(a,s²)∈G, so h has nonidentity, noncentral natural projection.

In G_Q there is a square root of h: write
[
 b_Q=\tfrac12(a-sa+s^2a),\qquad x=(b_Q,s).
]
Since (1+s)(1−s+s²)=2 as a module-operator identity, x²=(a,s²)=h. The completion point has tensor compatibility with all finite-dimensional representations and rational coordinates in rational representations and rational character values.

There is no such square root in G. If (b,r)²=h, then r²=s². The matrix r commutes with s²; its rational centralizer algebra is the quadratic field Q[s] (minimal polynomial T²+T+1 is irreducible), so (r−s)(r+s)=0 forces r=s or r=−s.

* If r=s, (1+s)b=a has the unique solution b_Q over Q[S], since 1+s is invertible there with inverse (1−s+s²)/2. As t and 1 lie in distinct left <s>-orbits, b_Q has nonintegral half-integer coefficients on six distinct basis elements, so b_Q∉Z[S], hence not A.
* If r=−s, left multiplication by r acts with six-cycles on the basis S. On each orbit the alternating sum of coefficients vanishes on every element of (1+r)Z[S]. But a=t−1 has one nonzero coefficient on each of two distinct <−s>-orbits, so this equation is impossible.

Therefore an equation over a fixed parameter of G (even with noncentral natural projection) has a solution in the full rational tensor-compatible completion, but none in G itself. A simpler example is the square root of the translation (t−1,1), which is missing in G for noncentral t but present after dividing by two in A_Q.

This is a countermodel with **full Springer irreducible uniqueness**, residual finite-dimensionality, and full-category rational tensor compatibility. It does not have a faithful rank-two natural representation: A is killed by every simple representation. It is not a counterexample to Springer 19.79 (indeed G/A=S), nor is a failure of the specific four-equation isolation system in G claimed. It shows that no blanket equation-transfer principle follows from full irreducible uniqueness and completion data without exploiting the faithful two-dimensional rational image. For an actual H≤S(Q) the unresolved membership step remains essential.


## 3. Faithful rank-two example of a nonmember solution of the exact four equations in the full completion

This example relaxes Springer uniqueness, not faithful rational rank two. Let J=SL₂(Z[1/30]). Serre's congruence subgroup theorem applies to these S-integers (J.-P. Serre, *Le problème des groupes de congruence pour SL₂*, Ann. of Math. 92 (1970), 489–527, https://annals.math.princeton.edu/1970/92-3/p06). By Larsen–Lubotzky, *Representation Growth of Linear Groups*, Proposition 1.1 and discussion (https://arxiv.org/pdf/0805.0396, p.2), the full complex proalgebraic completion is the product SL₂(C)×Ĵ, with the natural rational and profinite coordinates of j∈J. (The statement includes the full profinite completion; no assertion of trivial congruence kernel is needed here.)

Write â for the profinite image of a∈J, and D(q)=diag(q,q⁻¹). Take the fixed parameter h=U(1)∈J, diagonally in the completion. Choose the unknown x=(U(1/7), U(1)̂). This is not a group element of J because its first coordinate is not in J. The three power conjugators can be D(2), D(3), D(5), each diagonally in J, since all three scales are invertible in the ring.

In the first alternating normal-word block take conjugators
[
  (D(4),\widehat{D(5/4)}),\qquad
  (D(3),\widehat{D(3/4)}).
]
The algebraic block is U((4²−3²)/7)=U(1); the profinite block is the image of U((5/4)²−(3/4)²)=U(1). These profinite diagonal matrices belong to J. Set all other six conjugators to the identity, so the other three blocks cancel. This gives a solution of the exact fixed four-equation/eight-conjugate system from `Springer/EquationIsolation.lean` with a nonmember x, in the FULL proalgebraic completion of a faithful rational rank-two group.

Each displayed completion point has first coordinate rational and second coordinate the image of an actual J-element. In every representation defined over Q its matrix is rational: the algebraic part of the representation is defined over Q because it agrees with the given rational representation on a Zariski-dense finite-index subgroup of J (use uniqueness and field automorphisms), and the commuting finite part on j is their quotient, also rational. The full complex irreducible characters need not all be rational here, since J has nontrivial finite quotients.

This example does not show failure of existential transfer of this particular system: h is chosen so that x=U(1) is also an actual solution in J. It shows specifically that not every rational-compatible group-like solution of the fixed system in the full completion comes from the group, even with faithful rank two. Springer uniqueness excludes J's nontrivial finite quotient irreducibles, so the additional essential hypothesis remains unexploited.


## 4. Pointwise semisimplicity of a faithful rational NIU representation does not control its extensions

For a unipotent-free rational subgroup H≤SL₂(Q), every nonidentity h has ρ(h)−I invertible. Thus an affine extension associated to a cocycle c:H→V,
[
 ρ_c(h)=\begin{pmatrix}ρ(h)&c(h)\\0&1\end{pmatrix},
]
is individually conjugate to diag(ρ(h),1) for every nonidentity h (solve (I−ρ(h))v=c(h)). In particular it is pointwise semisimple and its character is independent of the cocycle.

For a rational Schottky free group of rank two, H¹(H,V) is nonzero already over Q: cocycles are arbitrary values on the two free generators, a four-dimensional vector space, while coboundaries have dimension two because V^H=0. Choose a non-coboundary rational cocycle. The affine representation is nonsplit but pointwise semisimple, faithful because the natural projection is faithful, and its Zariski closure has nontrivial unipotent radical (if reductive in characteristic zero, the representation would split). Hence even pointwise Jordan semisimplicity along a rational NIU group does not force reductivity of the resulting representation closure or absence of hidden extension data. This example does not have Springer uniqueness.
