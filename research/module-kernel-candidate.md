# Third odd-order candidate: a mixed elementary-abelian kernel

This note records a group-theoretic proof for the elementary-module arithmetic
certificate in `Leinster/ModuleKernelArithmetic.lean`. It is a finite
candidate, not an infinitude argument. The remaining Lean task is to encode
the semidirect product and formalise the subgroup-order sum below.

## 1. The kernel and the order-three action

Let
\[
V=(C_7)^2\times C_{13}\times C_{19}.
\]
Define an automorphism \(\alpha\) of \(V\) by scalar multiplication
by (2\pmod7) on the two-dimensional 7-primary component, by
(3\pmod{13}) on (C_{13}), and by (7\pmod{19}) on (C_{19}).

The scalar identities are
\[
2^3\equiv1\pmod7,\qquad
3^3\equiv1\pmod{13},\qquad
7^3\equiv1\pmod{19},
\]
and none of the three scalars is 1. Thus \(\alpha\) has exact order
three. Moreover \(\alpha-1\) is invertible on every primary component:
the scalar differences are respectively 1, 2, and 6, all units in their
respective fields. In particular
\[
(\alpha-1)V=V,\qquad C_V(\alpha)=0.
\]

Set
\[
H=V\rtimes_{\alpha} C_3.
\]
This group is nonabelian and has order
\[
|H|=3\cdot7^2\cdot13\cdot19=36,309.
\]

## 2. Exact normal-subgroup classification

Every normal subgroup of \(H\) is either a subgroup of \(V\), or all
of \(H\).

Indeed, let \(N\triangleleft H\) and put \(W=N\cap V\). The
projection of \(N\) to \(C_3\) is either trivial or all of \(C_3\).

- If the projection is trivial, then \(N\le V\), so \(N=W\).
  Conversely, every subgroup \(W\le V\) is normal in \(H\):
  the action is scalar on each primary component, and an additive
  subgroup of an elementary-abelian group is closed under scalar
  multiplication by every field element.

- If the projection is all of \(C_3\), choose \(x\in N\) whose
  projection is a generator of \(C_3\). For every \(v\in V\), the
  commutator \([x,v]\) belongs to \(N\cap V=W\). Up to the harmless
  choice of commutator convention, these commutators are the image of
  \(\alpha-1\). Since \(\alpha-1\) is surjective, \(W=V\).
  Hence \(V\le N\), and surjectivity of the projection gives \(N=H\).

Thus the normal-subgroup order sum is
\[
D(H)=\sum_{W\le V}|W|+|H|.
\]

## 3. Subgroup-order sum of the kernel

Every subgroup of \(V\) splits as the product of its primary
components, since the three component orders are pairwise coprime.
Therefore the subgroup-order sum is multiplicative across these
components.

For \((C_7)^2\), the subgroups are the zero subgroup, the whole
two-dimensional space, and its eight one-dimensional subspaces.
Consequently
\[
\sum_{W\le(C_7)^2}|W|
=1+8\cdot7+49=106.
\]
For the cyclic prime-order factors,
\[
\sum_{W\le C_{13}}|W|=1+13=14,\qquad
\sum_{W\le C_{19}}|W|=1+19=20.
\]
It follows that
\[
\sum_{W\le V}|W|=106\cdot14\cdot20=29,680,
\]
and hence
\[
D(H)=29,680+36,309=65,989.
\]

## 4. The cyclic correction and exact Leinster identity

Take
\[
n=103,697=11^2\cdot857,
\]
where 857 is prime. Then
\[
\sigma(n)=(1+11+11^2)(1+857)=133\cdot858=114,114.
\]
The orders \(|H|=3\cdot7^2\cdot13\cdot19\) and
\(n=11^2\cdot857\) are coprime. The coprime direct-product
normal-subgroup-sum theorem therefore applies:
\[
D(H\times C_n)=D(H)\sigma(n)
=65,989\cdot114,114
=7,530,268,746.
\]
Meanwhile
\[
2|H\times C_n|
=2\cdot36,309\cdot103,697
=7,530,268,746.
\]
Thus, subject to the standard coprime-product theorem, this is an
odd-order nonabelian Leinster group of order
\[
\boxed{3,765,134,373}.
\]

## 5. Formalisation status and next lemmas

The arithmetic identities and primality of 857 are checked in
`Leinster/ModuleKernelArithmetic.lean`. The group-theoretic proof above
is not yet formalised. The shortest formal route appears to be:

1. Define the scalar automorphism \(\alpha\) on the finite abelian
   group \(V\), and prove \(\alpha^3=1\) and
   \(\operatorname{ker}(\alpha-1)=0\).
2. Prove the normal-subgroup dichotomy using the projection to \(C_3\)
   and surjectivity of the commutator map \(\alpha-1\).
3. Prove the subgroup-order sum of \((C_7)^2\) is 106 by classifying
   its subgroups as the zero space, eight lines, and the whole space.
4. Combine the primary subgroup sums and apply the coprime product
   theorem with \(C_{103697}\).

This supplies another rigorously checkable finite target, but it does not
produce a parameterised family and must not be presented as progress
toward infinitude without a separate construction.


## 6. Variable-prime version and an abundancy obstruction

The same construction works formally at the group-theoretic level with
\[
V_p=(C_p)^2\times C_{13}\times C_{19},
\]
for a prime \(p\equiv1\pmod3\), \(p\notin\{13,19\}\). Choose any
nonidentity cube root of unity in \(\mathbb F_p\), and use the fixed
scalars 3 and 7 on the 13- and 19-components. Every scalar difference
from 1 is nonzero, so the action has order three and \(\alpha-1\)
is invertible. The same normal-subgroup argument applies.

The kernel subgroup-order sum and core order are
\[
\sum_{W\le V_p}|W|=280(2p^2+p+1),\qquad |H_p|=741p^2.
\]
Thus
\[
D(H_p)=1301p^2+280p+280,
\qquad
\frac{\sigma(n)}n=
\frac{1482p^2}{1301p^2+280p+280}.
\]
For every admissible prime \(p>7\), this fraction is already in
lowest terms. To see this, write \(B_p=1301p^2+280p+280\).
First, \(\gcd(p,B_p)=\gcd(p,280)=1\). Also \(B_p\) is odd and
\(B_p\equiv1\pmod3\). Modulo 13, the polynomial defining \(B_p\)
is \(p^2+7p+7\), whose discriminant is \(8\pmod{13}\), a
quadratic nonresidue. Modulo 19 it is \(9p^2+14p+14\), whose
discriminant is \(-4\pmod{19}\), also a quadratic nonresidue because
\(19\equiv3\pmod4\). Thus none of \(2,3,13,19\) divides \(B_p\).
Since \(1482=2\cdot3\cdot13\cdot19\), we obtain
\(\gcd(1482p^2,B_p)=1\). The exceptional \(p=7\) has gcd 7.

For the right-hand side in lowest terms, put
\[
A_p=1482p^2,\quad B_p=1301p^2+280p+280,\quad
g_p=\gcd(A_p,B_p),\quad d_p=B_p/g_p.
\]
Any integer solution \(n\) must be divisible by \(d_p\), because the
reduced denominator of \(\sigma(n)/n\) divides \(n\).

A necessary condition is therefore
\[
\boxed{\frac{\sigma(d_p)}{d_p}\le
\frac{A_p}{B_p}.}
\]
Indeed, if \(d_p\mid n\), multiplicativity of the abundancy index
\(\sigma(m)/m\) shows that it cannot decrease when prime exponents
are raised or new prime factors are added. Hence
\(\sigma(d_p)/d_p\le\sigma(n)/n\).

An exact-arithmetic bounded scan over all primes
\(7\le p<1000000\), \(p\equiv1\pmod3\), \(p\notin\{13,19\}\),
tested 39,229 parameters. Factoring \(B_p\) and evaluating its divisor
sum exactly, 172 parameters violate the necessary inequality. The first
violations are
\[
2251,3361,4483,14713,19927,24943,25339,25867,35911,37957.
\]
For each such parameter, the corresponding correction equation has
no solution, regardless of the size of \(n\). This is a genuine
per-parameter exclusion, but the scan is finite and does not imply
that all sufficiently large parameters fail. Many parameters in the
tested interval survive the obstruction, and the criterion alone does
not construct a correction or prove infinitude. The test is simply
\(\sigma(B_p)>1482p^2\) for \(p>7\), so it can be reproduced using
integer factorisation and an exact divisor-sum computation.

At \(p=7\), \(g_p=7\), \(d_p=9427=11\cdot857\), and the known
correction \(n=11^2\cdot857\) satisfies the equation. This is a useful
check that the reduction by \(g_p\) is essential.

There is also a uniform 2-adic restriction. For every admissible \(p\),
the reduced numerator \(A_p/g_p\) has 2-adic valuation one, while the
reduced denominator and correction \(n\) are odd. Thus
\(v_2(\sigma(n))=1\). For odd \(n=\prod r_i^{e_i}\), the local sum
\(\sigma(r^e)\) is even exactly when \(e\) is odd. Hence exactly one
prime exponent is odd. If it is \(e\) at the prime \(q\), LTE gives
\[
v_2(\sigma(q^e))=v_2(q+1)+v_2(e+1)-1.
\]
Since this valuation is one, both terms on the right before subtracting
one must equal one. Therefore
\[
n=q^{4a+1}z^2,\qquad q\equiv1\pmod4,\qquad \gcd(q,z)=1.
\]
This is a necessary shape for every correction, not a restriction on the
prime-exponent parity of \(d_p\): divisibility \(d_p\mid n\) permits
the exponents in \(n\) to be larger than those in \(d_p\).
