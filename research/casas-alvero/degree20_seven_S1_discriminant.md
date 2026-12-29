# S1 residual discriminant: an explicit characteristic-19 refinement

**Status:** this sharpens the local cluster-polynomial lemma for the support
\((3,4,10,12,14,15,19)\). Its former exceptional double-root branch is now excluded by [the second-order (f(1)/19) audit](degree20_seven_S1_exceptional_quadratic_audit.md).

The common-factor bridge constructs a monic residual polynomial
\[
\overline F(Z)=Z^{17}+\lambda Z+C
\]
over the residue field of a finite extension of \(\mathbb Q_{19}\). In fact,
the first-order recurrence data in that bridge force
\[
\lambda=1.
\]
Indeed, if \(h_j=H_jf(1)\) and
\(f(1+T)=(1+T)T^2g(1+T)\), then the coefficient of \(T\) in
\(g(1+T)\) is \(c_1=h_3-h_2\). Since \(\pi^{16}=19\), the coefficient of
\(Z\) in \(F\) reduces to \(c_1/19\). The attached recurrence checker gives
\[
\overline{h_2/19}=0,\qquad \overline{h_3/19}=1,
\]
and all witness displacements are in the maximal ideal. Hence
\(\lambda=\overline{(h_3-h_2)/19}=1\).

## Exact repeated-root locus

Now
\[
\overline F(Z)=Z^{17}+Z+C,\qquad
\overline F'(Z)=17Z^{16}+1.
\]
If \(z\) is a repeated root, then
\[
z^{16}=-1/17=10\quad\text{in }\mathbb F_{19},
\]
and substituting this into \(\overline F(z)=0\) gives
\[
11z+C=0,\qquad C=8z.
\]
Therefore
\[
C^{16}=8^{16}z^{16}=11\cdot10=15
\quad\text{in characteristic }19.
\]

Conversely, suppose \(C^{16}=15\). Taking \(z=8^{-1}C=12C\) gives
\[
z^{16}=12^{16}\cdot15=7\cdot15=10,
\]
so both \(\overline F(z)=0\) and \(\overline F'(z)=0\). Thus the exact
criterion is
\[
\boxed{\overline F\text{ is not squarefree}\iff C^{16}=15.}
\]

This exceptional polynomial has precisely one repeated root, and that root
has multiplicity exactly two: its second derivative is
\[
\overline F''(z)=17\cdot16 z^{15}=6z^{15}\ne0.
\]
Uniqueness follows because a repeated root must satisfy \(C=8z\), which
determines \(z\) from \(C\). Consequently, in the exceptional case the
degree-17 residual polynomial has one double root and fifteen other simple
roots. Away from this locus it is squarefree, so Hensel uniqueness applies
to every residual root.

## Factorization after scaling by the double root

In the exceptional case, write \(t\) for the unique double root. Then
\(t^{16}=10\) and \(C=8t\). Substituting \(Z=tW\) gives
\[
\frac{\overline F(tW)}{t}=10W^{17}+W+8.
\]
This polynomial has the following factorization over \(\mathbb F_{19}\):
\[
\begin{aligned}
10W^{17}+W+8={}&10(W+9)(W-1)^2
\cdot(W^2+3W-6)(W^2-5W-2)\\
&\cdot(W^5+W^4+7W^3-6W^2-7)\\
&\cdot(W^5-6W^4+2W^3+7W^2-W+4)
\end{aligned}
\]
Both quadratic factors are irreducible because their discriminant is
\(14\), a nonsquare modulo \(19\). Each displayed quintic is irreducible:
the exact Frobenius checks are
\[
\gcd(Q,W^{19}-W)=1,\qquad W^{19^5}\equiv W\pmod Q.
\]
The accompanying standard-library verifier checks the product identity and
both Frobenius criteria directly.

The residue field must contain all roots of this scaled polynomial. To see
this, take the finite local splitting field containing the roots of \(g\)
and \(\pi\). The reductions of the seventeen integral roots
\(\delta_i/\pi\) split \(\overline F\); since \(t\) is one of those residual
roots, the same residue field contains every root \(W\) after scaling by
\(t\). The irreducible quadratic and quintic factors therefore force the
residue degree \(f\) to be divisible by both \(2\) and \(5\):
\[
10\mid f.
\]

There is a second, independent restriction. Since \(t^{16}=10\), and
\(10\) has multiplicative order \(18\) in \(\mathbb F_{19}^{\times}\), the
multiplicative order of \(t\) is \(288\). The multiplicative order of
\(19\) modulo \(288\) is \(8\), so \(288\mid19^f-1\) forces \(8\mid f\).
Combining the two restrictions gives
\[
\boxed{40\mid f.}
\]
Also \(15\) is a nonsquare in \(\mathbb F_{19}\), so the exceptional
constant \(C\) cannot lie in the prime field.

Thus the remaining non-squarefree branch is substantially narrower than
an arbitrary discriminant locus: it is the single equation \(C^{16}=15\),
has exactly one double residual root, and requires a residue extension of
degree divisible by \(40\).

## Reproduction and scope

Run:

    python3 research/casas-alvero/degree20_seven_S1_discriminant.py
    python3 -m unittest discover -s research/casas-alvero -p "test_degree20_seven_S1_discriminant.py" -v

The checker uses only the Python standard library plus the immediately
preceding first-order recurrence audit. It verifies the modular constants,
the converse repeated-root criterion, the exact second-derivative factor,
the factorization and quintic irreducibility tests, the multiplicative
orders, and the residue-degree divisibility.

The companion [second-order exceptional-branch audit](degree20_seven_S1_exceptional_quadratic_audit.md)
now excludes the case \(C^{16}=15\) under the root-cluster hypotheses: the
additional first-order equation from \(f(1)=0\) forces four labels to the
same simple residual root, and the corrected quadratic equation then has no
solution for the two remaining labels. Thus the residual polynomial is
squarefree in every remaining realizable local case covered by the bridge,
and simple-root Hensel uniqueness applies.

This still is **not** an exclusion of all S1 configurations or a proof of
degree 20 or of the unrestricted Casas–Alvero conjecture. The remaining S1
witness-residue configurations and their characteristic-zero applicability
must still be audited.
