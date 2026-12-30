# Virtual commutants, finite-dimensional extraction, and projective relative support

Status: new conditional exact reduction of a nonregular H-central trace to a proper projective-implementation subgroup of G. The hypothesis of virtual irreducibility is **not** established for every singular tail trace.

Work projectively G=PSL₂(Q) and Λ≤H Zariski dense integral, commensurated by all G, in the full-Comm branch. The Springer hypothesis gives no nontrivial finite-dimensional unitary representation of H: every prescribed nontrivial irreducible is an algebraic symmetric power of the defining rational representation, which is unbounded on the real-dense H. A finite-dimensional unitary representation is semisimple; thus it is trivial. In particular H has no nontrivial compact matrix group homomorphism, including projective unitary ones (use the adjoint representation of PU(n) on M_n).

## 1. A virtual-commutant factor obstruction from actual finite-dimensional uniqueness

Suppose σ is a factorial trace of H and let N=πσ(H)'' with faithful finite trace. Define
\[
D=\bigvee_{L\le_f\Lambda} (N\cap\pi_\sigma(L)'),
\]
where the union before weak closure is directed by intersection of finite-index subgroups. H normalizes D: hLh⁻¹ is commensurable with Λ, hence contains a finite-index subgroup of Λ. Moreover
\[
D^{\operatorname{Ad}\pi_\sigma(H)}\subset N\cap\pi_\sigma(H)'=Z(N)=\mathbb C.
\]
So this is a trace-preserving ergodic action on D.

The unitary representation of H on L²(D) by conjugation has no nontrivial finite-dimensional invariant subspace except the constants, by the just-noted finite-dimensional unitary uniqueness. Thus if D is nontrivial this action has weakly mixing orthogonal complement.

There is a useful precise obstruction for atomic summands. Any atom of Z(D) is a nonzero projection, has positive trace, and its H-orbit consists of pairwise orthogonal projections of equal positive trace, hence is finite. It must be fixed (H admits no nontrivial finite permutation action). By ergodicity it is 1. Consequently Z(D) either is scalar or is diffuse. If an atomic central summand were type I, it would be finite matrix algebra (D is finite); its automorphism group PU(n) is compact matricial, so the H-action is trivial. Ergodicity then forces D=C.

In particular a uniform finite dimension bound for the algebras \(N\cap\pi_\sigma(L)'\) forces D=C: dimensions are bounded integers in a directed system, take a maximal one, and inclusion into any common upper algebra of the same dimension is equality. No finite-dimensional virtual-commutant construction can produce a nontrivial H-action here. A nontrivial D must have genuinely infinite noncompact representation-theoretic behavior.

This also clarifies a limitation. H acts on the directed system by virtual commensurations and Λ itself acts locally through finite quotients on the union: replace each L by its finite-index normal core in Λ. But the corresponding H-orbit of a finite-dimensional algebra need not be finite. It is not legitimate to conclude that D is finite-dimensional or that the H-action is compact from the Λ-action alone.

## 2. Virtual irreducibility and an exact projective support subgroup

Let φ be a normalized H-central positive-definite function on G and put τ=φ|Λ. In the trace GNS von Neumann algebra A=πτ(Λ)'', impose the following additional condition:
\[
\tag{VI}
A\cap\pi_\tau(L)'=\mathbb C
\qquad\text{for every }L\le_f\Lambda.
\]
This is stronger than factoriality of τ. For example crossing from Λ to one finite-index subgroup may acquire a nontrivial finite-dimensional relative commutant even if A is a factor. Under (VI) A is necessarily a factor, by taking L=Λ.

Define a subset \(K_\tau\subset G\) of rational elements g for which there exist a unitary \(v_g\in A\) and a finite-index subgroup \(L_g\le\Lambda\) with \(gL_gg^{-1}\subset\Lambda\), such that
\[
\tag{*}
v_g\pi_\tau(\ell)v_g^*=\pi_\tau(g\ell g^{-1})\quad(\ell\in L_g).
\]
The set Kτ is a subgroup containing Λ. Indeed invert an implementation by using gL_gg⁻¹, which has finite index in Λ by global commensuration; for products gh, restrict to \(L_h\cap h^{-1}L_g h\), finite-index in Λ, and multiply the implementations. Any two implementing unitaries differ by a phase, since their quotient centralizes πτ of the intersection of the two witness subgroups, and (VI) applies. Thus there is a well-defined projective representation
\[
K_\tau\longrightarrow U(A)/\mathbb T,\quad g\mapsto[v_g].
\]
On Λ it equals its given representation modulo scalars. If τ is group-faithful (π injective), this projective representation is faithful: v_g scalar would imply \(g\ell g^{-1}=\ell\) on a Zariski-dense finite-index subgroup, forcing g=e projectively.

**Support lemma.** Under (VI), φ vanishes off Kτ.

Proof. Let π,v be the cyclic GNS representation of φ and W=closure span π(Λ)v, identified with L²(A). As in the earlier relative trace lemma, Λ-centrality supplies the commuting right Λ-action, and the compression \(T_g=P_W\pi(g)|_W\) belongs to the left algebra A. For \(k\in\Lambda\cap g\Lambda g^{-1}\),
\[
\pi_\tau(k)T_g=T_g\pi_\tau(g^{-1}kg).
\]
Hence T_g*T_g belongs to the commutant in A of πτ(Λ∩g⁻¹Λg), and T_gT_g* to the other finite-index relative commutant. By (VI) they are scalars. If T_g is nonzero both scalars are positive and equal by the finite trace; T_g is a nonzero scalar multiple of a unitary v_g implementing (*). Since φ(g)=〈T_g v,v〉, this proves the support assertion. QED.

Every g∈G with φ(g)≠0 belongs to Kτ, and for each λ∈Λ with τ(λ)≠0 its full H-conjugacy class does too. Thus Kτ contains Λ and the subgroup normally generated in H by all such λ. In fact whenever supports of φ are contained in Kτ the GNS representation is induced from Kτ: translated cyclic spans by distinct G/Kτ cosets are orthogonal by the support condition. This last point does not assert finite-dimensionality of the inducing representation.

## 3. Projective character rigidity proves Kτ proper for nonregular τ

If A is a nontrivial finite factor and Kτ=G, then in fact τ must be regular. This works without needing any lifting of the projective representation to an ordinary one.

Choose implementing unitaries v_g, with identity at g=e. On \(L^2(A)\otimes\overline{L^2(A)}\) let g act by left v_g tensor its conjugate. Cocycle phases cancel, so this is a genuine unitary representation of G. Its coefficient on the trace tensor vector is
\[
\Psi(g)=|\operatorname{tr}_A(v_g)|^2.
\]
It is a normalized positive-definite class function, since conjugation moves the projective v_g up to phase. By the Peterson–Thom character rigidity theorem for projective SL₂ over an infinite field, the only extreme traces on G are trivial and regular; hence Ψ = c·1+(1−c)δ_e with 0≤c≤1. See [Peterson–Thom, Character rigidity for special linear groups](https://arxiv.org/abs/1303.4007).

If c>0 then this tensor representation contains a nonzero invariant vector: the trace-vector cyclic representation of Ψ has a nonzero trivial component. Identifying the Hilbert tensor with Hilbert–Schmidt operators gives a nonzero compact operator commuting with the left projective v_g. Its positive absolute square yields a finite-dimensional invariant eigenspace E for the projective representation. The adjoint action on End(E) is an ordinary finite-dimensional unitary representation of G, necessarily trivial. Hence every left v_g acts as a scalar on E. Already E is invariant and reducing under πτ(Λ) (the v_λ differ by phase), so restriction to E is a normal nonzero finite-dimensional representation of A. The scalar action implies A=C, contrary to assumption. Therefore c=0, Ψ=δ_e. Restricting to Λ yields \(|\tau(\lambda)|^2=0\) for every λ≠e, proving τ=δ_e.

In a surviving nontrivial compact-tail block A≠C, since its Λ₀ restriction has no finite-dimensional subrepresentation by the previous bounded-rank expansion theorem. Thus under (VI), nonregularity implies
\[
\boxed{K_\tau<G.}
\]
This is an exact rational obstruction built from trace compression and the known character rigidity of **G itself**, not an unsupported use of that theorem on H or Λ.

## 4. Specialization to maximal NIU and the remaining gap

In the full-Comm maximal branch, recall H normal in the unique maximal NIU overgroup M and \(\langle H,gHg^{-1}\rangle=G\) for g∉M. If nonregular τ satisfies (VI) and the nonzero trace support normally generates H (as would hold if H were simple), then H≤Kτ. More generally assume H≤Kτ directly. If any g of Kτ were outside M, pair-generation would imply Kτ=G. Hence
\[
H\le K_\tau\le M,\qquad \operatorname{supp}\phi\subset M.
\]
In particular under these extra hypotheses a nonregular H-central ordinary tail trace would have an exact NIU support subgroup, rather than arbitrary rational support.

The available arguments for H show no finite-dimensional unitary types, and for compact tails exclude injective GNS factors. They do **not** establish (VI) from these facts, nor prove H simple or normal generation by a fixed nonzero trace value. Even the proper supported-subgroup conclusion would not by itself exclude arbitrary nonregular trace states supported on M. The proof therefore narrows the required infinite-dimensional information without resolving the Springer gap.
