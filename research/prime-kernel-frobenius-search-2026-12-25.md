# Prime-kernel Frobenius correction search (2026-12-25)

## Family and exact target

For odd primes (p,q) with (pmid(q-1)), let
(F_{p,q}=C_q\rtimes C_p) be the faithful Frobenius group. Its normal
subgroups are (1,C_q,F_{p,q}), so
[
D(F_{p,q})=1+q+pq,qquad |F_{p,q}|=pq.
]
If a cyclic correction (C_n) splits normally from this core, its required
abundancy is
[
rac{\sigma(n)}n=\frac{2pq}{1+q+pq}.
]
For this Frobenius core, the centers of normal quotients have exponent
dividing (p). The coprime Goursat criterion therefore requires (p\nmid n).

## Exact search

Using a precomputed exact divisor-sum table for all odd (n\le2{,}000{,}000),
the search checked every pair
[
3\le p<200,\quad p\text{ prime};\qquad
p<q<10{,}000,\quad q\text{ prime},\quad p\mid(q-1).
]
There are 2,105 such ((p,q)) pairs. Every abundancy comparison used reduced
rational numbers and exact prime factorisations. The correction search was
over odd (n\le2{,}000{,}000), excluding (p\mid n).

There were no valid matches. If the coprimality restriction (p\nmid n) is
temporarily ignored, there is exactly one match:
[
(p,q,n)=(3,13,477),\qquad
\frac{\sigma(477)}{477}=\frac{78}{53}
=\frac{2\cdot3\cdot13}{1+13+3\cdot13}.
]
But (477=3^2\cdot53) is divisible by (p=3), so the simple Goursat
splitting theorem does not apply.

## Checking the exceptional raw hit

Write (F_{3,13}\times C_9\cong C_{13}\rtimes(C_3\times C_9)), where the
(C_3) factor acts faithfully on (C_{13}) and (C_9) acts trivially.
The normal subgroups are:

- (D\le C_9), contributing (sum_{D\le C_9}|D|=\sigma(9)=13);
- (C_{13}\rtimes D), for (D\le C_3\times C_9).

The subgroup-order sum of (C_3\times C_9) is
(1+4\cdot3+4\cdot9+27=76). Hence
[
D(F_{3,13}\times C_9)=13+13\cdot76=1001.
]
Since (C_{53}) is coprime to this group,
[
D(F_{3,13}\times C_{477})=1001\,\sigma(53)=54{,}054,
]
whereas twice the group order is
[
2\cdot(39\cdot477)=37{,}206.
]
Thus the sole raw hit is not a Leinster group; the exact normal-subgroup
count overshoots the target.

## Scope

This is a bounded search in the prime-kernel Frobenius family, not a
nonexistence theorem for that family and not a proof about arbitrary
odd-order groups. It does give a useful diagnostic: the first apparent
correction is exactly where the common quotient obstruction becomes
nontrivial, and the corrected normal-subgroup count rules it out.
