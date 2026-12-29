# A marked second-witness exclusion in the nonzero-linear \(N\equiv-1\) quotient branch

**Status (29 December 2026).** Unconditional all-degree exclusion of one stratum in the odd-prime third-band problem, conditional only on the repository's prime-power quotient/marked-witness theorem. It removes the \(A\ne0,\ N\equiv-1\pmod p\) branch for every \(p\ge5\) when \(2q\le\delta<3q\). It does **not** remove the \(A=0\) branch, the \(N\equiv2\) branch, or the quadratic-residue branch, and it does not solve the unrestricted conjecture.

## Theorem

Let \(f\) be a hypothetical nontrivial characteristic-zero Casas--Alvero polynomial of degree \(n=qN\), where \(q=p^a\parallel n\) and \(p\ge5\) is prime. Let \(M\) be its maximum root multiplicity and \(\delta=n-M\). Assume
\[
2q\le\delta<3q.
\]
Let \(F\in\overline{\mathbb F}_p[Y]\) be the marked Frobenius quotient of degree \(N\) supplied by the existing prime-power quotient theorem. Suppose that its deficiency is exactly two and, after translating its maximum-multiplicity root to zero,
\[
F(Y)=Y^{N-2}(Y^2+AY+B),\qquad B\ne0.
\]
If
\[
A\ne0,\qquad N\equiv-1\pmod p,
\]
then no such characteristic-zero Casas--Alvero polynomial exists.

Equivalently: in the \(N\equiv-1\pmod p\), deficiency-two quotient branch with \(p\ge5\), the only remaining shape is \(A=0\).

## Proof

Write \(R_1=F^{[N-1]}=NY+A\). Because \(p\nmid N\), this is a nonzero linear polynomial. Under \(A\ne0\), its unique zero is nonzero. The marked quotient theorem says that the reduction of every original witness for the derivative of order \(n-q\), after applying the \(q\)-power map, is a common root of \(F\) and \(R_1\). There is only one such root,
\[
\xi=-A/N.
\]
In particular the chosen original witness \(w_q\) is a \(p\)-adic unit. Rescale the original roots by the actual unit \(w_q^{-1}\), so that \(w_q=1\). The corresponding quotient variable is rescaled by \(w_q^{-q}\); hence the unique root \(\xi\) of \(R_1\) becomes \(1\).

The normalized quotient is therefore
\[
\bar F(Y)=Y^{N-2}(Y-1)(Y-t).
\]
Its order-\((N-1)\) Hasse derivative has its unique root at \(1\), so the coefficient of \(Y\) in \(R_1\) gives \(A=-N\). Comparing the coefficient of \(Y\) in the quadratic factor gives
\[
1+t=N,\qquad t=N-1.
\]
Thus the normalized reduction of the original polynomial is
\[
\bar f(X)=X^{q(N-2)}(X^q-1)(X^q-t),
\qquad t=N-1.
\tag{1}
\]

Use the binomial-normalized expansion
\[
f(X)=\sum_{i=0}^{\delta}\binom ni b_iX^{n-i},
\qquad b_0=1.
\tag{2}
\]
All \(b_i\) are \(p\)-adic integers: at a selected witness \(w_i\) for the derivative of order \(n-i\), the exact normalized Hasse equation gives
\[
b_i=-\sum_{j=0}^{i-1}\binom ij b_jw_i^{\,i-j},
\tag{3}
\]
and all roots/witnesses are integral in the standard maximal-diameter normalization.

At \(w_q=1\), equation (3) and Lucas' theorem yield
\[
\bar b_q=-1,
\tag{4}
\]
because \(\binom qj\equiv0\pmod p\) for \(0<j<q\).

Now use the two exact equations at \(1\):
\[
f(1)=0,\qquad
\sum_{j=0}^{q}\binom qj b_j=0,
\]
the second being the normalized Hasse equation for the derivative of order \(n-q\). Subtracting \(\binom nq\) times the second equation from the first gives
\[
\binom nq-1
=
\sum_{1\le i<q}\binom ni
 \left(1-\binom{n-i}{q-i}\right)b_i
+\sum_{q<i\le\delta}\binom ni b_i.
\tag{5}
\]
Reduce (5) modulo \(p\). Since \(n=qN\), Lucas' theorem gives
\[
\binom nq\equiv N,\qquad
\binom n{2q}\equiv\binom N2\pmod p,
\]
and \(\binom ni\equiv0\pmod p\) for every \(i\) with \(q<i<3q\), \(i\ne2q\). Also \(\binom ni\equiv0\) for \(1\le i<q\). Since \(2q\le\delta<3q\), the only surviving term in the last sum of (5) is \(i=2q\). Consequently
\[
N-1=\binom N2\,\bar b_{2q}.
\]
For \(N\equiv-1\pmod p\), \(\binom N2\equiv1\pmod p\), and hence
\[
\boxed{\bar b_{2q}=-2.}
\tag{6}
\]

Let \(w_{2q}\) be the actual selected common-root witness for the derivative of order \(n-2q\). It is a root of \(f\), so (1) implies
\[
z:=\bar w_{2q}^{\,q}\in\{0,1,t\}=\{0,1,-2\}
\quad\text{in }\overline{\mathbb F}_p.
\tag{7}
\]
Apply the exact recurrence (3) at index \(2q\). Lucas' theorem says that, among \(0\le j<2q\), the only indices for which \(\binom{2q}{j}\not\equiv0\pmod p\) are \(j=0,q\), with \(\binom{2q}{q}\equiv2\). Using (4),
\[
\bar b_{2q}
=-z^2+2z=z(2-z).
\tag{8}
\]
For the three possible values in (7), the right side of (8) lies in
\[
\{0,1,-8\}.
\]
But (6) says it is \(-2\). Equality with \(0\), \(1\), or \(-8\) would force \(p\mid2\), \(p\mid3\), or \(p\mid6\), respectively. This is impossible for \(p\ge5\). Contradiction. \(\square\)

## What survives

The proof uses both actual marked witnesses: \(w_q\) fixes the unit normalization and \(\bar b_q=-1\); \(w_{2q}\) restricts the \(2q\)-coefficient through its root residue. It is uniform in \(N\), \(a\), \(\delta\) in the indicated band, and in the number of distinct original roots.

It does **not** handle \(A=0\). In that case \(R_1=NY\) has its unique root at the heavy quotient root zero, so the \(q\)-witness reduces to the heavy cluster and cannot be rescaled to \(1\). Nor does the argument apply to the other allowed deficiency-two residues \(N\equiv2\) or \(N^2-2N-1\equiv0\pmod p\). These are real quotient strata; no contradiction is claimed for them.

The characteristic \(p=3\) boundary is also genuine for this argument: \(-2\equiv1\equiv-8\pmod3\), so the last residue sets overlap. The calculation does not exclude that case.

## Exact regression

The companion script third_band_minus_one_marker_audit.py checks, using exact integer binomial coefficients and modular arithmetic, the coefficient extraction and witness recurrence for \(p=5,7,11,13,17,19,23,29,31,37,41,43\), exponents \(1\le a\le3\), and several cofactor representatives \(N\equiv-1\pmod p\). It also checks the three possible second-witness residues and verifies explicitly that the p=3 boundary can survive. This is a finite regression only; the proof above uses Lucas' theorem and the residue equations for arbitrary \(p,N,q\).

The quotient theorem and its marked-witness transfer are dependencies from the shared branch. This new synthesis has not been Lean-formalized. No sorry, added axiom, or compiler result is claimed.
