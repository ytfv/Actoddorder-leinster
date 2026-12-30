# Unbounded-root-count Frobenius quotients with exact one-equation near-CA lifts

**Status:** Explicit all-degree hostile family, not a characteristic-zero Casas–Alvero counterexample. It gives prime-to-\(p\) Hasse–CA quotients with arbitrarily many distinct roots and pairs them with exact characteristic-zero polynomials that satisfy every proper CA derivative condition except one. It is designed to test the growing-root-count obstruction: the full first-residue Frobenius quotient and normalized Appell root-cover can remain valid while one exact characteristic-zero equation fails.

The construction is a special parameter sequence in the general modular family \(X^{m-d}(X^d-1)\) recorded in prime_power_quotient_deficiency_two.md, combined with the near-CA lift template in higher_frobenius_deficiency_lift_obstruction.md. The new point is that the tail exponent is prime to \(p\), so its roots are all distinct and their number tends to infinity.

## 1. An unbounded family of characteristic-\(p\) quotients

Fix a prime \(p\) and an integer \(b\ge1\). Set
\[
d=p^b+1,\qquad a=p^{b+1},\qquad m=a+d=p^{b+1}+p^b+1.
\]
Then \(p\nmid ad m\), \(a>d\), and
\[
\binom md=\binom ma\equiv1\pmod p.
\tag{1}
\]
For the congruence, the base-\(p\) digits of \(m\) are \(1\) in positions \(0,b,b+1\), while the digits of \(d\) are \(1\) in positions \(0,b\) and \(0\) in position \(b+1\). Lucas's theorem gives the product \(1\cdot1\cdot1=1\).

Over \(\overline{\mathbb F}_p\), define
\[
H_{p,b}(X)=X^a(X^d-1)=X^m-X^a.
\tag{2}
\]
Because \(p\nmid d\), the polynomial \(X^d-1\) has exactly \(d\) distinct nonzero roots. Since \(a>d\), the complete root-multiplicity profile of \(H_{p,b}\) is
\[
(a,\underbrace{1,\ldots,1}_{d}),
\]
so
\[
\deg H_{p,b}=m,\qquad
\delta(H_{p,b})=d=p^b+1,\qquad
r(H_{p,b})=d+1=p^b+2.
\tag{3}
\]
In particular, the quotient degree is prime to \(p\), while its number of distinct roots is unbounded as \(b\to\infty\) for fixed \(p\).

### Every proper Hasse derivative has a common root

For \(1\le j<a\),
\[
H_{p,b}^{[j]}(X)
=\binom mjX^{m-j}-\binom ajX^{a-j},
\]
and both exponents are positive. Thus zero is a common root of \(H_{p,b}\) and \(H_{p,b}^{[j]}\).

At the critical order \(j=a\), equation (1) gives
\[
H_{p,b}^{[a]}(X)
=\binom maX^d-1
=X^d-1,
\]
which divides \(H_{p,b}\).

For \(a<j<m\), the lower monomial \(X^a\) disappears and
\[
H_{p,b}^{[j]}(X)=\binom mjX^{m-j},
\]
so zero is again a common root (also when the derivative is identically zero).

Therefore \(H_{p,b}\) is a nonmonomial Hasse–Casas–Alvero polynomial over characteristic \(p\), of degree \(m\) prime to \(p\), with \(p^b+2\) distinct roots.

## 2. A characteristic-zero near-CA lift with the same growing root count

Let \(e\ge1\), put
\[
q=p^e,\qquad n=qm,\qquad D=qd,\qquad
C=\binom{n}{D},
\]
and define the monic integer polynomial
\[
F_{p,b,e}(X)=X^n-CX^{n-D}.
\tag{4}
\]
Here \(C>1\). Its roots are zero, with multiplicity
\[
n-D=q(m-d)=qa,
\]
and the \(D\) distinct solutions of \(X^D=C\), each simple. Since \(a>d\), its exact profile is
\[
(qa,\underbrace{1,\ldots,1}_{D}),
\qquad
\delta(F_{p,b,e})=D=q(p^b+1),
\qquad
r(F_{p,b,e})=D+1.
\tag{5}
\]
Thus this characteristic-zero near-CA family itself has an unbounded number of distinct roots.

### Exactly one derivative condition fails

Use the complementary index \(k\), so the tested Hasse derivative has order \(n-k\).

- If \(1\le k<D\), then \(n-k>n-D=qa\), and the lower monomial in (4) is annihilated. Hence
  \[
  F_{p,b,e}^{[n-k]}(X)=\binom nkX^k,
  \]
  with common root zero.

- If \(k=D\), then
  \[
  F_{p,b,e}^{[n-D]}(X)=C(X^D-1).
  \]
  The roots of \(F_{p,b,e}\) are zero and the solutions of \(X^D=C\). Since \(C>1\), none is a root of \(C(X^D-1)\). Thus this is the unique failed CA derivative condition.

- If \(D<k<n\), then \(n-k<qa\). Both terms of the derivative have a factor \(X^{k-D}\), so zero is again a common root.

Consequently (4) satisfies all \(n-2\) proper derivative conditions except exactly the one at complementary index \(D\). It is not a CA polynomial and is not a counterexample.


### General lift lemma for a two-block modular quotient

The preceding construction is a special case of a general exact lift template. Let \(p\) be prime and let \(m,d\) satisfy
\[
1\le d\le m-2,\qquad p\nmid d,\qquad \binom md\equiv1\pmod p.
\]
Put \(a=m-d\), and suppose \(a\ge2\). Then
\[
H(X)=X^a(X^d-1)
\]
is a nonmonomial Hasse–CA polynomial over \(\overline{\mathbb F}_p\), with profile \((a,1^d)\). The proof is the same three-range Hasse calculation as in §1: zero witnesses orders \(j<a\) and \(j>a\), while \(H^{[a]}=X^d-1\) divides \(H\).

For any \(q=p^e\), \(e\ge1\), set
\[
n=qm,\qquad D=qd,\qquad C=\binom{n}{D},\qquad
F(X)=X^n-CX^{n-D}.
\]
Lucas's theorem gives \(C\equiv\binom md\equiv1\pmod p\); in particular \(C>1\) as an integer. The polynomial \(F\) has profile \((qa,1^D)\), deficiency \(D\), and \(D+1\) distinct roots.

For each complementary index \(1\le k\le n-1\), the exact Hasse derivative is
\[
F^{[n-k]}(X)=
\begin{cases}
\binom nkX^k,&k<D,\\[2pt]
C(X^D-1),&k=D,\\[2pt]
X^{k-D}\left(\binom nkX^D-
 C\binom{n-D}{k-D}\right),&k>D.
\end{cases}
\]
Thus zero is a common root for every \(k\ne D\). At \(k=D\), no root of \(F\) is a root of \(C(X^D-1)\): the roots of \(F\) are \(0\) and the solutions of \(X^D=C\), whereas the derivative vanishes exactly when \(X^D=1\). Since \(C>1\), this one derivative condition fails and all others hold.

Moreover,
\[
\overline F=X^{qm}-X^{q(m-d)}
=(X^m-X^{m-d})^q=H^q.
\]
In the binomial-normalized expansion of \(F\), the only nonzero lower coefficient is \(b_D=-1\), so its normalized Appell polynomials satisfy \(P_k=X^k\) for \(k<D\) and \(P_D=X^D-1\). Hence this general lift retains complete first-residue witness coverage through the entire deficiency range while missing exactly one characteristic-zero equation.

This lemma is exact and general, but it is a **near-CA construction**, not a Casas–Alvero counterexample. It shows that any attempt to rule out the modular two-block quotient family must use more than the first residue and its high-index Appell cover.


### The first p-adic cluster layer and the unique failed witness

The near-CA lift also realizes the full prime-power cluster pattern explicitly. Since \(C\equiv1\pmod p\), the nonzero-root factor has reduction
\[
\overline{X^D-C}=X^{qd}-1=(X^d-1)^q.
\]
Because \(p\nmid d\), the \(d\) roots of \(X^d-1\) are distinct. All roots of \(X^D-C\) are \(p\)-adic units, and factorization into linear factors over an algebraic closure shows that exactly \(q\) of the \(D=qd\) distinct characteristic-zero roots reduce to each root of \(X^d-1\). Thus the first residue partition consists of:
- the zero cluster, of total multiplicity \(qa\);
- \(d\) nonzero clusters, each containing exactly \(q\) simple roots.

Every block has total multiplicity divisible by \(q\), and the number \(d+1\) of first-residue clusters is unbounded in the special family. This is an actual integral polynomial realizing the full cluster-mass divisibility pattern, not merely an abstract partition.

At the exceptional complementary index \(D\), the derivative is \(C(X^D-1)\). Its \(D\) roots of unity reduce to the same \(d\) residue classes, with \(q\) roots in each. Hence modulo \(p\), the critical derivative has exactly the same root cover as the nonzero roots of \(F\). But over characteristic zero the two sets are disjoint:
\[
X^D=C,\qquad X^D=1
\]
cannot hold simultaneously because \(C>1\). The first residue therefore records a complete witness *shadow* in every light cluster but not an exact marked common root. This pinpoints the extra information that a successful lift argument must capture: the higher \(p\)-adic digits of the critical derivative/root equations, not just the cluster masses or residue witness labels.


For the dyadic infinite subfamily with \(q=2\), the separation appears at the very next coefficient digit. If \(b\ge2\), write \(s=2^b\). Then
\[
\binom{3s}{s}
=\binom{3s/2}{s/2}
 \prod_{j=1}^{s/2}\frac{2s+2j-1}{2j-1}
\equiv \binom{3s/2}{s/2}\pmod8,
\]
because \(8\mid2s\) and every odd numerator in the product is congruent to its denominator modulo \(8\). Starting from \(\binom62=15\equiv7\pmod8\), induction gives
\[
\binom{3s}{s}\equiv7\pmod8.
\]
As \(s\equiv0\pmod4\),
\[
\binom{m}{d}
=\binom{3s+1}{s+1}
=\frac{3s+1}{s+1}\binom{3s}{s}
\equiv3\pmod4.
\]
For odd \(m\), a direct product decomposition gives
\[
\frac{\binom{2m}{2d}}{\binom md}
=\prod_{j=0}^{d-1}
\frac{2(m-d+j)+1}{2j+1}
\equiv(-1)^{d(m-d)}=1\pmod4,
\]
since \(d\) and \(m-d\) have opposite parity. Hence for \(q=2\),
\[
\boxed{C=\binom{2m}{2d}\equiv3\pmod4,\qquad v_2(C-1)=1.}
\]
So the common residue-root cover at the critical derivative is lost already modulo \(4\), even though it is exact modulo \(2\). This is a concrete second-digit separation calculation, not a general proof that arbitrary higher coefficients in a true CA lift cannot repair the missing equation.



## 3. The first residue is the full high-root-count quotient

Since \(q=p^e\), Lucas's theorem and (1) give
\[
C=\binom{qm}{qd}\equiv\binom md\equiv1\pmod p.
\]
Therefore
\[
\begin{aligned}
\overline{F_{p,b,e}}(X)
&=X^{qm}-X^{qa}\\
&=(X^m-X^a)^q\\
&=H_{p,b}(X)^q.
\end{aligned}
\tag{6}
\]
So the characteristic-\(p\) quotient of the near-CA lift is exactly the nontrivial Hasse–CA polynomial (2), with \(p^b+2\) distinct roots.

There is also a complete first-residue Appell cover through the entire high-derivative range. In the binomial-normalized expansion
\[
F_{p,b,e}(X)=\sum_{j=0}^n\binom nj b_jX^{n-j},
\]
the only nonzero \(b_j\) with \(j>0\) is \(b_D=-1\). The associated normalized degree-\(k\) Appell polynomial
\[
P_k(X)=\sum_{j=0}^k\binom kjb_jX^{k-j}
\]
is
\[
P_k(X)=X^k\quad(1\le k<D),\qquad
P_D(X)=X^D-1.
\tag{7}
\]
Thus every \(P_k\) for \(1\le k\le D=\delta(F_{p,b,e})\) has a root among the residue roots \(0\) and the roots of \(X^d-1\): use zero for \(k<D\) and any root of \(X^d-1\) for \(k=D\).

Equations (6) and (7) show that neither the full Frobenius quotient nor the entire first-residue high-index Appell root-cover controls the number of distinct roots or forces the final characteristic-zero equation.

## 4. Exact small instances

The table uses \(e=1\), so \(q=p\). The last column is the exact integer \(C=\binom{n}{D}\).

| \(p,b\) | Quotient \(m\) | Quotient profile | Quotient \(r\) | Lift \((n,D)\) | \(C\) |
|---|---:|---|---:|---:|---:|
| \(2,1\) | \(7\) | \((4,1^3)\) | \(4\) | \((14,6)\) | \(3003\) |
| \(2,2\) | \(13\) | \((8,1^5)\) | \(6\) | \((26,10)\) | \(5311735\) |
| \(3,1\) | \(13\) | \((9,1^4)\) | \(5\) | \((39,12)\) | \(3910797436\) |
| \(3,2\) | \(37\) | \((27,1^{10})\) | \(11\) | \((111,30)\) | \(1146483496134661942232538178\) |
| \(5,1\) | \(31\) | \((25,1^6)\) | \(7\) | \((155,30)\) | \(95900719001565255713975523370656\) |

The companion exact verifier checks the characteristic-\(p\) Hasse–CA property by polynomial gcds for each listed quotient. The characteristic-zero near-CA assertions are checked from the exact two-monomial Hasse-derivative formulas above; no numerical root approximations are used.

## 5. What this does and does not show

This is a hostile family for any proposed proof that tries to bound the number of distinct roots of a Frobenius quotient using only:
- its degree being prime to the residue characteristic;
- its being nonmonomial Hasse–CA;
- its maximum root multiplicity and deficiency;
- the common-root conditions for every quotient Hasse derivative;
- the full first-residue Appell root-cover for the original high derivatives.

All those properties coexist here while \(r=p^b+2\) tends to infinity.

The construction does **not** produce a characteristic-zero CA polynomial. The lift (4) fails at exactly one derivative, and a characteristic-zero correction could in principle alter its coefficient \(C\) and the other normalized coefficients. The next viable step must use higher p-adic precision or multiple exact lift equations in a way that cannot be reduced to first-residue quotient data.

The tensor-observability upper bound still grows with the number of distinct roots; this family explains why the quotient step does not, by itself, make that root count bounded. No unrestricted proof or exact counterexample is claimed.


### A composite cofactor example that passes the known prime-power deficiency tests

Take
\[
p=2,\quad b=7,\quad e=1.
\]
Then
\[
d=129,\quad a=256,\quad m=385=5\cdot7\cdot11,\quad
q=2,\quad n=770,\quad D=258.
\]
The quotient
\[
H(X)=X^{256}(X^{129}-1)
\]
is Hasse–CA over characteristic 2, has \(130\) distinct roots, and degree \(385\), which is prime to 2. The near-CA lift is
\[
F(X)=X^{770}-C X^{512},\qquad
C=\binom{770}{258}
\]
with
\[
C=
54613606810522734542926121947426435005533792467645590891094238751804385623916639645639230511896159301157984482634041214778451778219217908587342394276652089284605435485828904797652653025033001646332024869803720175.
\]
Its multiplicity profile is \((512,1^{258})\), so \(\delta=258\) and \(r=259\).

The exact prime-power divisors of \(n=770\) are \(2,5,7,11\). The known lower bounds \(\delta\ge2Q\) read
\[
258\ge4,\quad258\ge10,\quad258\ge14,\quad258\ge22,
\]
so none excludes this profile. At \(Q=11\), the cofactor is \(N=70\equiv4\pmod{11}\), outside
\[
E_{11}=\{1,2,-1\}\cup\{x:x^2-2x-1=0\pmod{11}\}
=\{1,2,10\}.
\]
The stronger quotient deficiency-two consequence therefore requires only \(\delta\ge3Q=33\), also satisfied. At \(Q=5\) and \(Q=7\), the cofactor residues \(154\equiv4\pmod5\) and \(110\equiv5\pmod7\) lie in the corresponding exceptional sets.

In fact, infinitely many \(b\) satisfy the required composite-cofactor condition. Take
\[
b\ge7,\qquad b\equiv1\pmod3.
\]
Since \(2^3\equiv1\pmod7\), we have \(2^b\equiv2\pmod7\), hence \(7\mid m=3\cdot2^b+1\). We claim that \(m\) is not a pure power of \(7\). Suppose \(m=7^k\). Since \(b\ge7\), \(m\equiv1\pmod8\), so \(k\) is even. The 2-adic LTE identity gives
\[
b=v_2(7^k-1)=v_2(7-1)+v_2(7+1)+v_2(k)-1
=3+v_2(k).
\]
Thus \(k\ge2^{b-3}\). But
\[
7^{2^{b-3}}>3\cdot2^b+1\qquad(b\ge7):
\]
the inequality holds at \(b=7\), and squaring its left side preserves it at the next index, since \((3\cdot2^b+1)^2>3\cdot2^{b+1}+1\). This contradicts \(m=7^k\). Therefore \(m\) has at least two distinct prime factors for every \(b\ge7\), \(b\equiv1\pmod3\).

For any such \(b\), let \(Q=\ell^{v_\ell(m)}\) be any exact odd-prime-power divisor of \(m\). The complementary factor \(m/Q\) is odd, greater than one, and not divisible by \(3\), so \(m/Q\ge5\). Thus \(Q\le m/5\). Since
\[
2d=2^{b+1}+2>\frac{3(3\cdot2^b+1)}5=\frac{3m}5,
\]
we obtain \(\delta=2d>3Q\) for every odd-prime power \(Q\), regardless of its exceptional-residue status. The dyadic exact prime power is just \(2\), and \(\delta>4\). Hence this is an **infinite family of unbounded-root-count quotient/near-CA pairs** whose near-CA multiplicity profiles clear the currently recorded \(2Q\) bound for every prime power and every available \(3Q\) quotient-deficiency-two bound.

Some exact instances are:
| \(b\) | \(d\) | \(m=3\cdot2^b+1\) | exact prime-power factors of \(m\) | \(\delta=2d\) | \(3\max Q\) |
|---:|---:|---:|---|---:|---:|
| 7 | 129 | \(385=5\cdot7\cdot11\) | \(5,7,11\) | 258 | 33 |
| 10 | 1025 | \(3073=7\cdot439\) | \(7,439\) | 2050 | 1317 |
| 13 | 8193 | \(24577=7\cdot3511\) | \(7,3511\) | 16386 | 10533 |
| 16 | 65537 | \(196609=7\cdot28087\) | \(7,28087\) | 131074 | 84261 |
| 19 | 524289 | \(1572865=5\cdot7\cdot44939\) | \(5,7,44939\) | 1048578 | 134817 |

The quotient root count in these rows is \(d+1\), and the characteristic-zero near-CA lift root count is \(2d+1\). Their factorizations and the inequalities \(\delta\ge3Q\) are independently checked by the standard-library verifier; the Hasse–CA property of each quotient follows from the symbolic derivative calculation in §1.

Thus this near-CA profile passes all those stated prime-power necessary tests while still failing exactly one characteristic-zero derivative equation. It is not a Casas–Alvero counterexample.
