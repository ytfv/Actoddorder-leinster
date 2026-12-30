# McKay–Serre 15.57 and local closure audit (Dec 30)

The user identified that the no-finite-quotient rational subgroup question
is precisely McKay–Serre, Kourovka 15.57. This is confirmed in the
[21st Kourovka Notebook, p. 94](https://kourovkanotebookorg.wordpress.com/wp-content/uploads/2026/12/21tkt-2.pdf#page=94).
The archive of Problem 16.58 discusses a related reduction, but 19.79 asks
for a quotient rather than faithfulness of the original representation.
The image \(H\) of the degree-two irreducible representation inherits
no finite quotients and uniqueness of irreducibles in each dimension;
the original \(G\) need not itself embed. See the existing Lean reduction
and mathematical quaternion descent.

## Unconditional local density for the general McKay–Serre hypotheses

Suppose \(H\leq\mathrm{SL}_2(\mathbb Q)\) is Zariski dense and has no
nontrivial finite quotient. No representation-uniqueness hypothesis is
needed for the following proof of local nondiscreteness.

**Uniform bound on finite subgroups.** Every finite subgroup \(F\) of
\(\mathrm{SL}_2(\mathbb Q)\) preserves the full lattice
\(\sum_{g\in F}g\mathbb Z^2\). In a lattice basis it lies in
\(\mathrm{SL}_2(\mathbb Z)\). Reduction modulo 3 is injective on \(F\),
since the principal level-three congruence subgroup is torsion-free
(Minkowski's lemma). Hence \(|F|\le 24\). A common multiple of all
possible finite subgroup orders is \(M=24!\).

**A graph-of-groups lemma.** A nontrivial fundamental group of a connected,
possibly infinite graph of finite groups whose vertex-group orders all
divide \(M\) has a nontrivial finite quotient. To see this, represent each
vertex group \(A\) on an \(M\)-element set by \(M/|A|\) disjoint copies of
its regular action. Restriction along any edge embedding of \(D\) gives
\(M/|D|\) copies of the regular action of \(D\); the two restrictions
are conjugate in the symmetric group of the set. Choose a spanning tree
and a root. Successively conjugate the vertex actions along tree edges to
make the restricted edge maps equal. For non-tree edges choose the
stable-letter permutation implementing the required conjugation. This
constructs a homomorphism to \(S_M\) extending an injective action on each
vertex group. If some vertex group is nontrivial, it is a nontrivial
finite image. If all vertices are trivial, the group is free on the
non-tree edges, and a nontrivial such free group maps onto \(C_2\).

If \(H\) were discrete in \(\mathrm{SL}_2(\mathbb Q_p)\), the action on
the Bruhat–Tits tree preserves vertex types (no inversions). Stabilizers
are intersections with compact open subgroups, hence finite and
uniformly bounded as above. Bass–Serre theory contradicts the absence
of finite quotients. Thus the image is nondiscrete at every finite place.

At the real place, if \(H\) is discrete, its projective quotient is a
nontrivial discrete Fuchsian group. If finitely generated it is residually
finite by linearity. Otherwise its noncompact quotient orbifold has
fundamental group a free product of cyclic groups and a free group;
there is again a nontrivial finite quotient. Pulling back gives one of
\(H\). Thus the real image is nondiscrete also.

At each place the nondiscrete closure has positive-dimensional Lie algebra.
The Lie algebra is invariant under \(\operatorname{Ad}H\); Zariski density
and simplicity of \(\mathfrak{sl}_2\) make it the entire Lie algebra.
The closure is open. At infinity connectedness yields full density.
At \(p\), boundedness would give a compact closure and a nontrivial
finite quotient by reduction, so the open closure is unbounded.
The standard Cartan/congruence argument gives all of
\(\mathrm{SL}_2(\mathbb Q_p)\): an open subgroup contains a principal
congruence subgroup, and unbounded Cartan conjugations of it give an
entire one-sided root group after passage to a compact-factor subsequence;
conjugating the opposite sufficiently small root group obtains the other
full root group. The two generate \(\mathrm{SL}_2(\mathbb Q_p)\).

Thus local density holds under McKay–Serre alone. This replaces the
earlier finite-stage trace-pinning input for local nondiscreteness.
**It does not establish simultaneous restricted-product density.**
Closed discrete subgroups of products can have dense projections
without being dense in the product (the standard S-arithmetic lattice
is an example). Applying topological Goursat without surjectivity is
not valid.

## Conditional single-place Greenberg–Shalom route

Take a minimal finite prime set \(T\) with the intersection
\(\Gamma_T=H\cap\mathrm{SL}_2(\mathbb Z[1/p:p\in T])\) infinite.
Such a set exists by taking denominators of an infinite-order element.
The surrounding localized integral subgroup is commensurated by every
rational matrix, by clearing denominators of the matrix and inverse.
Intersecting shows \(H\) commensurates \(\Gamma_T\). The positive
dimensional identity component of its Zariski closure is normalized
by \(H\), so simplicity gives Zariski density of \(\Gamma_T\).

If \(T=\varnothing\), this is discrete in the real factor. The
single-place Greenberg–Shalom hypothesis implies it is a lattice,
hence finite index in \(\mathrm{SL}_2(\mathbb Z)\).
This supplies upper and lower integral shears of some common positive
multiple \(m\). The user's adelic index argument now works: the
finite-adelic closure contains one-place integral root groups by CRT;
each one-place intersection is normalized by the dense local projection
of \(H\), hence equals the local group. Finite-support elements are dense
in the restricted product. Then
\(\mathrm{SL}_2(\mathbb Q)=H\mathrm{SL}_2(\mathbb Z)\), and the usual
coset bijection gives equality of indices. Since the divisible
additive rational shear groups generate \(\mathrm{SL}_2(\mathbb Q)\),
it has no proper finite-index subgroup. Thus \(H\) is the full group.

If \(T\ne\varnothing\), choose \(p\in T\).
The equality
\(\Gamma_T\cap\mathrm{SL}_2(\mathbb Z_p)=\Gamma_{T\setminus\{p\}}\)
and minimality imply \(\Gamma_T\) is discrete in \(\mathrm{SL}_2(\mathbb Q_p)\).
Single-place Greenberg–Shalom would make it a lattice there,
since \(H\) commensurates it and is locally dense. This is impossible
by [Bader–Furman–Shaker, Theorem C](https://arxiv.org/pdf/math/0605276):
the real projective action of \(H\) on the circle restricts to a
non-elementary action of the Zariski-dense \(\Gamma_T\), so commensurator
superrigidity would give a continuous epimorphism from
\(\mathrm{SL}_2(\mathbb Q_p)\) to \(\mathrm{PSL}_2(\mathbb R)\).
There is no such epimorphism (small compact open subgroups map
trivially by the real Lie group no-small-subgroups property; topological
simplicity modulo center excludes a nontrivial discrete quotient).
This repairs the product argument without using simultaneous density.

## Wang theorem audit

[Wang, Arithmeticity of rational two-parabolic groups, Theorem 1.2](https://hexagonmath.org/pdf/2612.02352v1#page=3)
claims for \(J\le\mathrm{SL}_2(\mathbb Q)\) the equivalence of
real density plus a nonidentity unipotent, and rational conjugacy to
a congruence subgroup of \(\mathrm{SL}_2(\mathbb Z[1/p:p\in S])\)
for nonempty possibly infinite \(S\). The set \(S\) is exactly the
unbounded primes. All places are unbounded under the hypotheses
above, so its forward direction would settle the unipotent-containing
case. The [submission landing page](https://hexagonmath.org/2612.02352v1)
discloses no human understanding, and §20 reports Lean proofs
`PaperIV.Registry.dense_entrywise` and `dense_congruence`.
The [public source list](https://hexagonmath.org/src/2612.02352v1/files)
shows only main.tex, not the advertised companion Lean project.
The DOI/peer review and independent verification remain unavailable.
Do not silently import this as a proved theorem. The no-unipotent case
is outside its statement.

These arguments are rigorous mathematical reductions, with external
standard theorems as specified, not a completed proof of 15.57 or 19.79.
