# Unbounded Frobenius-quotient deficiency and an exact one-equation lift obstruction

**Status (29 December 2026).** This is an exact characteristic-\(p\) family and an exact characteristic-zero near-CA family. It is not a characteristic-zero Casas--Alvero counterexample. It rules out two possible shortcuts: bounding the deficiency of the Frobenius quotient by a constant, and deriving a contradiction from the full first-residue Appell root-cover alone.

## 1. A nontrivial quotient of arbitrarily large deficiency

Fix a prime \(p\), an integer \(b\ge1\), and put
\[
s=p^b,\qquad m=1+(p+1)s.
\]
Then \(p\nmid m\), \(m-s=ps+1>s\), and Lucas' theorem gives
\[
\binom ms\equiv1\pmod p,
\]
because the base-\(p\) expansion of \(m\) has digit \(1\) at the \(p^b\)-place.

Over \(\overline{\mathbb F}_p\), define
\[
H(X)=X^{m-s}(X-1)^s.
\]
Since \(s\) is a \(p\)-power,
\[
(X-1)^s=X^s-1,\qquad
H(X)=X^m-X^{m-s}.
\]
Its distinct roots are \(0,1\), with multiplicities \(m-s=ps+1\) and \(s\). Thus its deficiency is exactly \(s=p^b\).

We check every Hasse derivative. Write its complementary index as \(1\le\ell\le m-1\), so the derivative order is \(m-\ell\).

- If \(1\le\ell<s\), then \(m-\ell>m-s\), so the lower monomial \(X^{m-s}\) is killed, and
  \[
  H^{[m-\ell]}(X)=\binom m\ell X^\ell.
  \]
  This vanishes at \(0\).
- If \(\ell=s\), then
  \[
  H^{[m-s]}(X)=\binom ms X^s-1=X^s-1=(X-1)^s,
  \]
  which vanishes at \(1\).
- If \(\ell>s\), then \(m-\ell<m-s\), so the root \(0\) of multiplicity \(m-s\) automatically annihilates this Hasse derivative.

Hence \(H\) is a nontrivial Hasse--Casas--Alvero polynomial of degree \(m\), with \(p\nmid m\), and deficiency \(p^b\). In particular, the deficiency of the prime-to-\(p\) Frobenius quotient is **not bounded independently of the quotient degree**.

This family is compatible with the marked Frobenius descent in [frobenius\_cluster\_witness\_descent.md](frobenius_cluster_witness_descent.md): the quotient is genuinely nontrivial, and its deficiency can grow through arbitrarily large \(p\)-powers.

## 2. An exact characteristic-zero near-CA lift

Now fix any \(a\ge1\), set
\[
q=p^a,\qquad n=qm,
\qquad C=\binom{n}{sq},
\]
and define the monic integer polynomial
\[
F_0(X)=X^n-CX^{n-sq}.
\tag{1}
\]
Since \(0<sq<n\), \(C>1\). The root \(0\) has multiplicity \(n-sq=q(m-s)\), which is larger than \(sq\), and the \(sq\) nonzero roots are simple. Thus the maximum multiplicity is \(n-sq\) and
\[
\delta(F_0)=sq.
\]

For every \(1\le k<sq\), the Hasse derivative of order \(n-k\) is
\[
F_0^{[n-k]}(X)=\binom nk X^k,
\]
because \(n-k>n-sq\) kills the second monomial. It has the common root \(0\).

At the single complementary index \(k=sq\),
\[
F_0^{[n-sq]}(X)
 =\binom n{sq}X^{sq}-C
 =C(X^{sq}-1).
\tag{2}
\]
The roots of \(F_0\) are \(0\) and the solutions of \(X^{sq}=C\). None is a root of (2): the derivative is nonzero at \(0\), and \(C>1\) prevents \(X^{sq}=C\) and \(X^{sq}=1\) from holding together.

For \(k>sq\), the derivative order \(n-k\) is below the multiplicity \(n-sq\) at \(0\), so the common-root condition is automatic there. Consequently, (1) satisfies **every** Casas--Alvero derivative condition except the one at complementary index \(sq\). It is an exact near-CA family, not a counterexample.

## 3. The first residue sees a complete zero-cover

Lucas' theorem gives
\[
C=\binom{qm}{qs}\equiv\binom ms\equiv1\pmod p.
\]
Therefore
\[
\begin{aligned}
\overline{F_0}(X)
 &=X^{qm}-X^{q(m-s)}\\
 &=\bigl(X^{m-s}(X-1)^s\bigr)^q\\
 &=H(X)^q
\end{aligned}
\tag{3}
\]
over \(\overline{\mathbb F}_p\). Thus this is exactly a Frobenius contraction of the quotient in §1, with quotient degree \(m\), quotient deficiency \(s\), and original deficiency \(sq\).

It also passes the **full normalized Appell root-cover** at the residue level, not merely the \(q\)-multiple Hasse conditions. In the binomial-normalized notation
\[
F_0(X)=\sum_{j=0}^n\binom nj b_jX^{n-j},
\]
the only nonzero \(b_j\) with \(j>0\) is \(b_{sq}=-1\). Hence the associated monic Appell polynomials
\[
P_k(X)=\sum_{j=0}^k\binom kj b_jX^{k-j}
\]
are
\[
P_k(X)=X^k\quad(1\le k<sq),\qquad
P_{sq}(X)=X^{sq}-1.
\]
For \(k<sq\), the residue root \(0\) witnesses \(P_k\); at \(k=sq\), the residue root \(1\) witnesses \(P_{sq}\). Both are roots of \(\overline{F_0}=H^q\).

Thus the following package can coexist exactly, for arbitrarily large \(s=p^b\):
1. a nontrivial prime-to-\(p\) Hasse--CA quotient of deficiency \(s\);
2. its \(q\)-th-power lift as the first residue of a characteristic-zero polynomial;
3. a root of every normalized Appell polynomial \(P_1,\ldots,P_{sq}\) among the residue roots;
4. exact characteristic-zero CA equations at every index except \(sq\).

The missing exact equation is visible in one scalar:
\[
F_0(1)=1-\binom{qm}{qs}\ne0,
\qquad
p\mid 1-\binom{qm}{qs}.
\tag{4}
\]
The residue makes (4) disappear, but its \(p\)-adic valuation is finite.

## 4. What this rules out, and the redesign target

This construction is an exact obstruction to two residue-only strategies.

- **No bounded quotient-deficiency shortcut.** The Frobenius quotient can have deficiency \(s=p^b\) for arbitrary \(b\), even though its degree \(m\) is prime to \(p\). So the quotient Hasse--CA theorem cannot by itself force quotient deficiency \(1\) or \(2\).
- **No first-residue Appell contradiction.** Even retaining a root of every normalized Appell polynomial \(P_k\) among the residue roots does not force a contradiction. The family above satisfies that entire residue-level root-cover.

The lift (1) fails at exactly one equation, so it does **not** show that a general characteristic-zero lift cannot exist: additional \(p\)-adic correction coefficients could in principle alter the scalar mismatch (4). Any successful continuation must use the exact lift equations at more than one index, and must control those correction coefficients together with the marked witness labels. In particular, a proof cannot replace the original labels within a residue block by a single quotient root and then discard the non-\(q\)-multiple equations.

This is consistent with the obstruction recorded in [frobenius\_contraction\_marked\_witnesses.md](frobenius_contraction_marked_witnesses.md): residue-level Appell coverage survives a hostile test, while the first decisive failure occurs one or more \(p\)-adic digits higher.

**Scope:** no characteristic-zero counterexample, no upper bound on \(\delta\), and no proof of the unrestricted Casas--Alvero conjecture is claimed.
