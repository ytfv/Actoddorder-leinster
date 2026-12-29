# Degree 20: support four with exactly three nonzero witnesses

**Status:** finite-field projective certificate scan in progress. The script and
CI matrix are committed, but the complete matrix must pass before this is
reported as an exclusion theorem.

## 1. Centroid-normalised supports

Use the reverse-indexed centred form
\[
f(x)=x^{20}+\sum_{m\in S}a_mx^{20-m}.
\]
The centroid-simple-root reduction in
[Degree20CentroidSimpleRoot.md](Degree20CentroidSimpleRoot.md), using
Jandhyala's Lemma 2.1 at \(p=19\), implies that the coefficient of \(x\)
is nonzero. Thus \(19\in S\). Every support-four set is therefore
\[
S=\{a,b,c,19\},\qquad 2\le a<b<c\le18,
\]
and there are \(\binom{17}{3}=680\) supports.

This reduction is conditional on the cited 19-adic integrality lemma. The scan
is a superset of the genuine support-four locus if the recurrence produces
any zero coefficient at an index in \(S\); no nonvanishing assumption is used.

## 2. Six witness assignments

For \(m\in S\), the Hasse derivative of order \(20-m\) is
\[
D^{[20-m]}f(x)
=\sum_{j=0}^{m}\binom{20-j}{m-j}a_jx^{m-j}.
\]
If \(\theta_m\) is its common-root witness, then
\[
a_m=-\sum_{j<m}\binom{20-j}{m-j}a_j\theta_m^{m-j}.
\tag{1}
\]
Since \(a_m\ne0\) in a genuine support, every witness is nonzero.

In the exactly-three-value case, scale the witness for the first support
index to \(1\), and call the other two values \(\lambda,\mu\). The remaining
three witnesses use \(1,\lambda,\mu\), with both \(\lambda,\mu\) occurring.
Swapping \(\lambda\) and \(\mu\) gives six canonical patterns:
\[
(\lambda,\mu,1),\ (\lambda,\mu,\lambda),\
(\lambda,\mu,\mu),\ (\lambda,1,\mu),\
(\lambda,\lambda,\mu),\ (1,\lambda,\mu).
\]
Thus there are \(680\cdot6=4,080\) support/pattern cases.

For each pattern, recurrence (1) determines the four coefficients as
integer polynomials in \(\lambda,\mu\). The three distinct witness values
must all be roots of \(f\). Writing
\[
G(z)=z^c+a_a z^{c-a}+a_bz^{c-b}+a_cz^{c-c}+a_{19}z^{c-19},
\qquad c=19,
\]
the necessary equations are
\[
G(1)=G(\lambda)=G(\mu)=0.
\tag{2}
\]
(Equivalently, \(f(z)=z^{20-c}G(z)\).)

## 3. Projective finite-field certificate

Homogenise the three integer equations in (2), separately to their total
degrees, in projective coordinates \([\lambda:\mu:t]\in\mathbb P^2\).
A characteristic-zero solution would give a point on this projective
intersection. Because projective space is proper over \(\mathbb Z\), a
nonempty generic fibre has a point in every special fibre. Therefore it is
enough to find one prime \(p\) for which the projective system has no point
over \(\overline{\mathbb F}_p\).

The certificate checks the two pieces of \(\mathbb P^2\):

1. On the affine chart \(t=1\), a common zero would force both
   \(\operatorname{Res}_\mu(G(1),G(\lambda))\) and
   \(\operatorname{Res}_\mu(G(1),G(\mu))\) to vanish at the same
   \(\lambda\). Their gcd in \(\mathbb F_p[\lambda]\) is checked to be \(1\).
2. On the line at infinity \(t=0\), the three leading homogeneous binary
   forms are checked to have no common point in \(\mathbb P^1\). On
   \(\lambda=1\), their gcd in \(\mathbb F_p[\mu]\) must be \(1\); the
   remaining point \([0:1]\) is checked separately.

These are exact finite-field computations. Unlike a reduction of affine
resultants alone, the projective check also rules out solutions that could
specialize to infinity. A single successful prime is a rigorous
characteristic-zero exclusion for that support/pattern.

## 4. Reproduction and status

The script
\`scripts/scan_degree20_support_four_three_witness.py\`
accepts \`--first-index a\` for \(a=2,\ldots,16\). The CI matrix runs one
job for each first index, covering all 680 supports and all 4,080 patterns.
Each job records the certificate prime in a CSV artifact.

No global conclusion is claimed until every matrix job passes. The separate
one-witness and two-witness scans are documented in
[Degree20SupportFourTwoWitness.md](Degree20SupportFourTwoWitness.md).
The exactly-four-distinct-witness case remains a separate target.
