# Constructive baseline and the obstruction to an all-local-indiscrete rational NIU model

## 1. Explicit all-word NIU nonfree model (virtually abelian only)

Let
    A=diag(2,1/2), B=diag(3,1/3), J=[[0,1],[-1,0]],
    D=<A,B,J>≤SL₂(Q).
The relations are [A,B]=1, JAJ⁻¹=A⁻¹, JBJ⁻¹=B⁻¹, J⁴=I. Every element has unique normal form A^m B^n J^k, m,n∈Z, k∈{0,1,2,3}. Indeed diagonal/antidiagonal parity determines k mod 2, J²=−I determines its sign (A^mB^n has positive diagonal entries), and 2^m3^n=1 iff m=n=0. Thus D is isomorphic to Z²⋊C₄ (generator of C₄ acts by inversion; its square acts trivially). It is nonabelian, nonfree and not virtually free, since it contains Z².

This gives an exact all-word NIU certificate: for k even the normal form is diagonal semisimple; for k odd it has trace 0, determinant 1 and square −I. So no nonidentity element is unipotent.

D is nondiscrete at every individual place:
* Real: the subgroup Z log 2 + Z log 3 is dense in R by irrationality of log2/log3, so nontrivial A^m B^n approach I.
* Finite ℓ: at least one of 2,3 is an ℓ-adic unit of infinite multiplicative order. Powers approach 1 along a sequence of integers tending to infinity (e.g. choose increasing powers divisible by the order mod each ℓ^k). These give nontrivial elements approaching I.

The faithful representation's component is compact-dense. On its natural open where A has distinct eigenvalues, diagonalize A and B simultaneously. J inverts A and B and is antidiagonal (since A is noncentral), so all such representations are parametrized by simultaneous conjugation of
    diag(s,s⁻¹), diag(t,t⁻¹), [[0,u],[-u⁻¹,0]],
with (s,t,u)∈(C*)³, s≠±1. The irreducible parameter variety SL₂×(C*)³ has a Zariski-dense compact subset SU(2)×(unit circles)³, whose image consists of compact representations. Thus the natural open and its component have dense compact points.

**Limitation:** D lies in the normalizer of the split torus and is not Zariski dense. This is a baseline only, not a genuine nonsolvable Springer candidate. Its faithful rational all-word certificate cannot survive arbitrary conjugate-torus adjunctions.

## 2. Elementary obstruction to shared endpoints in a conjugate-torus construction

For any NIU subgroup K≤SL₂(Q) containing a noncentral split semisimple element, two semisimple split tori represented in K cannot share exactly one fixed point of P¹(Q). Indeed choose noncentral elements a,b with different fixed-line pairs but one common line. They are simultaneously triangularizable over Q, so [a,b] has diagonal entries 1,1. It is nonidentity since the centralizer of a is its torus and b has a different fixed pair. Thus [a,b] is a forbidden nonidentity unipotent.

In particular if A is the diagonal split torus subgroup, for every g∈K, either g normalizes its fixed-line pair {0,∞}, or the pair g{0,∞} is disjoint from {0,∞}. Any rational g with a zero entry but not monomial violates this condition. This rules out many naive adjoining matrices immediately.

For two rank-two split tori with disjoint endpoint pairs, ordinary one-place Schottky ping-pong still fails: in each local action the torus itself contains sequences of nonidentity elements tending to I, so its action cannot uniformly send the complement of a prescribed proper neighborhood into the corresponding proper attracting domain. In a product of trees, each syllable may translate one coordinate while fixing or nearly fixing the other; a proof of no backtracking in each factor cannot be obtained merely by separating apartments. No actual all-word nonabelian combination certificate is asserted here.

## 3. Conditional obstruction for any Zariski-dense all-local-indiscrete rational NIU group

**Proposition (conditional on Greenberg–Shalom).** Suppose K≤SL₂(Q) is finitely generated, Zariski dense, and NIU. Then K is discrete at some individual place. In particular a genuine nonsolvable example satisfying the task's all-local-indiscrete condition would yield a counterexample to the Greenberg–Shalom hypothesis.

### Step 1: minimal discrete subproduct

Finite generation gives K⊂SL₂(Z[1/S]) for a finite prime set S. Its diagonal embedding in SL₂(R)×∏_{p∈S}SL₂(Q_p) is discrete: a small neighborhood of the identity that is p-integral at all finite factors forces integral rational entries, then the real small neighborhood forces the identity. Projectivize to the adjoint factors PGL₂; the finite central kernel does not affect discreteness.

Choose a minimal nonempty set T of factors on which the diagonal image Γ of K is discrete. If no single place is discrete, |T|≥2 and at least one factor is nonarchimedean. Every proper subproduct projection is indiscrete by minimality. The projection at every individual place is Zariski dense over its local field: K is rational and Q-Zariski dense, and extension of scalars preserves Zariski density of rational points (a polynomial over the local field vanishing on K can be expanded in a finite Q-basis of its coefficient span). There is only one factor of each residue characteristic in T. Thus Γ is irreducible precisely in the sense of Definition 2.7 of [Brody–Fisher–Mj–van Limbeek, Greenberg–Shalom's commensurator hypothesis and applications, arXiv:2308.07785](https://arxiv.org/pdf/2308.07785).

**Important scope check.** Their Proposition 3.1 says that, assuming GS, *any discrete irreducible subgroup* of such a product with ≥2 factors and at least one nonarchimedean factor is an irreducible lattice. It does not assume that Γ itself has dense commensurator. Its proof instead takes the intersection with a maximal compact open in the nonarchimedean factors; the resulting subgroup projects discretely to a remaining factor and has dense commensurator by their Lemma 2.11; GS applies to that slice, and their Lemma A.18 promotes Γ to a lattice. This is why arbitrary fg K in our minimal discrete product is covered conditionally, rather than only K commensurated by a larger dense H.

### Step 2: omitted places must be bounded

Once Γ is a higher-total-rank irreducible lattice in the T-product, Margulis superrigidity for lattices in products of local semisimple groups applies. If K had unbounded projection into some omitted place v, its map from Γ to PGL₂(Q_v) would be unbounded and Zariski dense, hence (after finite-index restriction and the usual harmless finite-center/compact-centralizer adjustments) extend to a continuous homomorphism from the T-product. The factor fields are pairwise distinct and do not include v. No such nontrivial continuous homomorphism exists on their PSL₂ subgroups:

* A connected real factor has trivial image in a totally disconnected nonarchimedean target.
* For distinct primes p and q, restrict to a compact open pro-p subgroup of PSL₂(Q_p). Its compact image in PGL₂(Q_q) is pro-p; intersect with an open pro-q target subgroup. The intersection is both pro-p and pro-q, hence trivial. The kernel is therefore open, so simplicity of PSL₂(Q_p) makes the whole homomorphism trivial.
* A compact open pro-p group mapped continuously to a real Lie group has finite image (a compact totally disconnected closed Lie subgroup is finite, or use the no-small-subgroups property). Again the kernel is open and the simple source forces triviality.

The whole product homomorphism must be trivial on each simple factor, contradictory to unbounded dense image. Hence omitted places are bounded. In particular the real place is in T, because the real closure of a Zariski-dense K cannot be compact (a real compact subgroup is conjugate into SO₂).

### Step 3: patch bounded omitted places to a rational lattice

Let P be the finite primes in T. For each prime outside P the bounded K-image preserves a Z_p-lattice in Q_p². This follows by taking the Z_p-span of the orbit of the standard lattice, bounded and containing that lattice. At almost every prime the standard lattice already works. Patch these lattices: the intersection
    L={v∈Q² : v lies in the chosen local lattice at every p∉P}
is a free rank-two Z[1/P]-module, being bounded between two rational scalar multiples of the standard module and because Z[1/P] is a PID. It spans Q² and is K-invariant. A rational basis of L conjugates K into SL₂(Z[1/P]).

Both this conjugate of K (by Step 1) and the full SL₂(Z[1/P]) are lattices in the same real/p-adic T-product, taking finite centers or adjoint images as necessary. Inclusion of lattices gives finite index. Thus K contains a nontrivial power of a conjugate of E(1)=[[1,1],[0,1]], contradicting NIU. ∎

This conditional theorem does not prove GS and does not solve the construction request unconditionally. It explains why a Zariski-dense model nondiscrete at every place is already a substantial research breakthrough, irrespective of the stronger Springer representation-uniqueness requirement.

## 4. Literature candidate and limits

The cited BFMvL paper discusses the Long–Reid rational once-cone torus orbifold group, with a surface subgroup of index four, conjectured from computations to act discretely on T₂×T₃. See their Corollaries 3.2–3.3 and the following historical notes; they explicitly note that proven discrete irreducibility there would disprove GS. [Richard Schwartz's detailed exploratory report](https://www.math.brown.edu/reschwar/MathNotes/longreid.pdf) describes the candidate and its geometry. Its real representation is a discrete Fuchsian one (so it is not our all-local-indiscrete model); finite-product properness remains a separate conjectural issue. A bounded search through words is not a certificate.

The finite-product properness idea is nevertheless useful: a torsion-free rational subgroup acting properly on a product of all relevant p-adic trees cannot contain a nonidentity unipotent, since each unipotent fixes a vertex of every individual p-adic tree and hence fixes a product vertex, contradicting a finite stabilizer. But no suitable Zariski-dense torsion-free rational group with the required product action and every individual projection nondiscrete has been constructed here.

No full Springer counterexample or unconditional nonsolvable model is claimed.

### A simple explicit cross-ratio obstruction

Suppose K contains the diagonal matrices D(t)=diag(t,t⁻¹) for t in a multiplicative subgroup M≤Q*. Let g=[[a,b],[c,d]]∈K with all entries nonzero. If bc/(ad)=t² for some t∈M, then
    g D(t) g⁻¹ = [[ad t−bc/t, ab(1/t−t)], [cd(t−1/t), ad/t−bc t]].
Its upper-left entry vanishes. The determinant identity ad−bc=1 gives t²≠1, so both offdiagonal entries are nonzero. Its lower-right entry cannot vanish: that would imply (ad)²=(bc)², and since ad≠bc it would give bc=−ad and hence t²=−1, impossible over Q. Thus this matrix is nonmonomial with one zero entry, and by §2 K contains a nontrivial unipotent. Equivalently the cross ratio bc/ad of any nonnormalizer matrix of a NIU K must avoid the squares of the diagonal parameter subgroup M. In particular candidate rational combinations for M=<p,q> whose cross ratio is a positive even-exponent p,q unit are ruled out without word search. This necessary obstruction is not sufficient for NIU; other words can introduce a zero entry or a parabolic even when the initial cross ratio passes the test.

### Rank-two split subgroup corollary

Any rank-two subgroup of a rational split torus is already nondiscrete at every place: at real infinity pass to positive diagonal parameters, whose logarithms are Q-linearly independent for two multiplicatively independent generators and hence generate a dense additive subgroup of R; at a finite p the valuation homomorphism Z²→Z has a nonzero kernel, and a nontrivial unit in that kernel has powers approaching 1. Therefore under GS the preceding conditional proposition implies that any finitely generated Zariski-dense subgroup of SL₂(Q) containing a rank-two rational split torus subgroup contains a nonidentity unipotent. The requested combination of two such tori would be a counterexample to this conditional conclusion if it could be certified NIU. This is not an unconditional theorem about such combinations.
