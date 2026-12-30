# Degree 20: the p=5 residue-cluster partition

**Result:** combining the exact p=5 reduction with the published root-count
and multiplicity bounds reduces the possible degree-20 root-multiplicity
profiles from 276 to **236**. This is a necessary condition, not an
exclusion of the remaining profiles.

## 1. The three p=5 reductions

The p=5 transfer and exact degree-four classification give
\[
\bar f(X)=U(X^5),
\]
where \(U\) is one of
\[
\begin{aligned}
U_1(T)&=T(T-1)^2(T-2),\\
U_2(T)&=T(T-1)(T-3)^2,\\
U_3(T)&=T^2(T-1)(T+1).
\end{aligned}
\]
These are the three Hasse–CA degree-four polynomials over \(\mathbb F_5\)
with the normalized distinct roots 0 and 1. Each has three distinct roots,
with multiplicity multiset \(\{2,1,1\}\).

For every \(a\in\mathbb F_5\), \(X^5-a=(X-a)^5\). Therefore
\(U(X^5)\) has exactly three distinct residue roots, with multiplicities
\[
\boxed{5,\ 10,\ 5}.
\]
This is true for all three possibilities \(U_1,U_2,U_3\); the residue
carrying multiplicity 10 changes, but the multiset of residue
multiplicities does not.

The p=5 classification is recorded in the main research note
degree20_p5_low_multiplicity.md and is reproducible by its exact
\(\mathbb F_5\) resultant/Groebner-basis computation. The transfer step is
Jandhyala, arXiv:2612.04894v1, Lemma 2.2 and the degree-20 p=5 reduction.

## 2. Why the original multiplicities partition into 5, 10, 5

The transfer setup chooses a p-adic place and a normalization in which all
roots are integral. To justify using a p-adic place, first reduce a
hypothetical counterexample to algebraic coefficients: the polynomial and
its chosen derivative-witness equations are a finite system of polynomial
equations over \(\mathbb Q\). On a chart where a specified non-leading
coefficient is nonzero, encode that nonvanishing by an inverse variable.
Nonemptiness over an algebraically closed characteristic-zero field then
implies nonemptiness over \(\overline{\mathbb Q}\), by faithful flatness and
the Nullstellensatz. Thus a counterexample, if one exists, may be taken over
\(\overline{\mathbb Q}\), and a place above 5 can be chosen.

Write the characteristic-zero roots, counted with multiplicity, as
\(\alpha_1,\ldots,\alpha_{20}\). Their reductions satisfy
\[
\bar f(X)=\prod_{i=1}^{20}(X-\bar\alpha_i).
\]
Since \(\bar f\) has exactly three residue roots of multiplicities 5, 10,
and 5, the original root multiplicities can be partitioned into three
groups whose sums are respectively 5, 10, and 5: each group consists of
the roots reducing to one of those residue classes.

Thus a degree-20 CA counterexample must have a multiplicity profile
\((m_1,\ldots,m_r)\) that admits two disjoint submultisets summing to 5;
the remaining parts then sum to 10.

This is stronger than merely requiring each part to be at most 6 and
\(r\geq5\). It is independent of the order-one repeated-root condition
and of the choice of which four roots form a minimal recycling set.

## 3. Exact profile count

The constraints are:

- \(\sum_i m_i=20\);
- \(1\leq m_i\leq6\), by Jandhyala's degree-20 Theorem B;
- \(r\geq5\), by Laterveer–Ounaïes' five-distinct-roots theorem;
- the parts can be partitioned into bins of sums \(5,10,5\), by the p=5
  residue-cluster argument above.

The exact counts are:

| Maximum part | Five-root profiles | p=5-compatible |
|---:|---:|---:|
| 2 | 10 | 9 |
| 3 | 33 | 31 |
| 4 | 64 | 55 |
| 5 | 83 | 81 |
| 6 | 86 | 60 |
| **Total** | **276** | **236** |

So 40 of the 276 profiles are impossible already from the residue-cluster
partition. In particular, two roots of multiplicity 6 cannot occur:
a mass-5 bin cannot contain a part 6, while the mass-10 bin cannot contain
two such parts. The full dynamic-programming test also excludes profiles
without two disjoint 5-sums even when they contain at most one 6.

The implementation is degree20_profiles.py;
test_degree20_profiles.py checks the exact counts and the subset-sum
criterion.

Counting root-level cluster assignments (equal multiplicity parts at
different positions are treated as distinct roots, while the two mass-5
clusters are unordered) gives **19,050,219** unmarked 5/10/5 partitions
across the 236 profiles. Exactly ten profiles have a unique such partition:

- (6, 5, 5, 3, 1)
- (6, 5, 5, 2, 2)
- (6, 5, 5, 2, 1, 1)
- (6, 5, 5, 1, 1, 1, 1)
- (6, 5, 4, 3, 2)
- (5, 5, 4, 4, 2)
- (5, 5, 4, 3, 3)
- (5, 5, 4, 2, 2, 2)
- (5, 5, 3, 3, 3, 1)
- (5, 5, 2, 2, 2, 2, 2)

This is a count of residue-cluster partitions, not of derivative-witness
assignments or of CA polynomials. It is a concrete finite input for the
marked-incidence search described below.

## 4. The next, sharper constraint

The p=5 Hasse-derivative gcds also mark the residue class of the witnesses
for the three original derivative orders 5, 10, and 15:

- orders 5 and 15 have witnesses reducing to the residue class of total
  multiplicity 10;
- order 10 has a witness reducing to one of the two residue classes of
  total multiplicity 5.

This holds for \(U_1,U_2,U_3\): in each case the gcds for \(H_1,H_3\)
are supported on the double-root residue, while the gcd for \(H_2\) is
supported on the two simple-root residues.

Massri's degree-20 theorem excludes recycling sets of at most three
roots, so a hypothetical counterexample has a minimal recycling set
\(R\) of exactly four roots. The p=5 reduction forces the witnesses for
orders 5 and 15 to lie in the mass-10 cluster (possibly the same root,
possibly different roots), and the witness for order 10 to lie in one of
the mass-5 clusters. The order-1 witness must be a repeated root; the
order-19 witness is the centroid of the roots.

The next useful enumeration is therefore over *marked* residue-cluster
incidence patterns for these five distinguished witness positions, subject
to \(|R|=4\), rather than over unmarked integer partitions. Minimality is
stronger than merely choosing one witness per order: each of the four roots
in \(R\) must be the unique member of \(R\) witnessing at least one
derivative order. A search that only chooses one label per order and uses
all four labels is a necessary overcount, not a minimality certificate; the
actual common-root incidence sets or an explicit essentiality certificate
must be retained. The marked cases can then be combined with the p=17 and
p=19 constraints. No such combined exclusion is claimed yet.

## References

- V. Jandhyala, *Root multiplicities of hypothetical Casas–Alvero
  counterexamples: degree twenty and the degrees \(8p^a\)*,
  arXiv:2612.04894v1 (2026), Lemma 2.2 and Theorem B:
  https://arxiv.org/abs/2612.04894
- R. Laterveer and M. Ounaïes, *Constraints on hypothetical
  counterexamples to the Casas–Alvero conjecture* (2012), Theorem 13:
  https://arxiv.org/abs/1204.0450
