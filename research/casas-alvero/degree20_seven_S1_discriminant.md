# S1 residual discriminant: an explicit characteristic-19 refinement

**Status:** this sharpens the local cluster-polynomial lemma for the support
\((3,4,10,12,14,15,19)\). It does not eliminate the exceptional S1 branch.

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

There are two further arithmetic restrictions.

1. The exceptional constant cannot lie in \(\mathbb F_{19}\), since
   \(15^9=-1\) shows that 15 is a nonsquare, whereas every nonzero
   sixteenth power in \(\mathbb F_{19}\) is a square.
2. If the residual field is \(\mathbb F_{19^f}\), then the repeated root
   has multiplicative order 288. Indeed, \(z^{16}=10\), and 10 has
   multiplicative order 18; solving
   \(d/\gcd(d,16)=18\) gives \(d=288\). Since the multiplicative order
   of 19 modulo 288 is 8, necessarily
   \[
   8\mid f.
   \]

So the remaining non-squarefree branch is much narrower than an arbitrary
discriminant locus: it is the single equation \(C^{16}=15\), with one
double residual root, and it can occur only over residue extensions whose
degree is divisible by eight.

## Reproduction and scope

Run:
\[
\texttt{python3 research/casas-alvero/degree20\_seven\_S1\_discriminant.py}
\]
and
\[
\texttt{python3 -m unittest research/casas-alvero/test\_degree20\_seven\_S1\_discriminant.py -v}.
\]

The checker uses only the Python standard library plus the immediately
preceding first-order recurrence audit. It verifies the modular constants,
the converse repeated-root criterion, the exact second-derivative factor,
the multiplicative orders, and the residue-degree divisibility.

This is a refinement of the S1 local bridge, **not** an exclusion of S1 or a
proof of degree 20 or of the unrestricted Casas–Alvero conjecture. The
exceptional case \(C^{16}=15\) remains open.
