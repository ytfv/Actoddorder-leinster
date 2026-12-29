# Degree 20: exact support-four high-exponent families

**Status:** exact characteristic-zero elimination of 20 four-element coefficient supports. No global root-multiplicity bound, p-adic hypothesis, or finite-field specialization is used. This is a finite family exclusion, not a theorem for all 3,060 support-four cases and not a proof of degree 20.

## 1. Coordinate convention and support list

Translate one root to 0 and write
[
P(X)=X^{20}+A X^r+B X^s+C X^t+D X^u,
qquad 1le r<s<t<ule18.
]
The active Hasse-derivative orders are exactly (r,s,t,u). The centred support convention used in the rest of this research directory is
[
f(X)=X^{20}+sum_{min S}a_m X^{20-m}.
]
Thus an exponent support ({r,s,t,u}) corresponds to
[
S={20-u,20-t,20-s,20-r}.
]

The exact calculation covers two families:

- ({r,s,t,u}={1,2,3,u}), for (4le ule18): 114 supports;
- ({r,s,t,u}={1,2,4,u}), for (5le ule9): 5 supports.

In centred-support notation these are respectively
[
S={20-u,17,18,19},quad 2le20-ule16,
]
and
[
S={20-u,16,18,19},quad 11le20-ule15.
]
They are 29 of the (inom{18}{4}=3060) possible support-four sets.

## 2. Why the elimination covers every witness pattern

For each active derivative order (jin{r,s,t,u}), choose a nonzero common root (	heta_j) of (P) and its (j)-th Hasse derivative. The witness for order (r) is nonzero because (H_rP(0)=A
e0), so weighted scaling lets us normalize (	heta_r=1). Let (z=	heta_u), which is also nonzero.

The equations (P(1)=H_rP(1)=P(z)=H_uP(z)=0) give
[
D=-inom{20}{u}z^{20-u}
]
and a (3	imes3) linear system for (A,B,C). Let (Delta(z)) be its determinant and (A_0,B_0,C_0) the three Cramer numerators.

If (Delta(z)
e0), the coefficients are (A_0/Delta,B_0/Delta,C_0/Delta). The remaining active conditions (H_sP(	heta_s)=0) and (H_tP(	heta_t)=0), together with (P(	heta_s)=P(	heta_t)=0), imply that two univariate resultants (R_s(z),R_t(z)) vanish. We do not require (	heta_s,	heta_t) to be distinct from each other or from (1,z); this enlarges the solution set, so excluding it is sufficient.

If (Delta(z)=0), consistency requires (A_0=B_0=C_0=0). The gcd (gcd(Delta,A_0,B_0,C_0)) therefore lists every possible singular value. The value (z=0) is impossible because the order-(u) witness is nonzero. The value (z=1), where the first and last witnesses coincide, is handled separately.

This is exhaustive: the only split is (z=1) versus (z
e1), and the latter is divided into nonsingular and singular linear-system branches.

## 3. Family ({1,2,3,u}), (4le ule18)

For every one of the 15 supports, exact resultants over (mathbb Z[z]) give
[
Delta(z)=z(z-1)^2,
qquad
gcd(Delta,A_0,B_0,C_0)=z(z-1)^2,
]
[
deg R_2=471,qquad deg R_3=451,qquad
gcd(R_2,R_3)=z^{37}(z-1)^{74}.
]
Thus the nonsingular branch has no solution: the only common resultant roots are (z=0,1), both excluded there. The singular branch has the same possible values; (z=0) is impossible and (z=1) is treated next.

At (z=1), put (T=inom{20}{u}) and (c=C). Solving (P(1)=H_1P(1)=H_uP(1)=0) gives
[
D=-T,qquad A=c+18-(u-2)T,qquad
B=-2c-19+(u-1)T.
]
The two remaining resultants, for orders 2 and 3, are coprime in (mathbb Q[c]) for every (u=4,ldots,18). Hence the coincident-witness branch is also impossible.

## 4. Family ({1,2,4,u}), (5le ule9)

For each of these five supports,
[
Delta(z)=z(z-1)^2(z+2),
qquad
gcd(Delta,A_0,B_0,C_0)=z(z-1)^2,
]
[
deg R_2=504,qquad deg R_4=464,qquad
gcd(R_2,R_4)=z^{36}(z-1)^{72}(z+2)^{16}.
]
The nonsingular resultant gcd is supported at (z=0,1,-2). The value (z=-2) is singular but inconsistent because it is not a root of the singular-consistency gcd; (z=0) is impossible. Again only (z=1) remains.

At (z=1), with (T=inom{20}{u}) and (c=C), the equations give
[
D=-T,qquad A=2c+18-(u-2)T,qquad
B=-3c-19+(u-1)T.
]
For each (u=5,ldots,9), the remaining order-2 and order-4 resultants in (mathbb Q[c]) have gcd 1. Thus this branch is impossible too.

## 5. Reproduction and scope

Run the full 20-support scan from the repository root:

```sh
python research/casas-alvero/degree20_support_four_high_exponent_families.py
```

Run a single family member, for example:

```sh
python research/casas-alvero/degree20_support_four_high_exponent_families.py --family 123 --u 4
python research/casas-alvero/degree20_support_four_high_exponent_families.py --family 124 --u 9
```

Write the per-support certificate index:

```sh
python research/casas-alvero/degree20_support_four_high_exponent_families.py --json degree20_support_four_high_exponent_families.json
```

The implementation uses exact SymPy polynomial resultants and gcds over (mathbb Z) and (mathbb Q), and checks the Cramer identities and the coincident-branch equations symbolically. The complete 29-case calculation was independently rerun with direct rational resultants and gcds. A second computer-algebra system audit remains desirable.

This excludes all witness patterns for these 29 support sets, including the three- and four-distinct-nonzero-witness cases. It is not conditional on Jandhyala's claimed multiplicity bound (Mle6), and it does not rely on the finite-field specialization step in Attack 07. The other 3,031 support-four sets, all support sizes five and above, and the unrestricted Casas–Alvero conjecture remain open.
