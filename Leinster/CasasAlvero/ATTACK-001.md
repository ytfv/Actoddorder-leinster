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

The SymPy scan above computes gcds directly in \(\mathbb Q[\lambda]\) through degree 24. A second implementation now builds the two integer polynomials directly from the triangular recurrence (1) and searches for modular coprimality certificates:
[scripts/scan_three_support_two_witness_modular.py](scripts/scan_three_support_two_witness_modular.py).

A prime \(p\) is accepted only if:
1. \(p\) divides neither leading coefficient; and
2. the gcd of the two reductions in \(\mathbb F_p[\lambda]\) has degree zero.

This is an exact certificate of coprimality over \(\mathbb Q\). If the primitive integer polynomials had a common nonconstant factor over \(\mathbb Q\), Gauss's lemma would give a primitive common factor in \(\mathbb Z[\lambda]\). Since \(p\) divides neither leading coefficient, that common factor retains its positive degree modulo \(p\), contradicting the computed modular gcd of 1. A case with no such prime is reported as *uncertified* and makes the scan fail.

Per-degree local runs of the recurrence-based implementation completed for \(5\le d\le70\):
- Support/assignment cases: \(3\sum_{d=5}^{70}\binom{d-2}{3}=3\binom{69}{4}=2{,}593{,}503\).
- Uncertified cases: 0.
- Largest certificate prime used: 73.

The exact repository driver and its new GitHub Actions step are included in this PR; the full CI rerun is pending. Reproduce with only the Python standard library:

~~~bash
python Leinster/CasasAlvero/scripts/scan_three_support_two_witness_modular.py --max-degree 70
~~~

This is still finite evidence, not a uniform statement in \(d\): the certifying prime may depend on the degree, support, and assignment.

## 6. An all-degree sign reduction for assignment \((1,\lambda,\lambda)\)

Write
\[
A=\binom da,\quad B=\binom db,\quad C=\binom dc,\quad
p=\binom ba,\quad q=\binom ca,\quad r=\binom cb,
\]
and
\[
U=\binom{d-a}{b-a},\quad V=\binom{d-a}{c-a},\quad
W=\binom{d-b}{c-b},\quad S=\binom{c-a}{b-a}.
\]

For the witness assignment \((\theta_a,\theta_b,\theta_c)=(1,\lambda,\lambda)\), the recurrence gives
\[
a_a=-A,\qquad
a_b=-B\lambda^b+Bp\lambda^{b-a},\qquad
a_c=C(r-1)\lambda^c+C(q-rp)\lambda^{c-a}.
\]
Consequently
\[
\Phi_2(\lambda)
=\lambda^{c-a}\bigl(K\lambda^a+L\bigr),
\quad
K=1-B+C(r-1),\quad
L=-A+Bp+C(q-rp).
\]

The standard binomial identities give
\[
Bp=AU,\quad Cq=AV,\quad Cr=BW,\quad VS=UW.
\]
The index inequalities \(d\ge c+1\), \(2\le b\le c-1\), and \(a<b<c\) give
\[
W\ge2,\qquad r\ge4,\qquad S\ge2.
\]
Since \(B>0\),
\[
K=1+B\left(W-1-\frac Wr\right)>0,
\]
because \(W-1-W/r\ge 2(1-1/4)-1=1/2\). Also
\[
L=A(U-1+V-UW)
 =A\left(U-1-UW\left(1-\frac1S\right)\right)
 \le -A<0,
\]
because \(W(1-1/S)\ge1\).

Thus every common witness ratio in this assignment must satisfy
\[
\lambda^a=-L/K\in\mathbb Q_{>0}.
\]
This is an unconditional all-degree reduction for the \((1,\lambda,\lambda)\) assignment. It does **not** yet rule out such a \(\lambda\); the remaining equation \(\Phi_1(\lambda)=0\) must be combined with this positive rational power condition. The abstract sign lemma is formalised in Leinster/CasasAlvero/TwoWitness.lean; the binomial identities still need to be connected to Nat.choose in Lean.

## 7. Exact next mathematical step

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

## 8. Literature and provenance

- M. Marashdeh, [*A descent-set obstruction for the Casas-Alvero conjecture*](https://arxiv.org/abs/2608.14726), 2026. Source for the centred support form, support-index reduction, the one-witness determinant obstruction, and elimination of two-element support. In particular, §8 leaves the \(t\ge2\) multiple-witness scenarios as the natural elimination problem; it explicitly treats \(t=2\) only for two-element support. This note re-derives the recurrence in the indexing used here; it does not claim those reductions as new.
- V. Jandhyala, [*Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees \(8p^a\)*](https://hexagonmath.org/pdf/2612.04894v1.pdf), December 2026. Gives further multiplicity restrictions, including the bound \(M\le6\) for roots of a hypothetical degree-20 counterexample. This is an independent restriction and is not used in the computation above.
- M. Ghosh, [*A conditional proof of the Casas-Alvero conjecture*](https://arxiv.org/abs/2501.09272), revised 2026. Its general conclusion is conditional on a uniform local Łojasiewicz-type hypothesis, so it is not an unconditional resolution.

## 9. Research log

### 2026-12-29 — Attack 001

- Re-derived the support-index Hasse-derivative recurrence (1).
- Reduced the \(t=2\), \(|S|=3\) scenario to the three assignments (2) and the two univariate equations (3).
- Ran the exact bounded SymPy gcd scan through degree 24: 26,565 assignments, no positive-degree gcd.
- Added a recurrence-based modular-certificate scanner; per-degree local runs through degree 70 gave 2,593,503 certificates and no uncertified cases. The repository CI rerun is pending.
- No all-degree theorem has been proved. The uniform coprimality statement and the \(t=3\), \(|S|=3\) scenario remain open.


## Degree-20 overlap with the three-recycled-root theorem

The target of this note is two distinct **nonzero** witness roots, plus the translated root at zero. These form a recycling set of size at most three. Massri proves that degree 20 has no Casas–Alvero counterexample with three recycled roots ([arXiv:1806.09561](https://arxiv.org/abs/1806.09561)); Marashdeh's general lower bound rules out smaller recycling sets. Therefore the degree-20 portion of the two-nonzero-witness scan is already excluded by the literature. The exact scan remains an independent algebraic verification of that stratum, while its bounded all-degree results concern degrees other than 20 as well. In degree 20 the first support-three pattern not covered by this root-count theorem is three distinct nonzero witnesses, treated separately in [Degree20ThreeWitnessScan.md](Degree20ThreeWitnessScan.md).
