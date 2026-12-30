# A nondiscrete Hausdorff group topology on PSL₂(Q) with discrete rational roots

This is a counterexample to the proposed general-topology lemma that all
nondiscrete Hausdorff group topologies on PSL₂(Q) induce nondiscrete
topologies on rational root subgroups. It is NOT a Schlichting completion
or a counterexample to the tame Shalom–Willis conjecture: local
precompactness/nonarchimedeanness is not established.

Use G=PSL₂(Q) and T(g)=tr(g̃)². The mixed-word theorem in
`springer-1979-agent-literature4-mixed-word-extraction-obstruction.md`
proves: if a one-variable mixed word w∈G*⟨x⟩ satisfies w(1)=1 and
T(w(x))=4 identically, then w is the trivial free-product word.
For otherwise the cyclically reduced variable-containing word has
nonconstant squared trace by the generic leading-projector argument.
In particular a nontrivial such w has a proper algebraic exceptional
locus T(w(x))=4.

## 1. Select a sequence by bounded mixed-word avoidance

Enumerate G bijectively as h₁,h₂,…, with identity h₁. Inductively choose
distinct nonidentity elements g₁,g₂,… so that the following property
holds at stage n:

Every product of factors h_a g_i^ε h_a⁻¹ (ε=±1), where 1≤i≤n and
each factor is assigned a DISTINCT positive integer slot j satisfying
i≥max(a,j), has value either 1 or squared trace unequal to 4.

For each n there are finitely many patterns: at most n factors, all
slots and conjugator labels ≤n, all sequence indices ≤n. Assume the
property for n−1. For a pattern whose largest index is n, replace all
occurrences of g_n by one variable x. Evaluating x=1 leaves a pattern
of earlier factors satisfying the same slot constraints, so its value
is either 1 or not trace-squared 4. In the latter case the exceptional
locus T(w(x))=4 is proper because it misses x=1. In the former case,
either w is the trivial free-product word (and always gives 1), or
the mixed-word theorem makes the exceptional locus proper. In all
nontrivial cases avoid that proper algebraic subset. Also avoid the
finitely many prior choices and 1. Rational points are Zariski dense in
the irreducible algebraic group PSL₂, so there is a rational choice
g_n avoiding the finite union. This proves the induction, with the
empty pattern interpreted as 1.

## 2. Explicit group topology making the sequence converge

For each function Φ:N_{>0}×G→N_{>0} set
A_{Φ,j}=⋃_{h∈G} h({1}∪{g_i,g_i⁻¹:i≥Φ(j,h)})h⁻¹.
Let U(Φ) be the union, over m≥1 and permutations π of {1,…,m}, of
A_{Φ,π(1)}⋯A_{Φ,π(m)}. In other words one may take a finite product in
any order with distinct slots, filling unused slots with 1.

These sets form an identity-neighborhood basis of a group topology:
they contain 1 and are symmetric; the pointwise maximum of two Φ
gives a subset of both; choosing Ψ(j,h)≥max(Φ(2j−1,h),Φ(2j,h))
gives U(Ψ)²⊂U(Φ) by assigning odd slots to the first product and even
slots to the second; conjugation by k is handled by replacing Φ(j,h)
with Φ(j,kh). The standard group neighborhood-base construction
then gives a topology (allowing neighborhoods that are not themselves
open). This is the familiar finest-type topology associated with a
T-sequence, but these direct checks suffice.

For Φ₀(j,h_a)=max(j,a), the induction proves U(Φ₀) contains no
nonidentity element with squared trace 4. On the other hand g_n→1,
since every U(Φ) contains all g_n for n sufficiently large via slot 1
and conjugator 1. Thus the topology is not discrete.

The intersection of all identity neighborhoods is a normal subgroup.
It cannot be G because U(Φ₀) excludes E(1). Simplicity of PSL₂(Q) forces
that intersection to be trivial, so the constructed group topology
is Hausdorff. Each rational root subgroup is discrete in its subspace
topology, since U(Φ₀) meets it only at 1. A discrete subgroup of a
Hausdorff topological group is closed: choose a small symmetric
identity neighborhood W such that W² meets the subgroup only at 1;
each translate of W meets the subgroup in at most one point, which
then rules out any additional closure point by Hausdorffness.

One may take a coarser metrizable topology retaining this property:
since G is countable, recursively select a countable decreasing
family of U(Φ) starting inside U(Φ₀), closed cofinally under the
square-root and conjugation requirements for the first n elements.
The same base axioms and simplicity give a first-countable Hausdorff
group topology; the Birkhoff–Kakutani theorem makes it metrizable.
The sequence still converges and all rational roots remain discrete.

## 3. Exact scope and literature

Dikranjan–Khass–Bazigaran, *Atomic topological groups*, 2018
([primary PDF](https://www.advgrouptheory.com/journal/Volumes/6/Dikranjan%2C%20Khass%2C%20Bazigaran%20-%20Atomic%20topological%20groups.pdf)),
give incomparable minimal topologies from local fields on PSL₂(Q).
They do not classify every Hausdorff topology. The relative key
subgroup literature ([arXiv:2309.06785](https://arxiv.org/abs/2309.06785))
provides results for unitriangular and several local-field matrix
groups, but does not give an arbitrary-topology theorem contradicting
the construction above. No priority or novelty claim is made.

If a topology were induced from any finite product of local fields
(or the finite adeles), rational root groups would be nondiscrete,
e.g. suitable integer multiples tending simultaneously to the
finite-place zero, or rational approximation via primes outside a
finite set when an archimedean place is included. The topology above
is not such a matrix topology. It is not proved nonarchimedean,
locally precompact, or to possess a compact-open completion. In
particular the slot constraints bound arbitrary words by their largest
sequence index; they do NOT give subgroups excluding unipotents,
because arbitrary powers/repetitions with fixed indices need not
satisfy the distinct-slot condition. Therefore this countermodel
does not provide the specific tdlc completion required in the
full-commensurator branch, nor any Springer group H.

## 4. Stronger nonarchimedean counterexample from an existing action

The earlier `springer-1979-agent-literature4-primitive-root-free-actions.md`
note, using Fima–Le Maître–Moon–Stalder, [arXiv:2003.11116](https://arxiv.org/abs/2003.11116),
Theorem 6.4 and the rational p-tree amalgam, already gives a faithful
highly transitive G-action on a countably infinite set Ω whose point
stabilizer acts freely on the p-tree. Every rational root element is
p-elliptic, so all nonidentity root elements act without fixed points
on Ω. The induced permutation topology on G is Hausdorff,
nonarchimedean and nondiscrete: finite tuple stabilizers are open and
act transitively on the infinite remaining set by high transitivity,
so none is trivial. A single point stabilizer meets every root group
only at identity, making them discrete and hence closed. The completion
is the full Sym(Ω) with pointwise topology, since high transitivity
is exactly density there. It is not locally compact: no pointwise
stabilizer of a finite set is relatively compact (its orbit on any
other point is infinite, whereas compact subgroups of a discrete
permutation action have finite orbits). Thus there is even a
NONARCHIMEDEAN counterexample to the general group-topology assertion,
but it does not have a locally compact completion. The locally
precompact/finite-suborbit condition is essential.
