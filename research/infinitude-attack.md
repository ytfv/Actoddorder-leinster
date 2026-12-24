# Infinitude attack: fixed-core complement tower

Let V=C7×C13×C19 and H_t=V⋊C_(3^t), where the action factors through C3 and is given by multiplication by 2 mod 7, 3 mod 13, and 7 mod 19. Let A=C833.

For every t≥1, the kernel of the action is C_(3^(t-1)). The normal-subgroup count gives

\[
D(H_t)=2240\,\sigma(3^{t-1})+1729\,3^t.
\]
Since σ(3^(t-1))=(3^t-1)/2,

\[
\delta(H_t)=1+\frac{1120}{1729}\left(1-3^{-t}\right).
\]
This is strictly increasing in t. At t=3, δ(H_3)=833/513 and δ(C_833)=1026/833, so their product is 2. With C833 fixed, the Leinster equation holds iff t=3. The fixed-core tower with a fixed cyclic correction therefore cannot prove infinitude.

The Lean file Leinster/KernelTower.lean formalises strict monotonicity and this uniqueness statement for the rational ratio.

## What must change

To get infinitely many groups from this template, one must vary A_t and solve

\[
\frac{\sigma(|A_t|)}{|A_t|}=\frac{2}{\delta(H_t)}=\frac{3458\,3^t}{2849\,3^t-1120},
\]
while ensuring the normal-subgroup splitting argument still applies. **Correction to the earlier note:** the easy multiplicativity theorem for direct products requires gcd(|A_t|, |H_t|)=1, hence A_t must avoid every prime dividing |H_t|, namely 3, 7, 13, and 19. Coprimality with 3 alone is not sufficient. If A_t shares 7, 13, or 19, one needs a separate Goursat/subdirect-product analysis and a new normal-subgroup-sum formula; the displayed correction target by itself does not justify the product construction. In particular, the t=3 arithmetic target 1026/833 is not automatically a valid direct-product correction by C_833, since 7 divides both |H_3| and 833.

This is an exact rational-abundancy preimage problem. De Medts–Maróti identify this as difficult and note that even special rational targets are tied to open problems about odd perfect numbers. Their cyclic-extension algorithm is a search method, not an infinitude theorem: https://cage.ugent.be/~tdemedts/preprints/leinster.pdf

No infinite family has been proved here. The next computational task is a bounded exact backtracking search for A_t for t≠3, recording prime exclusions and 2-adic obstructions, then proving any pattern found. A finite list of hits would not establish infinitude.


## Correction: Goursat splitting does not require disjoint prime sets

The paragraph above that excludes every prime dividing 3·7·13·19 is too
strong for this particular construction. The elementary multiplicativity
theorem based on disjoint Jordan–Hölder decompositions does require
coprimality, but Sections 2–3 of candidate-proof.md establish a stronger
criterion for H_t: every center of every normal quotient of H_t is a
3-group. Therefore, for any cyclic A=C_n with 3∤n, a normal subgroup
N◁H_t×A has trivial Goursat common quotient and splits, even if n shares
7, 13, or 19 with |H_t|. The candidate n=833 is precisely such an example:
it shares 7 with the core, but not 3.

Consequently the correction search must impose gcd(n,3)=1, not
gcd(n,3·7·13·19)=1. The denominator of the reduced target must divide n,
but its prime factors need not avoid 7, 13, or 19. This correction enlarges
the search space and invalidates the overly restrictive filter in the
following table's interpretation; the table itself remains just a list of
reduced rational targets.

## Reduced targets and coprimality filter

For the first parameters, reduce the target 2/δ(H_t) and factor its
denominator:

| t | reduced target | denominator factorisation |
|---:|---:|---:|
| 1 | 1482/1061 | 1061 |
| 2 | 4446/3503 | 31 · 113 |
| 3 | 1026/833 | 7² · 17 |
| 4 | 40014/32807 | 53 · 619 |
| 5 | 120042/98741 | 293 · 337 |
| 6 | 27702/22811 | 22811 |
| 7 | 1080378/889949 | 683 · 1303 |
| 8 | 3241134/2670167 | 2670167 |

For a cyclic correction A=C_n, the Goursat splitting criterion proved
for this core is 3∤n; it does not require n to avoid 7, 13, or 19. Thus
every prime divisor of the reduced denominator must divide n, and n must
be odd and coprime to 3. The t=3 denominator 833 is compatible with this
criterion, as the explicit candidate demonstrates. The displayed
factorisations are search targets; primality and factorisation claims
must be checked before they are used in a proof.

The next exact-search task is therefore: for each t, find odd n with
gcd(n,3)=1 and σ(n)/n equal to the reduced target. This is a necessary
arithmetic subproblem for the cyclic direct-product route, not yet a proof
that any resulting group family is pairwise non-isomorphic.


## Extended bounded exact search (not a proof)

An exact search was extended through k ≤ 20,000 in n = B_t k for every
parameter t = 1,…,10, where A_t/B_t is the reduced target above. Candidates
were restricted to odd n with 3 ∤ n, and checked using the exact divisor-sum
identity σ(n) = A_t k (with integer factorisation of n, not floating-point
abundancy comparisons). The only hit in this range is t = 3, k = 1,
n = 833. In particular, no additional cyclic correction appears for
t = 1,2,4,…,10 in this enlarged range. This remains a finite computational
observation: it neither proves nonexistence for any fixed t nor addresses
other choices of the core parameter m.


## Independent exact screen through tower exponent 500 and correction order 2,000,000

A second exact-divisor-sum screen was run with a divisor-sum sieve through
\(N=2,000,000\). For every odd \(n\le N\) with \(3\nmid n\), it stored the
reduced rational \(\sigma(n)/n\), then compared it against the exact reduced
target
\[
(A_t,B_t)=\operatorname{red}(3458\cdot3^t,\,2849\cdot3^t-1120)
\]
for every \(1\le t\le500\). No floating-point arithmetic was used.

The only hit was
\[
(t,A_t,B_t,n)=(3,1026,833,833).
\]
This search also used the necessary divisibility fact \(B_t\mid n\): since
\(\gcd(A_t,B_t)=1\), the equality \(B_t\sigma(n)=A_tn\) forces \(B_t\mid n\).
Among all \(1\le t\le10,000\), only the following exponents even have
\(B_t\le2,000,000\):
\[
1,2,3,4,5,6,7,9.
\]
Thus all other exponents are excluded from this bounded search immediately
by denominator divisibility, not by a truncated scan of all n. For the eight
remaining exponents, the full odd, 3-free range through 2,000,000 was
checked by exact divisor sums.

This is stronger computational evidence against the *fixed-core cyclic
correction tower* as an easy infinitude route. It is emphatically not a proof
that no further correction exists, not a proof about varying cores, and not
a proof of infinitude or finiteness. The computation is not yet a Lean
certificate; the Lean development still needs to formalise the denominator
divisibility reduction and, if desired, a verified finite sieve certificate.
