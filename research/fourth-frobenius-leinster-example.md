# A fourth explicit odd-order Leinster group from a Frobenius factor

Date: 2026-12-25

## Construction

Let
\[
F=C_{127}\rtimes C_7,
\]
where a generator of (C_7) acts on (C_{127}\cong (\mathbb Z/127\mathbb Z,+))
by multiplication by (2). This action is faithful because
\[
2^7=128\equiv1\pmod{127},\qquad 2\not\equiv1\pmod{127}.
\]
Set
\[
u=3^4\cdot11^2\cdot19^2=3,538,161,
\qquad
n=113u=399,812,193.
\]
Then
\[
\boxed{G=F\times C_n}
\]
has order
\[
|G|=889\cdot399,812,193
=355,433,039,577.
\]

The factors (889=7\cdot127) and (n=3^4\cdot11^2\cdot19^2\cdot113)
are coprime.

## Normal-subgroup order sum

The normal subgroups of (F) are exactly
\[
1,\quad C_{127},\quad F.
\]
Indeed, a normal subgroup contained in (C_{127}) is either trivial or
all of (C_{127}), since (127) is prime. If a normal subgroup contains
an element whose (C_7)-coordinate is nontrivial, its commutators with
(C_{127}) fill (C_{127}): for every (1\le j\le6), the action
difference (2^j-1) is nonzero modulo (127), hence invertible. Its
projection to the prime-order group (C_7) is all of (C_7), so the
normal subgroup is (F).

Consequently
\[
D(F)=1+127+889=1017.
\]
Also
\[
\begin{aligned}
\sigma(n)
&=\sigma(3^4)\sigma(11^2)\sigma(19^2)\sigma(113)\\
&=121\cdot133\cdot381\cdot114\\
&=698,983,362.
\end{aligned}
\]
Thus
\[
\frac{\sigma(n)}n
=\frac{698,983,362}{399,812,193}
=\frac{1778}{1017}
=\frac{2|F|}{D(F)}.
\]

Because (|F|) and (n) are coprime, every subgroup of (F\times C_n)
splits across the two factors. The normal-subgroup order sum is therefore
multiplicative:
\[
\begin{aligned}
D(G)
&=D(F)\sigma(n)\\
&=1017\cdot698,983,362\\
&=710,866,079,154\\
&=2\cdot889\cdot399,812,193\\
&=2|G|.
\end{aligned}
\]
The group is nonabelian because (F) is nonabelian. This proves that (G)
is an odd-order nonabelian Leinster group.

Its order factorisation is
\[
|G|=3^4\cdot7\cdot11^2\cdot19^2\cdot113\cdot127.
\]
It is distinct from the three previously recorded examples by order.

## Exact search that found it

The reproducible program is
`research/search_frobenius_parameter_family.cpp`. It searches:
- primes (\ell\le101);
- primes (p_0\le2000) with (p_0\equiv1\pmod\ell);
- odd square corrections (u=k^2\le10^{14}), with
  (\gcd(k,\ell p_0)=1).

For each pair ((\ell,p_0)), put (C=p_0+1+\ell p_0). The required
identity is
\[
C(r+1)\sigma(u)=2\ell p_0ru,
\]
so an integral (r>1) must equal
\[
r=\frac{C\sigma(u)}{2\ell p_0u-C\sigma(u)}.
\]
The search checks this divisibility exactly, then requires (r) prime,
(r\equiv1\pmod4), (r\notin\{\ell,p_0\}), and (\gcd(k,r)=1).

Exact run output:

```text
INTEGER ell=3 p0=31 r=5 u=25 sigma=31
INTEGER ell=7 p0=127 r=113 u=3538161 sigma=6131433
HIT ell=7 p0=127 r=113 u=3538161 sigma=6131433
ell_primes=25 p0_max=2000 parameter_pairs=456 k_checked=5000000 pair_checks=1878271176 integral_candidates=2 oversize_r=0 valid_hits=1
```

The first integral candidate is invalid because (u=25) shares the prime
(r=5), violating the required coprimality. The second is the valid group
above. No integral (r) larger than 64 bits occurred in the search box.

This is a finite search, not an infinitude proof. The new example itself
uses only the elementary Frobenius normal-subgroup argument and the
coprime direct-product theorem; it does not depend on the conditional
Goursat formula in the separate odd-Frobenius exploratory note.
