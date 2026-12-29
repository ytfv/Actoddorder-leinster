# Unbounded Frobenius quotients and exact one-derivative near-CA lifts

**Status (29 December 2026).** Exact hostile family for the unrestricted growing-root-count strategy. The residue quotients are genuine nonmonomial Hasse–Casas–Alvero polynomials over positive characteristic, with unbounded distinct-root count at fixed residue characteristic. Their associated characteristic-zero polynomials satisfy every proper Hasse–Casas–Alvero condition except exactly one. This is not a characteristic-zero counterexample.

This note independently records the construction on the draft branch of PR #172, after correcting a simple divisibility typo there: \(p\mid a=p^{b+1}\), whereas the needed conditions are \(p\nmid d\) and \(p\nmid m\).

## 1. An all-prime family of nonmonomial quotient polynomials

Fix a prime \(p\) and \(b\ge1\). Define
\[
d=p^b+1,\qquad a=p^{b+1},\qquad m=a+d=p^{b+1}+p^b+1.
\]
Then
\[
p\mid a,\qquad p\nmid d,\qquad p\nmid m,\qquad a>d,\qquad a\ge2.
\]
The base-\(p\) digits of \(m\) are \(1\) in positions \(0,b,b+1\); the digits of \(d\) are \(1\) in positions \(0,b\). Lucas's theorem therefore gives
\[
\boxed{\binom md=\binom ma\equiv1\pmod p.}\tag{1}
\]

Over \(\overline{\mathbb F}_p\), let
\[
H_{p,b}(X)=X^a(X^d-1)=X^m-X^a.
\tag{2}
\]
Since \(p\nmid d\), the polynomial \(X^d-1\) has \(d\) distinct nonzero roots. The root-multiplicity profile of \(H_{p,b}\) is exactly
\[
(a,1^d).
\]
Thus its degree is \(m\), its deficiency is \(d\), and its number of distinct roots is
\[
r(H_{p,b})=d+1=p^b+2.
\tag{3}
\]
In particular the quotient degree \(m\) is prime to \(p\), while its distinct-root count is unbounded as \(b\to\infty\) with \(p\) fixed.

### Every proper Hasse derivative has a common root

For \(1\le j<a\),
\[
H_{p,b}^{[j]}(X)
=\binom mjX^{m-j}-\binom ajX^{a-j}.
\]
Both terms are divisible by \(X^{a-j}\), so zero is a common root of \(H_{p,b}\) and \(H_{p,b}^{[j]}\).

At the critical order \(j=a\),
\[
H_{p,b}^{[a]}(X)
=\binom ma X^d-1
=X^d-1
\]
by (1). This derivative divides \(H_{p,b}\).

For \(a<j<m\), the lower monomial disappears from the Hasse derivative and
\[
H_{p,b}^{[j]}(X)=\binom mjX^{m-j},
\]
which again vanishes at zero (including the case where the derivative is the zero polynomial).

Therefore \(H_{p,b}\) is a nonmonomial Hasse–Casas–Alvero polynomial over \(\overline{\mathbb F}_p\), of degree prime to \(p\), with \(p^b+2\) distinct roots.

### The quotient's high-order derivative data are extremely sparse

For \(1\le k<d\), the complementary high-order derivative of \(H_{p,b}\) is
\[
H_{p,b}^{[m-k]}(X)=\binom mk X^k,
\tag{3a}
\]
because \(m-k>a\), so the lower monomial \(X^a\) disappears. At \(k=d\), the derivative is the nonzero polynomial \(X^d-1\) from the critical computation above.

The base-\(p\) digits of \(m\) are \(1\) at positions \(0,b,b+1\) and zero elsewhere. Since \(k<d=p^b+1\), Lucas's theorem gives
\[
\binom mk\not\equiv0\pmod p
\quad\Longleftrightarrow\quad
k\in\{1,p^b\}.
\tag{3b}
\]
Indeed, every lower digit \(1,\ldots,b-1\) of \(k\) must be zero, its digit at position zero is at most one, and its digit at position \(b\) is at most one. Thus, among the \(d\) complementary high-order quotient derivatives,
\[
H^{[m-k]},\quad 1\le k\le d,
\]
only the three indices
\[
k=1,\qquad k=p^b,\qquad k=d
\]
give nonzero polynomials. At every other high-order index the derivative is identically zero and imposes no witness-location condition whatsoever. This is not merely a large root set: the quotient Hasse–CA property itself is mostly vacuous in the high-order range.

## 2. Exact characteristic-zero near-CA lift

Fix \(e\ge1\), and put
\[
q=p^e,\qquad n=qm,\qquad D=qd,\qquad C=\binom nD.
\]
Define the monic integer polynomial
\[
F_{p,b,e}(X)=X^n-CX^{n-D}.
\tag{4}
\]
Applying Lucas to the base-\(p\) digits after shifting by \(e\) places gives
\[
C=\binom{p^em}{p^ed}\equiv\binom md\equiv1\pmod p.
\tag{5}
\]
In particular \(C\) is a positive integer greater than one.

The root-multiplicity profile of \(F_{p,b,e}\) over \(\mathbb C\) is
\[
(qa,1^D),
\]
because
\[
F_{p,b,e}=X^{n-D}(X^D-C),
\]
and \(X^D-C\) has \(D\) distinct nonzero roots. Hence
\[
\delta(F_{p,b,e})=D=q(p^b+1),\qquad
r(F_{p,b,e})=D+1.
\tag{6}
\]
The near-CA polynomials themselves therefore have unbounded distinct-root count for fixed \(p,e\).

### Exactly one proper derivative condition fails

Index the tested Hasse derivative by its complementary index \(k\), so the derivative is \(F_{p,b,e}^{[n-k]}\), \(1\le k\le n-1\). Directly,
\[
F_{p,b,e}^{[n-k]}(X)=
\begin{cases}
\binom nkX^k,&1\le k<D,\\[2pt]
C(X^D-1),&k=D,\\[2pt]
X^{k-D}\left(\binom nkX^D-C\binom{n-D}{k-D}\right),
   &D<k<n.
\end{cases}
\tag{7}
\]
For \(k<D\), zero is a common root. For \(k>D\), the derivative has the factor \(X^{k-D}\), so zero is again a common root.

At \(k=D\), the derivative is \(C(X^D-1)\). It does not vanish at zero. At any nonzero root \(x\) of \(F_{p,b,e}\), one has \(x^D=C\), and therefore
\[
F_{p,b,e}^{[n-D]}(x)=C(C-1)\ne0.
\]
Thus the derivative at complementary index \(D\) has no common root with \(F_{p,b,e}\), and it is the **unique** failed proper Hasse derivative condition.

This is an exact one-equation near-miss, not a Casas–Alvero polynomial.

## 3. The entire first-residue Appell cover survives

Write the binomial-normalized expansion as
\[
F_{p,b,e}(X)=\sum_{i=0}^n\binom ni b_iX^{n-i}.
\]
Its only nonzero normalized coefficients are
\[
b_0=1,\qquad b_D=-1.
\]
The normalized complementary/Appell polynomials
\[
P_k(X)=\sum_{i=0}^k\binom ki b_iX^{k-i}
\]
are exactly
\[
P_k(X)=
\begin{cases}
X^k,&k<D,\\
X^D-1,&k=D,\\
X^{k-D}\left(X^D-\binom kD\right),&k>D.
\end{cases}
\tag{8}
\]
For \(k\ne D\), \(P_k\) vanishes at zero. At \(k=D\), \(P_D=X^D-1\) has no common root with \(F_{p,b,e}\) in characteristic zero: the nonzero roots of \(F_{p,b,e}\) satisfy \(X^D=C>1\).

But after reduction modulo \(p\), equations (4) and (5) give
\[
\overline{F}_{p,b,e}
=X^{qm}-X^{q(m-d)}
=(X^m-X^{m-d})^q
=H_{p,b}^q.
\tag{9}
\]
Since \(D=qd\), in characteristic \(p\)
\[
X^D-1=(X^d-1)^q.
\]
Consequently the reduced polynomial \(H_{p,b}^q\) has zero and the \(d\)-th roots of unity as its root labels, and the reduced critical Appell polynomial \(P_D=X^D-1\) vanishes at every nonzero one of them. Thus the full first-residue Appell root-cover holds at every complementary index, including the one whose exact characteristic-zero derivative fails.

### Why this does not force all low-index witnesses into the heavy root in an arbitrary lift

There is a tempting but invalid strengthening: because the explicit two-term lift has \(P_k=X^k\) for \(k<D\), one might try to conclude that every hypothetical characteristic-zero lift with the same first reduction has its \(k\)-witness reducing to zero for all \(k<D\). The reduction \(\bar f\) does **not** determine the normalized coefficients \(b_i\) well enough for this.

For an arbitrary integral normalized lift
\[
f(X)=\sum_{i=0}^n\binom ni b_iX^{n-i},
\qquad b_i\in\mathcal O_p,
\]
with the same reduction \(\bar f=X^n-X^{n-D}\), coefficient comparison gives only
\[
\binom ni\,\bar b_i=0\quad\text{in }\overline{\mathbb F}_p
\qquad(0<i<D).
\tag{10}
\]
Write \(n=qm\), \(q=p^e\). Lucas's theorem says:
- if \(q\nmid i\), then \(\binom ni\equiv0\pmod p\), so (10) places no restriction on \(\bar b_i\);
- if \(i=qj\), then \(\binom n{qj}\equiv\binom mj\pmod p\), so \(\bar b_{qj}=0\) is forced only when \(\binom mj\not\equiv0\pmod p\).

For the special parameters \(m=p^{b+1}+p^b+1\), this freedom is almost maximal in the entire interval below \(D\). Among \(1\le j<d=p^b+1\), Lucas gives
\[
\binom mj\not\equiv0\pmod p
\quad\Longleftrightarrow\quad j\in\{1,p^b\}.
\]
Hence, among \(1\le i<D=qd\), coefficient comparison forces \(\bar b_i=0\) at only the two indices
\[
i=q,\qquad i=qp^b=D-q.
\]
For every other \(i<D\), either \(q\nmid i\) or \(i=qj\) with \(\binom mj\equiv0\); in either case \(\binom ni\equiv0\pmod p\), so (10) imposes no condition on \(\bar b_i\). There are exactly \(D-3\) such unconstrained coordinates at the level of polynomial reduction alone.

The coefficients \(b_i\) in the binomial kernel may therefore have nonzero residues at many indices \(i<D\). Those residues enter
\[
\bar P_k(X)=\sum_{i=0}^k\binom ki\bar b_iX^{k-i},
\]
and can change the root set of \(\bar P_k\) away from \(\{0\}\). The identity \(P_k=X^k\) for \(k<D\) is a property of the **particular** two-term near-CA lift (4), not a consequence of the quotient polynomial (9).

So the heavy residue class having total multiplicity \(n-D\) does not, by itself, force every low-index witness to be the unique maximum-multiplicity root: one first needs a theorem controlling these binomial-kernel coefficients or the higher \(p\)-adic digits of the Appell sequence. This is the precise algebraic obstruction to the naive “single heavy cluster, hence all early witnesses equal the heavy root” argument.

This distinction matters: at the critical index \(D\), \(P_D\) has no common root with \(F_{p,b,e}\) in characteristic zero, but its reduction does have common roots with \(H_{p,b}^q\). The residue quotient alone cannot see the failed lift equation.

### The construction also realizes the first later quotient marker

For this quotient,
\[
N=m=p^{b+1}+p^b+1,\qquad
N-1=p^b(p+1),
\]
so
\[
v_p(N-1)=b,\qquad p^{v_p(N-1)}=p^b.
\]
This is exactly the first later index singled out by the branch's Lucas analysis of the exceptional quotient. More explicitly,
\[
H_{p,b}^{[m-1]}(X)=mX=X,\qquad
H_{p,b}^{[m-p^b]}(X)=\binom m{p^b}X^{p^b}=X^{p^b},
\]
while
\[
H_{p,b}^{[m-d]}(X)=H_{p,b}^{[a]}(X)=X^d-1.
\]
Thus the quotient has two nonzero high-order derivative markers at the heavy root \(0\), namely \(\ell=1,p^b\), and its critical marker at \(\ell=d=p^b+1\) is supported on the nonzero root classes. All other high-order quotient derivatives vanish identically.

The corresponding complementary indices in the degree-\(n\) lift are
\[
k=q,\qquad k=qp^b=D-q,\qquad k=D.
\]
For the explicit two-term lift (4), the normalized Appell polynomials at these indices are
\[
P_q=X^q,\qquad P_{qp^b}=X^{qp^b},\qquad P_D=X^D-1.
\]
So this near-CA model survives not only the first quotient marker but also the later \(p^{v_p(N-1)}\)-marker: the first two are witnessed at the heavy root, while the critical nonzero-residue marker is precisely the one failed in characteristic zero.

For an arbitrary characteristic-zero lift with this exact first residue profile and deficiency \(D\), the zero residue block has total mass \(qa=n-D=M\). A maximum-multiplicity root must lie in that block, and its multiplicity already exhausts the block mass; hence it is the **only** root label reducing to zero. The two nonzero quotient derivatives above therefore force their original witnesses to be this same exact maximum root. In coordinates where that root is zero, this gives the exact coefficient identities
\[
b_q=P_q(0)=0,\qquad b_{qp^b}=P_{qp^b}(0)=0.
\]
The critical witness for \(k=D\), by contrast, must reduce to one of the nonzero \(d\)-th-root classes.

This does not establish the same Appell formulas for an arbitrary lift. The binomial-kernel freedom above is why the general problem remains: the quotient forces the two marked witnesses to reduce to the heavy class, but the many coefficients invisible in \(\bar f\) can still alter the intervening Appell polynomials. A successful lift argument must control those coefficients together with the final nonzero-class witness.

## 4. An infinite family clearing the recorded prime-power deficiency tests

Now specialize to \(p=2\), \(e=1\). Then
\[
d=2^b+1,\qquad a=2^{b+1},\qquad
m=3\cdot2^b+1,\qquad q=2,\qquad
n=2m,\qquad D=2d.
\tag{10}
\]
Take
\[
b\ge7,\qquad b\equiv1\pmod3.
\tag{11}
\]
Since \(2^3\equiv1\pmod7\), this gives \(2^b\equiv2\pmod7\), so
\[
7\mid m=3\cdot2^b+1.
\]
We claim that \(m\) is not a pure power of \(7\), so it has at least two distinct prime factors. Suppose instead \(m=7^s\). As \(b\ge7\), \(m\equiv1\pmod8\), forcing \(s\) even. The \(2\)-adic LTE formula then gives
\[
b=v_2(7^s-1)
=v_2(7-1)+v_2(7+1)+v_2(s)-1
=3+v_2(s).
\]
Hence \(s\ge2^{b-3}\). But
\[
7^{2^{b-3}}>3\cdot2^b+1\qquad(b\ge7):
\]
the inequality is true at \(b=7\), and its induction step follows by squaring the left side and using
\((3\cdot2^b+1)^2>3\cdot2^{b+1}+1\).
This contradicts \(m=7^s\).

Let \(Q=\ell^{v_\ell(m)}\) be any exact odd-prime-power divisor of \(m\). Since \(m\) has at least two prime factors, \(m/Q>1\); it is odd and not divisible by \(3\), so \(m/Q\ge5\). Thus
\[
Q\le\frac m5.
\]
On the other hand,
\[
\delta=D=2(2^b+1)
>\frac{3(3\cdot2^b+1)}5
=\frac{3m}5.
\]
It follows that
\[
\boxed{\delta>3Q}
\]
for every odd exact prime-power divisor \(Q\) of \(m\). The only dyadic exact prime-power divisor of \(n=2m\) is \(Q=2\), and \(\delta>6\). Hence this infinite family clears all the branch's recorded \(2Q\) lower bounds and all applicable \(3Q\) quotient-deficiency-two tests, while still failing exactly one characteristic-zero derivative equation.

For \(b=7\), the explicit instance is
\[
m=385=5\cdot7\cdot11,\quad n=770,\quad D=258,
\]
\[
H(X)=X^{256}(X^{129}-1)\quad\text{over }\mathbb F_2,
\]
\[
F(X)=X^{770}-\binom{770}{258}X^{512}\quad\text{over }\mathbb Z.
\]
The quotient \(H\) has degree \(385\), profile \((256,1^{129})\), and \(130\) distinct roots. The near-CA lift has profile \((512,1^{258})\), deficiency \(258\), and \(259\) distinct roots. Its failed complementary index is exactly \(258\).

For this degree the exact prime-power factors of \(770\) are \(2,5,7,11\). The lower bounds \(\delta\ge2Q\) are all satisfied. The \(Q=11\) cofactor is \(70\equiv4\pmod{11}\), outside the deficiency-two exceptional set, but \(\delta=258\) is already much larger than \(3Q=33\). For \(Q=5,7\), the corresponding quotient residues lie in their deficiency-two exceptional sets; again \(\delta\) is larger than \(3Q\).

The same argument gives infinitely many values of \(b\) satisfying (11), so the quotient root count \(2^b+2\) and the near-CA lift root count \(2^{b+1}+3\) are both unbounded.

## 5. What this hostile family rules out—and what it does not

The family proves that the following information, even taken together, is insufficient by itself to close the unrestricted gap:

- the Frobenius quotient is nonmonomial Hasse–Casas–Alvero;
- the quotient degree is prime to the residue characteristic;
- the quotient satisfies every proper Hasse derivative condition;
- the quotient has arbitrarily many distinct roots;
- the original high-index normalized Appell sequence has a root in the residue root set at every index;
- the deficiency clears the recorded \(2Q\) lower bound for every exact prime-power divisor and the available \(3Q\) quotient-deficiency-two bounds along the infinite \(p=2\) subfamily.

The characteristic-zero lift still fails exactly one derivative. Therefore this is not a counterexample to the Casas–Alvero conjecture, nor a proof that a correction of its coefficients is possible. It is an exact obstruction to any strategy that tries to derive the missing uniform upper bound from first-residue quotient CA data, first-residue Appell root-cover, and these prime-power deficiency lower bounds alone.

A successful continuation must use higher \(p\)-adic digits of the critical witness equation, or couple several exact lift equations while retaining the individual marked witness labels. The two-term lift is particularly sharp: all complementary derivative conditions except the single index \(D\) vanish at the heavy root \(0\), and the critical derivative at \(D\) misses all roots by the exact nonzero scalar \(C-1\). The missing ingredient is a theorem showing that additional coefficients/witnesses cannot repair this critical equation while preserving the others.

No new Lean theorem or CI result is claimed here. The finite Lean certificate in the related draft PR checks two explicit finite-field examples, not the all-prime family or its p-adic transfer.
