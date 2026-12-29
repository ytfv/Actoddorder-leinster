# Prime-kernel ZM screen with odd cyclic correction (2026-12-29)

## New family and exact formula

Let (m) be an odd prime and (d>1) an odd divisor of (m-1). Choose (r\in(\mathbb Z/m\mathbb Z)^\times) of exact order (d), and set
\[
H=ZM(m,d,r)=\langle a,b\mid a^m=b^d=1,\ b^{-1}ab=a^r\rangle.
\]
The ZM admissibility conditions hold: \(\gcd(m,d)=1\), \(\gcd(m,r-1)=1\) because \(r\not\equiv1\pmod m\), and \(r^d\equiv1\pmod m\). Thus \(|H|=md\), which is odd.

For prime \(m\), the ZM normal-subgroup-sum formula of Theorem 5.7 / Corollary 5.9 cited by Pleșca--Tărnăuceanu gives
\[
s(H)=m\sigma(d)+\sigma(d/d)=m\sigma(d)+1.
\]
This formula counts the normal subgroups via the ZM classification; it is not the naive Frobenius-block formula (which would be wrong for composite complement order).

If \(u\) is odd and \(\gcd(u,md)=1\), coprime-order multiplicativity gives
\[
s(H\times C_u)=(m\sigma(d)+1)\sigma(u).
\]
The exact Leinster equation is
\[
(m\sigma(d)+1)\sigma(u)=2mdu.
\]

## Bounded exact search

Search constraints:
- \(3\le m<20,000\), with \(m\) prime;
- odd divisors \(d\mid m-1\), \(d\ge3\);
- \(md\le38,000,000\);
- every odd \(u\le\lfloor38,000,000/(md)\rfloor\) with \(\gcd(u,md)=1\).

There were 10,221 admissible \((m,d)\) pairs. The largest correction bound was 1,809,523. An exact divisor-sum sieve and integer cross multiplication tested 5,924,339 correction integers. There were **zero** identities.

For each pair the comparison was made as the integer equality
\[
(m\sigma(d)+1)\sigma(u)\stackrel?=2mdu.
\]
No floating-point arithmetic was used.

This is a negative result only for this finite search box. It does not exclude ZM groups with composite normal cyclic kernel, larger prime \(m\), or complement order not equal to the action order.

## Literature pointer and caution

Pleșca and Tărnăuceanu, *Almost and quasi-Leinster groups*, An. Șt. Univ. Ovidius Constanța 33(3) (2025), pp. 121–134, DOI 10.2478/auom-2025-0031, states the general ZM formula and its prime-kernel specialization in Section 4. The PDF is https://www.anstuocmath.ro/mathematics/anale2025v3/6_PlescaIuliaCatalina_et_all.pdf. Their displayed specialization is \(D(ZM(m,n,r))=mD(n)+D(n/d)\), where \(d\) is the order of \(r\pmod m\); taking \(n=d\) yields \(m\sigma(d)+1\).

## Cumulative status / next obstruction

This adds a metacyclic prime-kernel screen distinct from the earlier one-character elementary-abelian and coprime Frobenius-block searches. No new group or infinite iteration resulted. The next useful extension is to keep \(m\) prime but allow complement order \(n=dt\) with \(t>1\), where the full formula becomes \(m\sum_{e\mid n}\sigma(\gcd(m,r^e-1))/e\) in the paper's notation (carefully re-derive the divisor indexing before coding); this introduces nontrivial normal subgroups from the kernel of the action. A second route is composite cyclic kernel \(m\), where the gcd terms can create additional arithmetic flexibility.
