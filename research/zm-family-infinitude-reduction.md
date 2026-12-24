# ZM-family reduction for odd-order Leinster infinitude

## 1. A parameterized core

Let (m) be odd and coprime to (3), and let (k\geq 1). Consider a Zassenhaus metacyclic group
\[
G=\operatorname{ZM}(m,3^k,r)
=\langle a,b\mid a^m=b^{3^k}=1,\ b^{-1}ab=a^r\rangle,
\]
where
\[
\gcd(m,r-1)=1,\qquad r^{3}=1\pmod m,\qquad r\not\equiv1\pmod m.
\]
The action of (b) has image of order (3), and its kernel in the complement has order (3^{k-1}).

For (d\mid 3^k), De Medts--Maróti's normal-subgroup formula uses
\[
e(d)=\gcd(r^d-1,m).
\]
Under the displayed action assumptions, (e(1)=1), while (e(d)=m) for every divisor (d>1) of (3^k). Summing the normal-subgroup orders gives
\[
|G|=3^k m,
\qquad
D(G)=3^k m+\sigma(m)(1+3+\cdots+3^{k-1})
=3^k m+\frac{3^k-1}{2}\sigma(m).
\]
Thus
\[
\delta(G)=1+\frac{3^k-1}{2\cdot3^k}\frac{\sigma(m)}m.
\]

This is the general version of the (k=3) core used in the current candidate files. For (m=1729), (sigma(m)=2240), and (D(G)=75803). For (m=87451), (sigma(m)=111216), and (D(G)=3806985).

## 2. Exact cyclic-correction equation

The quotient-centre argument in the Lean development bounds the exponent of the centre of every relevant quotient of (G) by a power of (3). Consequently, a cyclic correction factor (C_n) with (3\nmid n) splits from (G) for the normal-subgroup sum calculation, even when (m) and (n) share primes.

Since (D(C_n)=\sigma(n)), the product (G\times C_n) is Leinster exactly when
\[
\boxed{
\left(3^k m+\frac{3^k-1}{2}\sigma(m)\right)\sigma(n)
=2\cdot3^k mn.
}
\]
Equivalently,
\[
\frac{\sigma(n)}n
=
\frac{2\cdot3^k m}
{3^k m+\frac{3^k-1}{2}\sigma(m)}.
\]

For (k=3), this becomes
\[
\frac{\sigma(n)}n=\frac{54m}{27m+13\sigma(m)}.
\]
The two arithmetic candidates currently recorded are:
- (m=1729), (n=833), with (sigma(m)=2240), (sigma(n)=1026);
- (m=87451), (n=69725=25\cdot2789), with (sigma(m)=111216), (sigma(n)=86490).

Both have (3\nmid n), and both satisfy the boxed equation.

## 3. What would prove infinitude

A sufficient route is to construct infinitely many triples ((m,k,n)) satisfying:

1. (m) admits an order-three scalar action (r\pmod m) with (gcd(m,r-1)=1);
2. (k\geq1), (n) is odd, and (3\nmid n);
3. the exact boxed abundancy equation holds;
4. the resulting group orders (3^k mn) are unbounded.

The current Lean files prove the finite candidate arithmetic and the quotient-centre splitting mechanism for the first core. They do not establish an infinite set of solutions to the boxed equation, nor a uniform parameterized group construction for all such triples.

## 4. Literature context and obstruction

De Medts and Maróti's *Perfect numbers and finite groups*, Theorem 5.7, gives the normal-subgroup formula for ZM-groups used above. Their Section 4 cyclic-extension method reduces construction of further Leinster groups to finding integers with a prescribed abundancy index, and explicitly notes that this arithmetic problem is extremely hard and is related to questions such as odd perfect numbers. They report that they hoped to find infinite families but had only found finitely many examples at the time of writing.

Reference: Tom De Medts and Attila Maróti, *Perfect numbers and finite groups*, especially Theorem 5.7 and Section 4.


## 5. Bounded exact search over the core parameter

A further exact search varied the core parameter m, rather than holding m fixed.
It enumerated every odd m ≤ 10,000,000 whose prime factors are all 1 modulo 3.
For each m it reduced
\[
R_m=\frac{54m}{27m+13\sigma(m)}=\frac{A_m}{B_m}
\]
to lowest terms, retained B_m ≤ 50,000, and tested n=B_m k for
1 ≤ k ≤ 500, subject to n odd and 3 not dividing n. The test was the
integer identity
\[
\sigma(n)=A_m k,
\]
with divisor sums evaluated from exact prime factorizations, not floating
point approximations.

Within these expanded explicit bounds, the only hits were:
- m=1729, n=833, with (A_m,B_m)=(1026,833);
- m=87451, n=69725, with (A_m,B_m)=(17298,13945).

The exact search is reproducible with `python3 research/search_zm_family.py` (standard library only). This is a finite search result only. It does not prove that there are no
other solutions outside the bounds, and it gives no evidence by itself
that the two displayed solutions extend to an infinite family. It does,
however, confirm that the two currently formalised arithmetic candidates
are the only hits in this particular bounded region.

## Noncyclic abelian 3-group complements

The cyclic complement can be generalized. Let A be an abelian 3-group,
let L be an index-3 subgroup, and let V=C_m be cyclic of order coprime
to 3. Let A act on V through A/L≅C3 by a scalar automorphism whose
difference from the identity is invertible. Put

    S(X) = sum_{H ≤ X} |H|.

Then the normal-subgroup classification gives

    D(V ⋊ A) = m*S(A) + (sigma(m)-m)*S(L).

Indeed, the subgroups inside V×L contribute sigma(m)*S(L). Every
normal subgroup not contained in V×L contains V, by surjectivity of
the commutator map V→V, and these subgroups correspond to subgroups
of A not contained in L. Their contribution is m*(S(A)-S(L)).

A second exact search used Hall's subgroup-count formula to compute
S(A) for every abelian 3-group type of order at most 3^8 and every
index-3 kernel type. It varied m up to 1,000,000 (all prime factors
1 mod 3), and tested cyclic corrections n=B*k with B≤50,000 and
k≤500. It again found only the two solutions listed above, both with
A=C27 and L=C9.

The search is reproducible with
`python3 research/search_abelian_3_complements.py`. This remains a
bounded search over cyclic correction factors; it does not rule out
larger complements, nonabelian complements, or noncyclic correction
groups.
