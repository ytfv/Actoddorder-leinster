# Cyclic-square core: arithmetic and abelian-core obstructions

Date: 2026-12-25

## The conditional construction target

The Lean file Leinster/CyclicSquareTarget.lean verifies the following
conditional reduction. If an odd-order nonabelian group \(B\) exists with
\[
|B|=r^2+r+1,\qquad D(B)=2r^2
\]
for an odd prime \(r\), then \(B\times C_{r^2}\) is an odd-order
nonabelian Leinster group. The cyclic correction has
\[
D(C_{r^2})=1+r+r^2,
\]
and
\[
(2r^2)(1+r+r^2)=2(r^2+r+1)r^2.
\]
Also \(\gcd(r^2,r^2+r+1)=1\), so the normal-subgroup order sum
factors across this direct product.

The Lean development proves the product implication and several
obstructions, but it does not construct \(B\).

## New necessary condition if the core is abelian

Suppose that \(B\) is abelian and
\[
|B|=N=r^2+r+1,\qquad D(B)=2r^2.
\]
Write \(B=\prod_{q\mid N}B_q\), where \(|B_q|=q^{e_q}\). Since every
subgroup of an abelian group splits into its Sylow components,
\[
D(B)=\prod_{q\mid N}D(B_q).
\]
For each \(q\), every nontrivial subgroup of the \(q\)-group \(B_q\)
has order divisible by \(q\). Therefore
\[
D(B_q)\equiv1\pmod q,\qquad D(B_q)\ge1+q^{e_q}>2.
\]
In particular, each \(D(B_q)\) divides \(2r^2\).

First, \(3\nmid N\). If \(3\mid N\), then \(r\equiv1\pmod3\), and
writing \(r=3k+1\) gives
\[
N=3(3k^2+3k+1),
\]
so \(v_3(N)=1\). Then \(B_3\cong C_3\), whence
\(D(B_3)=1+3=4\). This would make \(4\mid D(B)=2r^2\), impossible
because \(r\) is odd.

Now let \(q>3\) be any prime divisor of \(N\). Since
\[
r^3-1=(r-1)(r^2+r+1)
\]
and \(r\not\equiv1\pmod q\), the multiplicative order of \(r\)
modulo \(q\) is exactly \(3\). The positive divisors of \(2r^2\)
larger than \(2\) are \(r,r^2,2r,2r^2\). Since
\(D(B_q)\equiv1\pmod q\), it cannot equal \(r\) or \(r^2\), as
that would give \(r\) order \(1\) or \(2\) modulo \(q\). Thus
\[
D(B_q)\in\{2r,2r^2\}.
\]
It follows that \(q\mid 2r-1\) or \(q\mid2r^2-1\). But
\[
4N-(2r-1)(2r+3)=7,
\]
and, modulo \(N\), \(2r^2-1\equiv-(2r+3)\). Hence in either case
\(q\mid7\), so \(q=7\).

We have proved that every prime divisor of \(N\) is \(7\), and hence
\[
\boxed{r^2+r+1=7^b.}
\]
Moreover, \(D(B)=D(B_7)=2r^2\equiv1\pmod7\), so
\(r\equiv2\pmod7\). Since \(N\equiv3\pmod4\), the exponent \(b\)
is odd. For an odd prime \(r\ge3\), \(N>7\), so \(b\ge3\).

Thus an abelian core is possible only in the very special residual
Diophantine case
\[
r\text{ an odd prime},\qquad r\equiv2\pmod7,\qquad
r^2+r+1=7^b\quad(b\ge3\text{ odd}).
\]
Now apply the established theorem of Estes, Guralnick, Schacher and Straus:
the only positive-integer solutions of \(y^n=x^2+x+1\), with \(n>1\),
are \((x,y,n)=(18,7,3)\). This is stated as Lemma 4 in Broughan,
Delbourgo and Zhou (INTEGERS 13 (2013), A39), citing Estes et al.,
Pacific J. Math. 118 (1985), 359--367. Since \(r\) is prime and at least
3, it cannot equal 18. The residual case is therefore impossible, and
**no abelian core can meet the cyclic-square target**.

## Existing Lean obstructions

The Lean file proves that a core with exactly three normal subgroups
cannot meet the target once \(r\ge5\). Independently, the target equations
imply that the sum of proper normal subgroup orders is
\(r^2-r-1>2|B|/3\) for \(r\ge7\). Since every proper subgroup of an
odd-order group has order at most \(|B|/3\), there must be at least three
proper normal subgroups (including the trivial subgroup).

Thus the core cannot have exactly three normal subgroups.

## Pell candidates and the prime obstruction

Leinster/CyclicSquarePell.lean constructs an infinite strictly increasing
sequence with
\[
r_n^2+r_n+1=3s_n^2,
\]
where both coordinates are odd and \(r_n\equiv1\pmod3\). This is an
infinite sequence of numerical core orders, but it does **not** prove
that infinitely many \(r_n\) are prime. The first terms already show
that primality is not automatic:
\[
(r_n,s_n)=(1,1),(313,181),(60817,35113),
(11798281,6811741),(2288805793,1321442641),\ldots
\]
For example, \(60817=61\cdot997\) and
\(11798281=11\cdot877\cdot1223\). The conditional infinitude theorem
requires prime \(r_n\), because the correction formula
\(D(C_{r_n^2})=1+r_n+r_n^2\) uses primality.

There is also a group-theoretic obstruction when \(s_n=p\) is prime.
For \(p\ge7\), a group of order \(3p^2\) has a normal Sylow
\(p\)-subgroup \(P\) (its number divides \(3\) and is \(1\) modulo
\(p\)), and Schur--Zassenhaus gives \(G=P\rtimes C_3\). The group
\(P\) is either \(C_{p^2}\) or \(C_p\times C_p\). For nontrivial
actions of \(C_3\), the possibilities are:

- \(P=C_{p^2}\) with nontrivial order-three action, giving
  \(D(G)=1+p+4p^2\);
- \(P=C_p^2\) with scalar nontrivial action, giving
  \(D(G)=1+p+5p^2\);
- \(P=C_p^2\) with two distinct nontrivial eigenvalues, giving
  \(D(G)=1+2p+4p^2\);
- \(P=C_p^2\) with eigenvalues \(1\) and a primitive cube root, giving
  \(D(G)=1+5p+4p^2\);
- the irreducible action (possible when \(p\equiv2\pmod3\)) has
  exactly three normal subgroups and is excluded by
  cyclicSquare_three_normal_subgroup_obstruction.

The four reducible-action sums are exactly the cases excluded by
cyclicSquare_four_cases_too_small. The trivial action is abelian and
is not an admissible core. Thus prime-square Pell parameters with
\(s_n=p\ge7\) cannot supply the required core. The group classification
argument is recorded here but has not yet been formalized as a single
Lean theorem.

When \(s_n\) is composite, the order \(3s_n^2\) is not covered by this
prime-square classification. Those cases remain open in this route;
the Pell recurrence alone does not resolve them.

## Status

The product construction is formally verified conditionally. The abelian
case for the core is now eliminated using the cited exponential-Diophantine
theorem. The remaining task is to construct a nonabelian core (or rule out
all such cores) and then address the prime/Pell-family infinitude issue.


## The correction group cannot avoid primality at order \(r^2\)

The prime condition is not merely an artefact of choosing a cyclic
correction. Suppose an arbitrary finite odd-order group \(K\) satisfies
\[
|K|=r^2,\qquad D(K)=1+r+r^2.
\]
The sum of the orders of its nontrivial proper normal subgroups is then
exactly \(r\). Choose a maximal proper normal subgroup \(M\). By the
Feit--Thompson odd-order theorem, the simple quotient \(K/M\) is cyclic
of prime order \(p\). Writing \(m=|M|\), we have
\[
pm=r^2,\qquad m\le r.
\]
The Lean arithmetic lemma
\[
\texttt{prime\_of\_square\_index\_bound}
\]
in Leinster/CyclicSquareCorrectionPrime.lean proves from these conditions
that \(r\) itself is prime. Thus no arbitrary odd-order correction group
of order \(r^2\) with the required normal-subgroup sum can rescue a
composite Pell parameter. This application uses Feit--Thompson; the
elementary index arithmetic is what the Lean file formalizes.


The same argument gives a useful bound for a larger correction. If
\[
|K|=r^2u,\qquad D(K)=u(r^2+r+1),
\]
then the sum of nontrivial proper normal subgroup orders is
\(u(r+1)-1\). For a maximal normal subgroup \(M\) of order \(m\) and
prime quotient index \(p\), this gives
\[
pm=r^2u,\qquad m+1\le u(r+1).
\]
The Lean theorem
\(\texttt{prime\_index\_ge\_square\_ratio\_parameter}\) proves
\(p\ge r\). If \(r\) is composite, then \(p\nmid r\), so \(p\mid u\)
and therefore
\[
u\ge r,\qquad |K|\ge r^3.
\]
Thus any correction of this exact abundancy for a composite Pell
parameter must be at least \(r^3\) in order; the minimal \(r^2\)
correction forces \(r\) prime.
