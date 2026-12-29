# Third-band lift obstruction for cofactor residue \(N\equiv2\pmod p\)

**Status (29 December 2026).** Exact characteristic-zero \(p\)-adic lift argument, uniform in the number of distinct roots. For every odd prime \(p\ge5\), it excludes the full cofactor class \(N\equiv2\pmod p\) in the third band \(2q\le\delta<3q\), including both branches of the quotient-deficiency-two classification. For \(p=3\), it excludes the nonzero-linear (double-light-root) branch but leaves the zero-linear split-root branch. It is a necessary lower bound, not a proof of the unrestricted Casas--Alvero conjecture.

Let \(f\) be a hypothetical nontrivial monic Casas--Alvero polynomial of degree \(n\), with maximum root multiplicity \(M=n-\delta\). Let
\[
q=p^a\parallel n,\qquad N=n/q.
\]
Assume \(p\) is odd and \(N\equiv2\pmod p\). The theorem proved below is
\[
\boxed{\ p\ge5\implies\delta\ge3q.\ }\tag{1}
\]
For \(p=3\), the same conclusion follows if the quotient-deficiency-two polynomial has nonzero \(X^{N-1}\)-coefficient.

## 1. Quotient and the two marked roots

Suppose
\[
2q\le\delta<3q.\tag{2}
\]
The marked Frobenius quotient theorem gives a nonmonomial Hasse--Casas--Alvero polynomial
\[
F(X)=X^{N-2}(X^2+cX+d),\qquad d\ne0,\tag{3}
\]
of degree \(N\) and deficiency two. (Deficiency one would force \(N\equiv1\pmod p\), contrary to the hypothesis.) The quotient classification says that, writing \(C=\binom N2\), one has either
- \(c=0\) and \(C=1\), or
- \(c\ne0\), \(d=c^2(N-1)/N^2\), and \(N\equiv2\pmod p\) or \(N^2-2N-1\equiv0\pmod p\).

Here \(N\equiv2\pmod p\) is fixed. In the second branch the quadratic is a double root:
\[
X^2+cX+d=(X-\beta)^2,\qquad \beta=-c/2\ne0,\tag{4}
\]
because \(N\equiv2\) makes \(d\equiv c^2/4\).

The quotient's two top Hasse derivatives are
\[
F^{[N-1]}(X)=NX+c,\qquad
F^{[N-2]}(X)=CX^2+(N-1)cX+d.\tag{5}
\]
When \(c=0\), the first has its unique root at \(0\), and the second is \(X^2+d\), whose roots are nonzero. When \(c\ne0\), (4)--(5) show that both derivatives have their unique common root at \(\beta\): the second polynomial is \((X-\beta)^2\) modulo \(p\).

By marked Frobenius descent, every original witness for complementary index \(q\) reduces to the root of \(F^{[N-1]}\), and every original witness for complementary index \(2q\) reduces to a root of \(F^{[N-2]}\). Thus:
- if \(c=0\), \(w_q\) reduces to the heavy residue \(0\), while \(w_{2q}\) reduces to a nonzero light residue;
- if \(c\ne0\), both \(w_q,w_{2q}\) reduce to \(\beta\ne0\).

Because \(N\ge p+2\ge5\), the root multiplicity \(M=n-\delta>q(N-3)\ge2q\), so a maximum-multiplicity root lies in the heavy residue block. Translate it to \(0\), and rescale by a \(p\)-adic unit so that the residue of the chosen \(w_{2q}\) is \(1\). All roots and witnesses are integral, \(w_{2q}\) is a unit, and the reduction has heavy residue \(0\).

Write the binomial-normalized expansion
\[
f(X)=X^{n-\delta}\sum_{i=0}^{\delta}\binom ni b_iX^{\delta-i},
\qquad b_0=1.\tag{6}
\]
The standard normalized Hasse recurrence at a witness \(w_i\) gives
\[
b_i=-\sum_{j=0}^{i-1}\binom ij b_jw_i^{\,i-j}.\tag{7}
\]
In particular all \(b_i\) are integral. Applying (7) at \(i=q\) and using \(\binom qj\equiv0\pmod p\) for \(0<j<q\), we get the dichotomy
\[
\begin{cases}
v_p(b_q)>0,&c=0 \quad(\bar w_q=0),\\
\bar b_q=-1,&c\ne0 \quad(\bar w_q=\bar w_{2q}=1).
\end{cases}\tag{8}
\]

## 2. The exact equation at the light \(2q\)-witness

Put
\[
U=N-2,\qquad e=v_p(U)\ge1,\qquad n=q(2+U).
\]
Let \(w=w_{2q}\). Since \(w\) is a root and a witness for \(f^{[n-2q]}\), its root equation and normalized Hasse-derivative equation are
\[
\sum_{i=0}^{\delta}\binom ni b_iw^{\delta-i}=0,
\qquad
\sum_{i=0}^{2q}\binom{2q}{i}b_iw^{2q-i}=0.
\]
Multiply the second by \(\binom n{2q}w^{\delta-2q}\), subtract it from the first, and use
\[
\binom n{2q}\binom{2q}{i}
=\binom ni\binom{n-i}{2q-i}.
\]
The \(i=2q\) terms cancel. Dividing by the unit \(w^\delta\) gives
\[
\boxed{
\binom n{2q}-1
=
\sum_{1\le i<2q}
 \binom ni\left(1-\binom{n-i}{2q-i}\right)b_iw^{-i}
+
\sum_{2q<i\le\delta}\binom ni b_iw^{-i}.
}\tag{9}
\]
Only the index \(i=q\) can contribute modulo \(p^{e+1}\).

## 3. Exact binomial valuation budget

All congruences below are in \(\mathbb Z_p\).

First, splitting the factors divisible by \(q\) in the product for \(\binom{q(2+U)}{2q}\) gives
\[
\binom n{2q}
=
\binom{U+2}{2}
\prod_{\substack{1\le j\le2q\\q\nmid j}}
\left(1+\frac{qU}{j}\right).
\]
For every displayed \(j\), \(v_p(j)\le a-1\), so each nontrivial factor is \(1\) modulo \(p^{e+1}\). Since
\[
\binom{U+2}{2}-1=\frac{U(3+U)}2,
\]
we obtain
\[
\boxed{\binom n{2q}-1\equiv\frac{U(3+U)}2\pmod{p^{e+1}}.}\tag{10}
\]
Similarly,
\[
\binom{n-q}{q}
=\binom{q(1+U)}q
=(1+U)\prod_{1\le j<q}\left(1+\frac{qU}{j}\right)
\equiv1+U\pmod{p^{e+1}},\tag{11}
\]
and Lucas gives
\[
\binom nq\equiv2\pmod p.\tag{12}
\]

We next show that every non-\(q\) term on the right of (9) has valuation at least \(e+1\).

**(a) \(1\le i<q\).** Since the lowest \(a\) base-\(p\) digits of \(n\) are zero, Lucas gives \(p\mid\binom ni\). Also
\[
\binom{n-i}{2q-i}
=\binom{A+qU}{A},\qquad A=2q-i\in(q,2q).
\]
The product formula \(\binom{A+qU}{A}=\prod_{j=1}^A(1+qU/j)\) has all factors congruent to \(1\) modulo \(p^e\): the only possible denominator divisible by \(q\) is \(j=q\), for which \(qU/j=U\). Thus the difference from \(1\) is divisible by \(p^e\), and the product with \(\binom ni\) is divisible by \(p^{e+1}\).

**(b) \(q<i<2q\).** Write \(i=q+s\), \(1\le s<q\). Then
\[
\binom{n-i}{2q-i}
=\binom{q-s+qU}{q-s}
=\prod_{j=1}^{q-s}\left(1+\frac{qU}{j}\right)
\equiv1\pmod{p^{e+1}},
\]
because every denominator is smaller than \(q\). This gives the required valuation.

**(c) \(2q<i<3q\).** Write \(i=2q+s\), \(1\le s<q\). The identity
\[
\binom n{2q+s}\binom{2q+s}{2q}
=\binom n{2q}\binom{qU}{s}
\]
shows \(v_p\binom n{2q+s}\ge e+1\): the two binomial coefficients other than \(\binom{qU}{s}\) are units by Lucas, while
\[
v_p\binom{qU}{s}\ge a+e-v_p(s)\ge e+1.
\]

This proves the claim about all terms other than \(i=q\). Substituting (10)--(12) into (9) therefore yields
\[
\boxed{
\frac{U(3+U)}2
\equiv
-2U\,\bar b_q
\pmod{p^{e+1}},
}\tag{13}
\]
where the right side denotes any lift of the residue \(-2\bar b_q\) times \(U\); the factor \(w^{-q}\) has residue \(1\).

## 4. Contradictions and exact scope

If \(p\ge5\), then \(3+U\equiv3\not\equiv0\pmod p\), so the left side of (13) has valuation exactly \(e\). On the right, (8) gives either:
- \(v_p(b_q)>0\), so the right side has valuation at least \(e+1\); or
- \(\bar b_q=-1\), so the right side is \(2U\) modulo \(p^{e+1}\).

Neither is possible. In the second case the difference between the two leading coefficients is
\[
\frac32-2=-\frac12\not\equiv0\pmod p.
\]
This proves \(\delta\ge3q\) for every odd \(p\ge5\) with \(N\equiv2\pmod p\).

If \(p=3\) and \(c\ne0\), then the left side of (13) is divisible by \(3^{e+1}\), since \(3+U\equiv0\pmod3\), whereas the right side is \(2U\) modulo \(3^{e+1}\), of valuation exactly \(e\). This is again a contradiction.

If \(p=3\) and \(c=0\), both sides of (13) vanish modulo \(3^{e+1}\); this congruence does not decide the split-light-root branch. No exclusion of that remaining branch is claimed.

## 5. New combined third-band restriction

Combine this result with the existing quotient-deficiency-two classification, the existing cofactor-one third-band lift, and the present lift. Thus, for odd \(p\ge5\), any hypothetical counterexample with \(2q\le\delta<3q\) must have
\[
\boxed{
N\bmod p\in
\{-1\}\cup\{x\in\mathbb F_p:x^2-2x-1=0\}.
}\tag{14}
\]
For \(p=3\), the only still-possible third-band quotient branch after these results is \(c=0,\ N\equiv2\pmod3\), namely
\[
F(X)=X^{N-2}(X^2+d),\qquad d\ne0.
\]

The remaining cases have two distinct nonzero residue roots. They are not covered by the one-nonzero-residue argument in general_single_residue_gap.md. The proof above is independent of the number of original root labels inside each p-adic residue block; it uses only the two marked witnesses and their exact residue locations.

This does not bound \(\delta\) from above, does not prove that any \(Y_k\) is nonzero, and does not solve the unrestricted conjecture. The quotient classification and p-adic cluster inputs are not yet assembled into one Lean theorem. The companion Python file is an exact finite regression for the binomial congruences only, not the proof.


## 6. First-digit audit of the surviving exceptional quotient branches

The mod-\(p\) reduction of the same subtraction identity explains why it does not dispose of the remaining cases from the quotient classification. This is an exact calculation, not an assertion that the cases lift.

For any \(2q\le\delta<3q\), reducing (9) modulo \(p\) kills every index \(i\ne q,2q\), because \(q\mid n\) and Lucas gives
\(\binom ni\equiv0\pmod p\) for \(0<i<3q\) not divisible by \(q\). The \(2q\)-term has already cancelled. Hence
\[
\boxed{
\binom N2-1
=N(2-N)\,\bar b_q\,\bar w_{2q}^{-q}.
}
\tag{15}
\]
The normalized \(q\)-witness recurrence gives
\[
\bar b_q=-\bar w_q^{\,q}.
\tag{16}
\]

There are two surviving odd-prime patterns.

**(i) \(N\equiv-1\pmod p\), \(c=0\).** The quotient is
\(X^{N-2}(X^2+d)\). Its \(q\)-witness reduces to the heavy root \(0\), so \(\bar w_q=0\) and \(\bar b_q=0\). Also \(\binom N2-1=0\) and \(N(2-N)\) is a unit when \(p\ge5\). Thus (15) is simply \(0=0\). This is the split-light-root branch; the first residue digit cannot exclude it.

**(ii) \(N^2-2N-1=0\), \(c\ne0\).** Put
\[
x=-c/N.
\]
The root of \(F^{[N-1]}\) is \(x\). The quotient quadratic has roots \(x\) and
\[
y=(N-1)x=-c(N-1)/N.
\]
Moreover \(F^{[N-2]}\) vanishes at \(y\), not at \(x\): direct substitution gives
\[
F^{[N-2]}(x)
=-\frac{c^2(N-1)(N-2)}{2N^2}\ne0,
\]
while the quotient Hasse--CA condition supplies a common root of the quadratic and \(F^{[N-2]}\). Therefore the marked witnesses reduce to \(x\) at index \(q\) and \(y\) at index \(2q\). In particular
\[
\left(\frac{x}{y}\right)^q
=(N-1)^{-q}=(N-1)^{-1},
\]
since \(N-1\in\mathbb F_p^\times\) and \(q=p^a\).

Using (16), the right side of (15) is
\[
-N(2-N)(x/y)^q
=\frac{N(N-2)}{N-1}
=\frac1{N-1}.
\]
The left side is
\[
\binom N2-1=\frac{N^2-N-2}{2}
=\frac{N-1}{2}.
\]
These are equal because \((N-1)^2=2\), which is exactly the same quotient congruence \(N^2-2N-1=0\). Thus (15) is again an identity. The first residue digit contains no further contradiction in this branch.

This calculation pinpoints the remaining third-band task: in the split-light branch one needs more than the heavy/light residue labels, and in the quadratic branch one needs at least one higher \(p\)-adic digit (or a genuinely different derivative index). Reusing (15) cannot strengthen the third-band bound.
