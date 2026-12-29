# Degree-20 six-support case C: exclusion of the branch d=0, e≠0

**Status:** exact finite-field exclusion conditional on the case-C Newton-polygon/initial-form reduction in [degree20_m6_lifting_checkpoint.md](degree20_m6_lifting_checkpoint.md). This does not eliminate case C in full and does not solve degree 20.

## Initial-form equations

For
\[
S_C=(2,4,10,17,18,19),
\]
write the five scaled witness deviations as \((a,b,c,d,e)\), in increasing support-index order. The checkpoint's case-C initial equation is
\[
r^{17}+5r^2-dr+8e^2+3de=0
\]
for every nonzero scaled witness residue \(r\), together with the first-order centroid equation
\[
4a+17b+18c+18d=0.
\]

Consider the branch \(d=0\), \(e\ne0\). Normalize \(e=1\). Substituting the witness \(r=e\) into the initial equation gives the leading coefficient \(\lambda=e^{15}=6-2d=6\). Thus every nonzero residue among \(a,b,c,e\) is a root of
\[
R(z)=6z^{17}+5z^2+8\in\mathbb F_{19}[z],
\]
and \(e=1\) is indeed a root. The centroid equation reduces to
\[
4a+17b+18c=0.
\]
A zero residue is allowed and corresponds to the exact witness value 1; it is not a root of \(R\), since \(R(0)=8\).

## Exact enumeration

The checker [degree20_caseC_d0e1_audit.py](degree20_caseC_d0e1_audit.py) uses only the Python standard library. It constructs \(\mathbb F_{19^{20}}\) using an explicit degree-20 modulus and verifies irreducibility by the Rabin criterion. It verifies that \(R\) is squarefree, splits it completely into 17 distinct roots by Cantor–Zassenhaus, and enumerates all
\[
(a,b,c)\in(\{0\}\cup\operatorname{Roots}(R))^3
\]
with repetition allowed. There are \(18^3=5832\) assignments before imposing the centroid equation.

The exact result is that the **only** assignment satisfying \(4a+17b+18c=0\) is
\[
(a,b,c)=(0,0,0).
\]
Consequently the five deviations are
\[
(a,b,c,d,e)=(0,0,0,0,1).
\]
They have only one distinct nonzero value.

But [size6_two_value.py](size6_two_value.py) proves, for each of the 14 surviving six-index supports, that the five remaining support-index witnesses cannot all take values in \(\{1,x\}\) for any single \(x\). Equivalently, their scaled deviations must contain at least two distinct nonzero values. The tuple \((0,0,0,0,1)\) violates this necessary condition.

Therefore the branch \(d=0,e\ne0\) is impossible, conditional on the stated case-C initial-form reduction.

## What remains

This does **not** address:
- the branch \(d\ne0,e\ne0\);
- the branch \(e=0,d\ne0\);
- the branch \(d=e=0\), including its higher-valuation exceptional roots;
- case D, \((4,10,16,17,18,19)\);
- the proof of the Newton-polygon/initial-form reduction itself.

The result is a genuine narrowing of one of the two remaining higher-degeneracy supports, not a complete size-six exclusion.
