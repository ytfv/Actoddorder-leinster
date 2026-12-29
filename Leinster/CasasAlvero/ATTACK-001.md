# Attack 001: three support terms with two witness roots

**Status:** exact bounded computation; no all-degree theorem yet.

**Target:** eliminate the first surviving support stratum in the Casas–Alvero problem when exactly two distinct nonzero roots witness the nonautomatic derivative conditions.

This note uses the reverse-indexed normal form from Marashdeh. It is equivalent to the coefficient convention in the parent \`README.md\`, with the index change \(m=d-j\). In Marashdeh's notation, the number of distinct nonzero recycled roots is \(t\); our target is \(t=2\) and support size \(3\). We use \(\lambda\), not \(t\), for the ratio of the two roots.

## 1. Centred support form

Over a characteristic-zero algebraically closed field, centre a monic degree-\(d\) hypothetical counterexample at the common root for the \((d-1)\)-st derivative. Write
\[
f(x)=x^d+\sum_{m\in S}a_mx^{d-m},
\qquad
S\subseteq\{2,\ldots,d-1\},
\qquad a_m\ne0\ (m\in S).
\]
Set \(a_0=1\) and \(a_j=0\) for \(j\notin S\cup\{0\}\). The absent \(x^{d-1}\) and constant terms are encoded by \(a_1=a_d=0\).

For the Hasse derivative of order \(d-m\),
\[
D^{[d-m]}f(x)
=\sum_{j=0}^{m}\binom{d-j}{m-j}a_jx^{m-j}.
\]
In particular,
\[
D^{[d-m]}f(0)=a_m.
\]
Thus if \(m\notin S\), the origin is already a common root of \(f\) and this derivative. Only the indices in \(S\) impose nonautomatic conditions. If \(m\in S\), then \(a_m\ne0\), so any common root witnessing this condition is nonzero.

The published support reductions are important here:

- The one-nonzero-witness case (all surviving conditions use the same nonzero root) is excluded in characteristic zero by the descent-set/MacMahon determinant argument in Marashdeh.
- The two-element support case \(|S|=2\) is excluded by Marashdeh's two-support theorem.

A hypothetical counterexample must therefore use at least three distinct recycled roots in a minimal witness set; one is the translated root \(0\), so at least two are nonzero. The support-size restriction gives \(|S|\ge3\). The first remaining support size is \(|S|=3\). For this note we address the subcase with exactly two distinct nonzero witness roots; this is \(t=2\) in Marashdeh's notation. The case of three distinct nonzero witness roots is **not** covered.

## 2. Triangular coefficient recurrence

Let
\[
S=\{a,b,c\},\qquad 2\le a<b<c\le d-1.
\]
For each \(m\in S\), choose a nonzero witness \(\theta_m\) satisfying
\(D^{[d-m]}f(\theta_m)=0\). The displayed Hasse-derivative formula gives the exact recurrence
\[
\boxed{\displaystyle
a_m=-\sum_{j<m}\binom{d-j}{m-j}a_j\theta_m^{m-j},
\qquad a_0=1,
}
\tag{1}
\]
where the sum only has contributions from earlier support indices and \(j=0\). This is triangular: once the witness values are fixed, it determines \(a_a,a_b,a_c\) in that order.

Suppose there are exactly two distinct witness roots. Rescale \(x\) so that the witness assigned to \(a\) is \(1\), and call the other witness \(\lambda\). Then \(\lambda\ne0,1\). Relabelling the two roots if needed, the three possible assignments are precisely
\[
(\theta_a,\theta_b,\theta_c)
=(1,1,\lambda),\quad (1,\lambda,1),\quad (1,\lambda,\lambda).
\tag{2}
\]
There are no other assignments after this normalization: the first support index uses the root normalized to \(1\), and at least one of the remaining two indices must use the other root.

Once (1) is applied, \(a_a,a_b,a_c\) are explicit polynomials in \(\lambda\) with integer coefficients.

## 3. The two root equations

Every witness is also a root of \(f\). Since the witnesses are nonzero, divide
\(f(z)=0\) by \(z^{d-c}\) and define
\[
G(z)=z^c+a_a z^{c-a}+a_bz^{c-b}+a_c.
\]
The two distinct witness values therefore force
\[
\Phi_1(\lambda):=G(1)=0,\qquad
\Phi_2(\lambda):=G(\lambda)=0.
\tag{3}
\]
For each fixed \(d,S\), and assignment in (2), both \(\Phi_1,\Phi_2\) lie in
\(\mathbb Z[\lambda]\). Consequently, a necessary condition for a polynomial in this
subcase is
\[
\gcd_{\mathbb Q[\lambda]}(\Phi_1,\Phi_2)\ne1.
\tag{4}
\]
This is an exact test over the algebraic closure: two univariate polynomials
over \(\mathbb Q\) have a common complex zero if and only if their gcd in
\(\mathbb Q[\lambda]\) has positive degree. It is not a numerical-root heuristic.

## 4. Exact bounded computation

The companion script
[\`scripts/scan_three_support_two_witness.py\`](scripts/scan_three_support_two_witness.py)
implements (1)–(4) using exact integer/rational polynomial arithmetic in
SymPy. It scans every triple
\[
2\le a<b<c\le d-1
\]
and all three assignments in (2).

Completed run (SymPy 1.14.0):

| Degree range | Support triples and assignments tested | Positive-degree gcds |
|---|---:|---:|
| \(5\le d\le24\) | 26,565 | 0 |

Thus, in degrees \(5\) through \(24\), no degree-\(d\) Casas–Alvero polynomial can have exactly three nonzero support coefficients and exactly two distinct nonzero witness roots. The implication follows because any such polynomial would produce a common complex zero in (3), contradicting the exact gcd computation.

The scan does **not** cover:
- support size \(3\) with three distinct nonzero witness roots;
- support size \(4\) or larger;
- degrees \(d\ge25\).

It is finite computational evidence only. It does not establish the conjecture, and the degree bound must not be extrapolated.

To reproduce:
\`\`\`bash
python -m pip install sympy==1.14.0
python Leinster/CasasAlvero/scripts/scan_three_support_two_witness.py --max-degree 24
\`\`\`

Expected summary:
\`\`\`text
degrees 5..24: checked 26565 witness assignments; nonconstant gcds: 0
\`\`\`

## 5. Exact modular-certificate extension

The SymPy scan above computes gcds directly in \(\mathbb Q[\lambda]\) through degree 24. A second implementation extends the finite range to degree 60 without symbolic rational-function gcds:
[scripts/scan_three_support_two_witness_modular.py](scripts/scan_three_support_two_witness_modular.py).

For each \((d,S)\) and each assignment in (2), the script constructs the two integer polynomials directly from the triangular recurrence (1), removes their integer contents, and searches a fixed list of primes. A prime \(p\) is accepted only if:
1. \(p\) divides neither leading coefficient; and
2. the gcd of the two reductions in \(\mathbb F_p[\lambda]\) has degree zero.

This is an exact certificate of coprimality over \(\mathbb Q\), not a heuristic. Indeed, if the primitive integer polynomials had a common nonconstant factor over \(\mathbb Q\), Gauss's lemma would give a primitive common factor in \(\mathbb Z[\lambda]\). Since \(p\) divides neither leading coefficient, that common factor retains its positive degree modulo \(p\), contradicting the computed modular gcd of 1. Cases for which the script finds no such prime are reported as *uncertified* and make the run fail.

Completed run:
- Degree range: \(5\le d\le60\).
- Support/assignment cases: \(3\sum_{d=5}^{60}\binom{d-2}{3}=3\binom{59}{4}=1{,}365{,}378\).
- Uncertified cases: 0.
- Largest certificate prime actually used: 67.

To reproduce with only the Python standard library:

~~~bash
python Leinster/CasasAlvero/scripts/scan_three_support_two_witness_modular.py --max-degree 60
~~~

This extends the exact finite evidence from degree 24 to degree 60. It still proves no uniform statement in \(d\): the prime certificate may depend on the support and assignment, and the argument has not been extended to arbitrary degree.

## 6. Exact next mathematical step

The next step is not to increase the degree cutoff blindly. It is to understand why (4) holds uniformly in \(d,a,b,c\), or to find an exceptional parameter pattern.

For each of the three assignments in (2), seek an explicit Bézout identity
\[
U_{d,a,b,c}(\lambda)\Phi_1(\lambda)
+V_{d,a,b,c}(\lambda)\Phi_2(\lambda)
=C_{d,a,b,c}\ne0,
\]
or a structured factor/resultant argument proving that the two polynomials are coprime for every
\(d\ge5\) and \(2\le a<b<c\le d-1\). A proof of this statement would eliminate the entire three-support/two-witness subcase in all degrees.

After that, the three-distinct-witness case for \(|S|=3\) remains the next unresolved stratum. Its normalized witness values are \(1,u,v\), and the three root equations give three polynomial constraints in \(u,v\). Any argument here must retain the conditions \(u,v\ne0\), \(u,v\ne1\), and \(u\ne v\).

## 7. Literature and provenance

- M. Marashdeh, [*A descent-set obstruction for the Casas-Alvero conjecture*](https://arxiv.org/abs/2608.14726), 2026. Source for the centred support form, support-index reduction, the one-witness determinant obstruction, and elimination of two-element support. In particular, §8 leaves the \(t\ge2\) multiple-witness scenarios as the natural elimination problem; it explicitly treats \(t=2\) only for two-element support. This note re-derives the recurrence in the indexing used here; it does not claim those reductions as new.
- V. Jandhyala, [*Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees \(8p^a\)*](https://hexagonmath.org/pdf/2612.04894v1.pdf), December 2026. Gives further multiplicity restrictions, including the bound \(M\le6\) for roots of a hypothetical degree-20 counterexample. This is an independent restriction and is not used in the computation above.
- M. Ghosh, [*A conditional proof of the Casas-Alvero conjecture*](https://arxiv.org/abs/2501.09272), revised 2026. Its general conclusion is conditional on a uniform local Łojasiewicz-type hypothesis, so it is not an unconditional resolution.

## 8. Research log

### 2026-12-29 — Attack 001

- Re-derived the support-index Hasse-derivative recurrence (1).
- Reduced the \(t=2\), \(|S|=3\) scenario to the three assignments (2) and the two univariate equations (3).
- Ran the exact bounded SymPy gcd scan through degree 24: 26,565 assignments, no positive-degree gcd.
- Added a second recurrence-based modular-certificate scan through degree 50: 635,628 assignments, all with exact coprimality certificates.
- No all-degree theorem has been proved. The uniform coprimality statement and the \(t=3\), \(|S|=3\) scenario remain open.
