# Exotic ideal: double-coset algebra and failure of continuous H-fixed compression

**Status:** exact new obstructions to extracting a finite-dimensional H-representation from the exotic quasi-regular representation. Central NIU gap remains.

Setup: G=SL₂(Q) (projective quotient when convenient), H globally maximal full-Springer NIU group, M=N_G(H)=Comm_G(H) unique maximal proper NIU overgroup, H normal in M. For g∉M, ⟨H,gHg⁻¹⟩=G. On X=G/M, o=M is the only finite H-orbit. H has no nontrivial finite quotient, and its only irreducible unitary finite-dimensional representation is trivial (all abstract finite-dimensional irreducibles are algebraic symmetric powers).

Let A=C*(G), I the nonzero kernel of the ordinary real-adelic multiplier representation. Previous local weak-containment theorem implies all nontrivial cyclic H-spherical representations are supported nondegenerately on I (their complement factoring ordinary quotient is G-invariant). In particular π_X on ℓ²(X) is irreducible, supported on I, and its vector state φ_M=1_M restricts to norm-one state on I.

## 1. Exact failure of universal H-fixed spectral compression, even inside I

Exhaust M by increasing finitely generated subgroups M_n (all rational linear groups, hence residually finite by Malcev; equivalently use integral reductions after clearing finitely many generator denominators). Consider quasi-regular π_n on ℓ²(G/M_n) and cyclic vectors v_n=δ_{M_n}. Their states
\[
\varphi_n=1_{M_n}\longrightarrow 1_M=\varphi_M
\]
pointwise, hence weak-* on the full group C*-algebra by boundedness and density of the finite group ring.

**Each π_n has zero H-fixed subspace.** An H-invariant square-summable function must vanish on infinite H-orbits. A finite H-orbit is pointwise fixed because H has no finite quotients; thus it would give H≤gM_ng⁻¹. Impossible since a subgroup of a residually finite group is residually finite, whereas nontrivial H has no finite quotients. Thus there are no finite H-orbits on G/M_n.

Let V_{n,I}=closure π_n(I)V_n, a reducing essential subspace, and let w_n be the projection of v_n onto it. Then
\[
\|w_n\|^2=\|\varphi_n|_I\|\longrightarrow1
\]
because φ_n|I converges weak-* to φ_M|I of norm one, and norms are ≤1. For every fixed finite subset F⊂H, its elements belong to M_n for all sufficiently large n, so v_n is exactly F-fixed; the reducing projection commutes with G, hence w_n is also F-fixed. But V_{n,I} has no H invariants. Therefore **there is no uniform relative spectral gap over nondegenerate representations of I separating zero-H-invariant representations from H-spherical ones**. The normalized w_n furnish even exact invariance on each prescribed finite H core eventually, in representations with no invariant vector globally.

Let p_H^I∈I** be the projection onto H-fixed vectors in the universal nondegenerate representation of I (extend such representations to the group algebra via multipliers; equivalently intersect kernels of u_h−1). Then
\[
p_H^I\notin M(I).
\]
Indeed the restrictions φ_n|I evaluate this bidual projection as zero (their GNS essential components have no invariants), whereas φ_M|I evaluates it as 1. If this projection belonged to M(I), convergence on it would follow from weak-* convergence on I together with norm convergence to 1. For clarity, choose positive contractive approximate identity elements e∈I with φ_M(e²) arbitrarily close to1. For large n also φ_n(e²) close1, so in their essential vector models \(\|(1-e)w_n\|^2\le1-\varphi_n(e^2)\) is small. For any fixed multiplier a, the sandwich eae belongs to I and
\[
|\varphi_n(a)-\varphi_n(eae)|\le 2\|a\|\|(1-e)w_n\|
\]
(using norms≤1), with the same estimate for φ_M. Convergence on eae and arbitrary small cutoff error imply convergence on a. Contradiction for a=p_H^I.

This is an exact failure of continuous Kazhdan-type compression **inside the exotic ideal itself**, not simply the fact that H is infinitely generated or lacks property T.

The same argument holds for every nonzero closed C*-ideal J⊂I with π_X(J)≠0: irreducibility makes π_X nondegenerate on J and φ_M|J norm1, and the J-essential components of π_n have zero H invariants. Thus p_H^J∉M(J), and no ideal neighborhood of π_X can isolate H-spherical representations from all the no-H-invariant ones. More precisely, since the algebras/spaces are separable, decompose a nonzero J-essential component of one π_n into a direct integral of irreducibles (standard decomposition through a maximal abelian algebra of the commutant, e.g. [Blackadar, Operator Algebras, III.5.1.16](https://www.bruceblackadar.com/Mathematics/Cycr.pdf)). The H-fixed projection is decomposable, with fiber projection onto H invariants (H countable; take increasing finite intersections). Since it is zero, a.e. fiber has nonzero J-action and zero H invariants. Every primitive-spectrum ideal neighborhood of π_X inside I therefore contains an irreducible with zero H invariants. The normalized w_n also show π_X weakly contained in a family of nondegenerate I-representations without H invariants, since their multiplier coefficients converge at each fixed rational element.

This does not prove non-isolation of any particular finite-dimensional nonunitary H-module; it is a unitary spectral-topology obstruction.

## 2. Exact H-fixed corner and double-coset induction

Put Q=M/H. For any unitary representation τ of Q, inflate to M and form
\[
\Pi_\tau=\mathrm{Ind}_M^G\tau
\]
on the Hilbert sum of copies of \(V_\tau\) indexed by X (choose coset sections). The H-fixed subspace is exactly the basepoint fiber \(V_\tau\): an invariant vector's fiber norms are constant on H-orbits because the induction cocycles act unitarily, so it vanishes on each infinite orbit; H acts trivially on the base fiber. This is also valid for infinite-dimensional τ.

Consequently induction is **fully faithful** on these unitary categories. Any bounded G-intertwiner \(\Pi_\tau\to\Pi_\sigma\) maps the base H-fixed fiber to the corresponding one, is an M/Q-intertwiner there, and on all other fibers is its transported copy by G-equivariance. Conversely any bounded Q-intertwiner extends fiberwise to a G-intertwiner. Thus an irreducible τ gives irreducible \(\Pi_\tau\), and inequivalent τ give inequivalent induced reps.

Every \(\Pi_\tau\) is generated by its H-fixed base fiber. It has no G-invariant vector, since a G-invariant vector has constant fiber norm on the infinite transitive X. The earlier ordinary-local obstruction implies each such representation is supported entirely on I: any orthogonal complement killing I would be generated by projected H-fixed vectors, each forcing G-invariance by ordinary weak-containment theorem, hence zero.

Compressing a group element to this H-fixed fiber yields precisely
\[
 P_H\Pi_\tau(g)P_H\big|_{V_\tau}=
 \begin{cases}
 \tau(gH),&g\in M,\\
 0,&g\notin M .
 \end{cases}
\]
Indeed outside M it moves the base fiber to a distinct orthogonal fiber. Thus for this induced family the H-corner is exactly the Q-representation, not a source of a new H-representation. Any normalized positive-definite ψ on Q gives a normalized H-bi-invariant exotic state on G by inflating to M and extending by zero outside M; if ψ is pure, its induced GNS representation is irreducible by the fully faithful property, so the extended state is pure (also on I). This supplies a whole sector of possible exotic states controlled by the unresolved quotient Q, even if Q has no known nontrivial structure.

In particular by induction in stages,
\[
 \lambda_{G/H}\simeq\operatorname{Ind}_M^G\lambda_Q .
\]
Its exact commutant in the fiber coordinates is \(1_{\ell^2(X)}\otimes R(Q)\), where R(Q) is the right group von Neumann algebra. Its bicommutant is
\[
B(\ell^2(X))\ \overline\otimes\ L(Q).
\]
Indeed an intertwiner is determined on the base fiber by a bounded right convolution operator commuting with λ_Q, and then acts by the same operator in every fiber. All these representations are I-essential. This is the actual Hilbert-space double-coset collapse: finite H-orbits on G/H occur only in M/H, since H has no proper finite-index subgroup and Comm_G(H)=M. Ordinary finite averaging over other double cosets is unavailable.

The H-restriction of any of these induced representations has only trivial finite-dimensional unitary subrepresentations, entirely in the base fiber: all finite-dimensional unitary H-reps are trivial by the Springer hypothesis, and the rest of the H-orbits are infinite. Any closed invariant Hilbert subquotient embeds orthogonally into the original unitary representation, so it cannot be a new finite-dimensional H-representation either.

## 3. Compact spectral compressions cannot yield nontrivial finite H-types

On π_X itself let P_o be rank-one projection onto δ_o. The compact operators commuting with H are exactly
\[
K(\ell^2X)^H=\mathbb C P_o .
\]
If compact T commutes with H, the nonzero eigenspaces of T*T are finite-dimensional H-invariant unitary spaces, so contained in the sole invariant line. The same for TT* controls its range. Thus T is scalar P_o.

Any finite-dimensional H-conjugation-invariant subspace of compact operators is unitarizable: the operator norm is invariant, so the finite-dimensional image is bounded and can be averaged over its compact closure. All such finite-dimensional H-unitary representations are trivial, hence these subspaces also lie in C P_o. Similarly a bounded finite-dimensional H-equivariant quotient of the compact operator algebra under conjugation is unitarizable/trivial by the quotient norm. Its scalar coordinate maps correspond to bounded invariant functionals, which on compacts are trace-class operators commuting with H, hence multiples of P_o. The quotient factors through evaluation at δ_o. For Schatten classes S^p, 1<p<∞, the same argument uses dual S^q consisting of compact operators.

Consequently even if the image of I under π_X contains compact operators (not proved), finite-rank/compact spectral compression cannot create a nontrivial finite H-type. These are operator-topological statements; an arbitrary unbounded algebraic subquotient is a different question, and the earlier permutation-module note gives its own exact augmentation restrictions.

## 4. Unconditional local freeness of patterns: projective group-ring faithfulness

The recent confined-subgroup theorem [Bader–Gelander–Levit, Spectral gap for products and a strong normal subgroup theorem](https://arxiv.org/html/2411.07033v2), Theorem 8.4, implies a useful fact even without coamenability. Work modulo the center, as M contains it by maximal NIU. Given a finite set F of nonidentity projective rational elements, choose a nonempty finite T containing their denominator primes. Γ_T acts transitively on X (already Γ₀ does), so M_T=M∩Γ_T has infinite index in this irreducible S-arithmetic lattice of total rank≥2. The theorem makes M_T unconfined. Some γ∈Γ_T satisfies γM_Tγ⁻¹∩F=∅. Since F⊂Γ_T, equivalently γMγ⁻¹∩F=∅.

Thus M itself is unconfined in the rational discrete group. Choosing larger finite sets, the vector states of δ_{γM} converge pointwise to regular projective character. Hence
\[
\lambda_G\prec \pi_X,\qquad
\lambda_H\prec \pi_X|_{\ell^2(X\setminus\{o\})}
\]
(projective notation); for the latter include a fixed nonidentity h∈H in the avoided set so γM≠o. In particular the projective group-ring actions of both indicated permutation representations are faithful: for a nonzero finite linear combination use distinct images of one point under its support elements, or weak containment of the regular.

This is not in tension with π_X supported on I: weak containment can lose I-essential mass in a limit. Nor does group-ring faithfulness give a finite-dimensional subquotient (the entire infinite-orbit H-complement just shown faithful has none as a unitary representation). The exotic ideal itself has zero intersection with the finite projective group ring, since its defining ordinary representation family contains the regular representation. Thus finite algebraic group-ring identities cannot isolate the extra norm ideal.

## 5. Pointwise finite-dimensional approximate unitary reps exist abundantly

The rational linear H is locally embeddable in finite groups (LEF) by elementary reduction. Enumerate H by increasing finite sets containing desired products and inverses. For each finite set choose a prime avoiding all denominators and nonzero numerator entries of differences between distinct matrices, so reduction in SL₂(F_p) is injective on that set and respects every product whose operands/result are included. Define a map on all H by these reductions on the selected set and arbitrary values outside; compose with the finite group's regular permutation representation. Along an exhausting sequence these maps \(\rho_n:H\to U(d_n)\) satisfy for each fixed h,k
\[
\rho_n(hk)=\rho_n(h)\rho_n(k)
\]
eventually **exactly**, and for every fixed nonidentity h their normalized traces are eventually zero and normalized Hilbert–Schmidt distances to identity are √2. Their operator-norm distances to identity are bounded below as well (a nontrivial finite regular permutation has an eigenvalue a fixed distance from 1). Yet every genuine finite-dimensional unitary representation of H is trivial, so these approximations cannot be pointwise corrected to such representations.

This is explicit pointwise matricial non-stability in the broad increasing-finite-relation sense, fully compatible with theoretical finite-dimensional Springer uniqueness and absence of finite quotients. It does not contradict a hypothetical **uniform global-defect** stability theorem: the maps have no uniform multiplicativity on all pairs h,k. In particular [Peterson–Thom, Character rigidity for special linear groups, Corollary 4.3](https://math.vanderbilt.edu/peters10/petersonthom2013.pdf) rules out uniformly small normalized-2-norm-defect nontrivial approximate homomorphisms of the full PSL₂ over an infinite field, but cannot be applied to these pointwise LEF maps or transplanted to the unknown NIU subgroup H.

## Remaining gap

The exotic ideal admits throughout the full-Springer maximal reduction a completely explicit sector induced from M/H, with finite H-fixed multiplicities but no new finite H-types. The universal H-fixed projection is discontinuous even in the exotic ideal and in every ideal neighborhood of the actual primitive representation; local H-core invariance can be exact with no global fixed vector. Both group-ring faithfulness and abundant finite approximate unitary models coexist with absence of genuine nontrivial finite unitary H-representations. These results exclude the proposed direct double-coset, finite-rank and pointwise approximate-representation compressions. A new algebraic rank-two subgroup argument is still needed.


## 6. The finitely generated approximants themselves are entirely exotic

The projection onto I-essential components in §1 can be avoided by choosing every M_n to contain the fixed finitely generated integral congruence-dense Λ₀ from the local weak-containment theorem.

More generally let P be any finitely generated NIU subgroup of SL₂(Q) containing such a Λ₀. Let T be the finite set of primes at which some generator of P is nonintegral, so P≤Γ_T and for each p∈T some element of P is outside SL₂(Z_p). Its closure in the joint T-product contains the full product K_T of local integral groups, by congruence density of Λ₀. For each p∈T choose the indicated nonintegral h∈P; by the local Cartan decompositions and K_T, its closure contains a tuple of diagonal matrices \(D(q^{n_q})\) with n_p>0. The closure contains the integral root subgroups supported only at p through K_T. Conjugate these by all positive and negative powers of the diagonal tuple to obtain the full upper and lower root groups over Q_p supported only at p. They generate SL₂(Q_p). Doing this for each p gives the entire joint T-product closure. This proves the exact density needed in the earlier local finite-test separation, without assuming P dense real or all of H density.

Therefore any ordinary-weakly-contained representation with a P-fixed vector has that vector fixed by Γ_T: approximate its coefficient by ordinary adelic coefficients, apply the uniform real endpoint test on Λ₀, compact all-modulus gap, and a fixed chosen P-element in each required p double coset. These tests use only the hypotheses just verified. When T is empty the same argument uses real and compact factors only.

But \(\lambda_{G/P}\) has no Γ_T-fixed vectors: a finite Γ_T-orbit would give a finite-index subgroup of Γ_T contained in a conjugate of P. Every such finite-index subgroup contains a nontrivial power of the integer elementary root E(1), contradiction to NIU. Thus every Γ_T-orbit is infinite.

Split \(\lambda_{G/P}\) into its I-essential component and ordinary quotient component. The projection of δ_P to the latter is P-fixed and hence Γ_T-fixed by the local finite-test result. Since there are no such vectors, this projected cyclic vector vanishes. Therefore
\[
\lambda_{G/P}\ \text{is entirely nondegenerate on }I.
\]
This is stronger than saying the representation is not ordinary weakly contained. It applies also to the unconditional Schottky countermodel P in the previous local endpoint note.

In particular every approximating state \(1_{M_n}\) in §1 can itself be chosen of norm one on I, with no H-fixed vector in its cyclic representation, while converging to \(1_M\). Every prescribed finite H-core fixes the cyclic vector in all sufficiently late approximants **exactly**, not just after projecting into the I-component. This confirms the failure of H-fixed spectral compression is internal to the exotic ideal from the outset.


## 7. Every exotic H-spherical state is a limit of states without H-fixed vectors

The discontinuity is not special to the quasi-regular coefficient 1_M. Let φ be any normalized H-bi-invariant positive-definite state with norm-one restriction to I (or to an ideal J⊂I). Exhaust G by any increasing finitely generated rational subgroups K_n. Define
\[
\varphi_n(g)=\varphi(g)\,1_{K_n}(g).
\]
These are normalized positive-definite functions, realized on the tensor products of the cyclic π_φ with ℓ²(G/K_n), using cyclic vector \(v_\varphi\otimes\delta_{K_n}\), and converge pointwise to φ. For each finite F⊂H these vectors are exactly F-fixed eventually.

The H-action on G/K_n has no finite orbit by the same residual-finiteness argument (H could not be contained in a conjugate of fg rational K_n). In the tensor representation, view a vector as a square-summable family of π_φ-space vectors over G/K_n. H-invariance would make fiber norms constant on H-orbits; all infinite, so the vector must vanish. In particular the cyclic subrepresentation realizing φ_n has no H invariants either.

Restrict to J and pass to the J-essential components just as in §1. Their state norms tend to 1 while they still have zero H-fixed subspace. Thus every such H-spherical state is approximated on J and on its multiplier algebra by states whose GNS representations lack H-invariants. The universal H-fixed projection cannot be in M(J) at any such state.

As a consequence **no elementary ideal J≅K(W)** inside I can support a nondegenerate H-spherical irreducible representation: all nondegenerate J representations are multiples of its canonical irreducible representation, and the H-fixed projection of that canonical representation is a bounded operator on W, hence a multiplier of J. It would define the universal H-fixed multiplier in every representation by tensoring with identity, contradicting the above. This does not exclude compact operators in the image of some irreducible representation of I or a quotient of I; the missing isolated elementary ideal is the exact condition.

The argument is independent of whether φ is the indicator of a subgroup, and does not require pair-generation except in the earlier deduction that a nontrivial H-spherical component lives on I. It confirms that continuous compression by C*-ideal neighborhoods or multiplier spectral projections cannot isolate a finite-dimensional character here.
