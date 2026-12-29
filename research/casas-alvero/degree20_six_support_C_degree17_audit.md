# Independent audit of the degree-17 C residue branch

This note records the exact finite-field computation implemented in
`degree20_six_support_C_degree17_audit.py`. It checks the (r=d/e) branch
where (r) has degree 17 over (mathbb F_{19}). It is conditional on the
preceding 19-adic initial-form reduction and does not verify the separate
(r=1) branch or the full degree-20 argument.

## 1. The degree-17 field

The checkpoint polynomial is
[
h(T)=11+8T+4(T^2+cdots+T^{16})+17T^{17}.
]
After multiplying by (17^{-1}), it is monic. The verifier checks
[
T^{19^{17}}equiv Tpmod h,qquad
gcd(h,T^{19}-T)=1.
]
Since 17 is prime, these are Rabin's irreducibility conditions. Thus
(K=mathbb F_{19}[r]/(h)) is the field of size (q=19^{17}).

## 2. The residue polynomial

The polynomial from the C branch is
[
P_{m norm}(Z)=(6-2r)Z^{17}+5Z^2-rZ+8+3r.
]
The verifier checks that it is squarefree and has the four explicit roots
(1,r,u,v), where (u,v) are the coefficient vectors recorded in the
checkpoint. Dividing by these four linear factors leaves a degree-13
polynomial (Qin K[Z]).

Rabin's degree-13 test is checked directly:
[
gcd(Q,Z^q-Z)=1,qquad Z^{q^{13}}equiv Zpmod Q.
]
Because 13 is prime, (Q) is irreducible over (K). Consequently the only
roots of (P_{m norm}) in (K) are (1,r,u,v); its other roots form one
degree-13 Frobenius orbit.

## 3. Excluding roots from the degree-13 orbit in the sparse relation

The residue relation is
[
4a-2b-c=r.
]
The (K)-Frobenius (sigma:xmapsto x^q) has order 13 on the degree-13
extension. Also
[
operatorname{ord}_{13}(q)=operatorname{ord}_{13}(19^{17})=12,
]
so (Phi_{13}) is irreducible over (K). If a root from the degree-13
orbit occurred in the sparse relation, applying (sigma-1) would give a
nonzero polynomial of degree at most 11 in (sigma) annihilating a
nonzero trace-zero element. Its minimal polynomial is (Phi_{13}), of
degree 12, which is impossible. The verifier also checks that no nonempty
subset sum of (4,-2,-1) is zero modulo 19, so coincident terms cannot
silently cancel this argument.

It therefore suffices to enumerate (a,b,c) in
({0,1,r,u,v}), with 0 representing a zero shift. Exact enumeration of
all (5^3=125) triples leaves only
[
(a,b,c)=(r,r,r).
]
The simple-root uniqueness step in the p-adic lifting then identifies the
corresponding actual witnesses.

## 4. Final quadratic obstruction

After the witness identification, the remaining quadratic condition is
[
11W^2+16Wt+11t^2=0.
]
Since (W/t) reduces to (r), this would force
(11r^2+16r+11=0). The verifier checks this element is nonzero in (K)
(and equivalently that (h) is coprime to the displayed quadratic).

**Result:** the degree-17 (r)-branch finite-field arithmetic is now
independently reproducible. The proof still depends on the p-adic initial
form, witness-residue, and simple-root lifting hypotheses that lead to this
branch. The (r=1) repeated-root branch and the other C branches remain
separate obligations.
