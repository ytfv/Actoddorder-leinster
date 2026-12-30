# Fixed-product compact slices: omitted-prime support and uniform finite quotient obstruction

Date 30 Dec 2026. Two exact implications for the Greenberg–Shalom / minimal mixed discrete branch. They do not prove the slice is a lattice or furnish a universal exotic character. They sharpen the commensuration argument for the actual compact intersection of a finitely generated thin subgroup, and for fixed-support slices of a cofinal tower.

## 1. Uniform primewise index and inherited support

Let G <= SL2(Q), S a finite set of finite primes, K_p compact open in SL2(Q_p) for p in S, and
 A = {a in G : a_p in K_p for all p in S}.
Assume A is Zariski dense. For q notin S, put B=sum_(p in S) v_q(|K_p/P_p|), where P_p is any normal open pro-p subgroup of K_p. Then for EVERY h in G, with D_h=A intersect h^-1 A h,
 v_q([A:D_h]) <= B.
Indeed choose sufficiently deep open normal pro-p subgroups in K_p contained in K_p intersect h^-1 K_p h, and reduce A to the product of the resulting finite local quotients. The reduction kernel lies inside D_h; the q-parts of quotient orders are bounded by the fixed K_p/P_p orders. No generation or density of G or local joint projection needed.

A useful refinement of the common-power argument: if C is the compact closure of a representation rho(A), and P a normal open pro-q subgroup of C, every x in P has x^(q^B) in every C_h=closure(rho(D_h)). In fact [P:P intersect C_h] divides [C:C_h], which divides [A:D_h]. The pro-q group P acts continuously on its finite coset space of degree at most q^B; the orbit length under x is a q-power <=q^B. Thus q^B suffices, not the factorial previously used.

**Theorem.** For q notin S, A is bounded in SL2(Q_q) iff G is bounded there.
Proof of the nontrivial direction. Suppose natural A bounded; C compact and P normal open pro-q, naturally Zariski dense by finite index and density of A. The q^B-th powers of elements of P are Zariski dense (power map dominant on SL2 over algebraic closure, since regular semisimple elements admit roots). Therefore choose four such common powers forming a basis of M2(Q_q). Natural conjugation by h sends them into C for every h in G, since they belong to C_h and conjugation sends D_h into A. This bounds Ad(G) on a fixed matrix basis. Hence G bounded: the entries of adjoints acting on E12 and E21 include, up to sign, the squares of all four entries of a determinant-one matrix. Since G bounded implies A bounded, the equivalence follows.

In particular this support inheritance holds in arbitrary minimal mixed product slices whose complementary constraints are finite primes (choose the real factor for the slice when present). No full product density, saturated edge index, or GS conjecture is used. It holds for a fixed S uniformly as G varies through later stages, and also if G is all of H.

**Local closure refinement.** If the q-projection of G is dense in SL2(Q_q), for q outside S, the closure C_q of A is either discrete or the whole local group. Indeed h C_q h^-1 and C_q are commensurable closed groups, so Lie(C_q) is invariant under Ad(G), hence under full SL2(Q_q). The Lie algebra is either zero or all sl2 by simplicity. In the zero case C_q is discrete. Otherwise C_q is open, and support inheritance says it is unbounded. An open unbounded subgroup contains a hyperbolic matrix: choose finitely many matrices in its open identity neighborhood spanning M2(Q_q), then trace pairing with the basis would bound the whole subgroup if all traces were integral. A nonintegral-trace determinant-one matrix diagonalizes over Q_q with eigenvalue of nonzero valuation. The open subgroup contains small neighborhoods in its two opposite root groups; conjugation by all positive and negative powers of the hyperbolic matrix enlarges these to the whole root groups, which generate SL2(Q_q).

Only finitely many q outside S with dense G-projection can have discrete C_q. Choose one fixed infinite-order a in A (Zariski density gives such an element, since finite-order rational determinant-one traces are in a finite set). Discreteness of C_q implies that a has nonintegral q trace: otherwise its cyclic closure would be compact, by Cayley–Hamilton/trace recurrence bounding both positive and negative powers, contrary to the intersection of a compact and discrete subgroup being finite. The rational trace of a has only finitely many denominator primes. Thus a discrete slice of hypothetical H with full local density inherits unboundedness at EVERY omitted prime, and full density at all but finitely many omitted primes. If this slice itself is infinite-rank and discrete in its selected real or finite factor, this is a stronger necessary arithmetic profile, but not finite covolume.

## 2. Uniform obstruction to fixed-depth compact virtual types

The fixed-product setup gives more than stagewise boundedness in 6b83cdcf, because B does not grow with stage denominator support. Suppose we have finitely generated stages J<=H, and A_J=J intersect the same compact-open constraints at S, or a single A commensurated by all H given by that cut-out in H. Fix q outside S, elements b,c,g in the chosen A (or in all sufficiently late A_J), and integers k>=1 (k>=2 if q=2), N>=1, M>=1. Consider a representation rho:A_J->SL2(Z_q), or rho:A->SL2(Z_q), satisfying fixed pins

 rho(b)=I+q^k E12 mod q^(k+1),
 rho(c)=I+q^k E21 mod q^(k+1),
 rho(g) nonscalar mod q^N.

Suppose the virtual projective J-orbit is <=M. The root pins make rho strongly irreducible by the logarithm argument in f241d133. The virtual stabilizer I in J has index <=M, and unique projective intertwiners A_i in PGL2(Q_q) match all actual overlap D_i, with A_i A_j=A_ij (6b83cdcf). In particular g belongs to I and its intertwiner is [rho(g)].

Set e=q^B, t=q^(k+B), C0=2(k+B). Let C=closure rho(A_J) (or rho(A)); take P=C intersect principal congruence of depth k. Then rho(b),rho(c) in P. For every i in I the matrices rho(b)^e, rho(c)^e belong to C_i=closure rho(D_i) by the uniform common-power lemma. Therefore their conjugates by A_i are integral (projective matching differs by a scalar of determinant-square 1, hence +/-1). This holds for every i, including inverses, and also for the product.

Write
 U=(rho(b)^e-I)/t, V=(rho(c)^e-I)/t.
By the binomial formula at the chosen depth, U=E12 mod q and V=E21 mod q. Thus I,U,V,UV form a Z_q-basis of M2(Z_q), independent in reduction. Their images under Ad(A_i) have entries respectively bounded by 1, q^(k+B), q^(k+B), q^(2(k+B)). Consequently the adjoint matrices on the standard basis of M2 and their inverses have entries in q^(-C0) Z_q, with one constant independent of J and of the choice of rho. The induced representation R of J from I using these Ad matrices has degree D=4[J:I]<=4M and block-permutation matrices with the same uniform bound.

The module L0=sum_(j in J) R(j) Z_q^D is a J-stable full lattice satisfying Z_q^D subset L0 subset q^(-C0) Z_q^D. It is finitely generated/free as a submodule of a free finitely generated Z_q-module. Choose any lattice basis. Crucially R(g) is not identity modulo q^N on the original standard coordinates: at least the block for the I coset is Ad(rho(g)), and if an integral determinant-one A centralizes all E_ij modulo q^N then A is scalar modulo q^N. Indeed (Ad(A)E_ij-E_ij) A = A E_ij-E_ij A. Thus rho(g) nonscalar modulo q^N implies Ad(rho(g)) nonidentity there.

If g acted trivially on L0/q^(N+C0)L0, we would have
 (R(g)-I) Z_q^D subset q^(N+C0)L0 subset q^N Z_q^D,
 a contradiction. Hence the induced representation detects g in GL_D(Z/q^(N+C0)), and padding by identities gives a single fixed finite target GL_(4M)(Z/q^(N+C0)) independent of J and rho.

**Consequence.** If H has no nontrivial finite quotients, such fixed-depth bounded-orbit compact virtual types on fixed-product slices cannot exist cofinally, already without symmetric-power rigidity. Indeed cofinal homomorphisms from fg stages to one fixed finite group detecting a fixed g yield a global homomorphism detecting g, by the finite intersection property in the compact product of copies of that finite group indexed by H (all multiplication and nonidentity conditions closed). Contradiction.

This uniform argument also extends the finite trace-square congruence test f241d133 to the fixed-product slice setting: when a slice is free, the fixed opposite-root and nonscalar pins and tests at all precisions cannot succeed on every sufficiently late stage with bounded index stabilizer. The conclusion depends on fixed pin depths, fixed q outside S, and fixed S. It does NOT forbid compact types whose depths drift to infinity or whose fields/degrees/orbit bounds grow. It does show that a successful fixed-depth construction cannot arise merely from the commensurator geometry plus compact free-core assignments if a full quotient-free H exists. A semisimple algebraic detector with variable depths remains conceivable but is exactly the hard step, not a proof of lattice formation.

## 3. Limit of the GS attack

For a fixed minimal mixed product, the complementary compact intersection has the uniform primewise index property, inherits omitted-prime support, and under full local density is dense at all but finitely many omitted primes. These are exact commensuration consequences before any arithmeticity theorem. They neither imply that the slice is finitely generated nor that its discrete selected-place action has finite covolume; Greenberg–Shalom is precisely stronger. We have no proof that an arbitrary such infinite-rank slice supplies a bounded-orbit genuinely nonstandard character for cofinal stages. No universal unipotent or counterexample is claimed.
