# Degree 20: exact support-four high-exponent families

**Status:** direct exact characteristic-zero elimination of 65 four-element coefficient supports. The repository's separate Attack 07 covers all 3,060 support-four cases by minimum-valuation descent and finite-field support sieves. Neither result settles degree 20.

## 1. Coordinate convention and support list

Translate one root to 0 and write

```
P(X) = X^20 + A X^r + B X^s + C X^t + D X^u,
1 <= r < s < t < u <= 18.
```

The active Hasse-derivative orders are exactly r,s,t,u. The centred-support convention used in the rest of this research directory is

```
f(X) = X^20 + sum_{m in S} a_m X^(20-m).
```

Thus exponent support {r,s,t,u} corresponds to centred support {20-u,20-t,20-s,20-r}.

The exact calculation covers six families:

- {r,s,t,u} = {1,2,3,u}, for u=4,...,18: 15 supports;
- {r,s,t,u} = {1,2,4,u}, for u=5,...,18: 14 supports;
- {r,s,t,u} = {1,2,5,u}, for u=6,...,18: 13 supports;
- {r,s,t,u} = {1,2,6,u}, for u=7,...,18: 12 supports;
- {r,s,t,u} = {1,2,7,u}, for u=8,...,18: 11 supports;
- {r,s,t,u} = {1,2,8,u}, for u=9,...,18: 10 supports.

In centred-support notation these are respectively:

- S = {20-u,17,18,19}, with 20-u in {2,...,16};
- S = {20-u,16,18,19}, with 20-u in {2,...,15};
- S = {20-u,15,18,19}, with 20-u in {2,...,14};
- S = {20-u,14,18,19}, with 20-u in {2,...,13};
- S = {20-u,13,18,19}, with 20-u in {2,...,12};
- S = {20-u,12,18,19}, with 20-u in {2,...,11}.

They are 75 of the binomial(18,4)=3,060 possible support-four sets.

## 2. Why the elimination covers every witness pattern

For each active derivative order j in {r,s,t,u}, choose a nonzero common root theta_j of P and its j-th Hasse derivative. The witness for order r is nonzero because H_r P(0)=A != 0, so weighted scaling lets us normalize theta_r=1. Let z=theta_u, which is also nonzero.

The equations P(1)=H_r P(1)=P(z)=H_u P(z)=0 give

```
D = -binomial(20,u) * z^(20-u)
```

and a 3-by-3 linear system for A,B,C. Let Delta(z) be its determinant and A0,B0,C0 the three Cramer numerators.

If Delta(z) != 0, the coefficients are A0/Delta, B0/Delta, C0/Delta. The remaining active conditions H_s P(theta_s)=0 and H_t P(theta_t)=0, together with P(theta_s)=P(theta_t)=0, imply that two univariate resultants R_s(z),R_t(z) vanish. We do not require theta_s,theta_t to be distinct from each other or from 1,z; this enlarges the solution set, so excluding it is sufficient.

If Delta(z)=0, consistency requires A0=B0=C0=0. The gcd gcd(Delta,A0,B0,C0) therefore lists every possible singular value. The value z=0 is impossible because the order-u witness is nonzero. The value z=1, where the first and last witnesses coincide, is handled separately.

This is exhaustive: the only split is z=1 versus z!=1, and the latter is divided into nonsingular and singular linear-system branches.

## 3. Family {1,2,3,u}, 4 <= u <= 18

For every one of the 15 supports, exact resultants over ZZ[z] give:

```
Delta(z) = z*(z-1)^2
gcd(Delta,A0,B0,C0) = z*(z-1)^2
degree(R_2) = 471
degree(R_3) = 451
gcd(R_2,R_3) = z^37*(z-1)^74.
```

Thus the nonsingular branch has no solution: the only common resultant roots are z=0,1, both excluded there. The singular branch has the same possible values; z=0 is impossible and z=1 is treated next.

At z=1, put T=binomial(20,u) and c=C. Solving P(1)=H_1 P(1)=H_u P(1)=0 gives

```
D = -T
A = c + 18 - (u-2)*T
B = -2*c - 19 + (u-1)*T.
```

The two remaining resultants, for orders 2 and 3, are coprime in QQ[c] for every u=4,...,18. Hence the coincident-witness branch is also impossible.

## 4. Family {1,2,4,u}, 5 <= u <= 18

For every one of these 14 supports, exact resultants over ZZ[z] give:

```
Delta(z) = z*(z-1)^2*(z+2)
gcd(Delta,A0,B0,C0) = z*(z-1)^2
degree(R_2) = 504
degree(R_4) = 464
gcd(R_2,R_4) = z^36*(z-1)^72*(z+2)^16.
```

The nonsingular resultant gcd is supported at z=0,1,-2. The value z=-2 is singular but inconsistent because it is not a root of the singular-consistency gcd; z=0 is impossible. Again only z=1 remains.

At z=1, with T=binomial(20,u) and c=C, the equations give

```
D = -T
A = 2*c + 18 - (u-2)*T
B = -3*c - 19 + (u-1)*T.
```

For each u=5,...,18, the remaining order-2 and order-4 resultants in QQ[c] have gcd 1. Thus this branch is impossible too.

## 5. Family {1,2,5,u}, 6 <= u <= 18

For every one of these 13 supports, exact resultants over QQ[z] give:

```
Delta(z) = z*(z-1)^2*(z^2+2*z+3)
gcd(Delta,A0,B0,C0) = z*(z-1)^2
degree(R_2) = 535
degree(R_5) = 475
gcd(R_2,R_5) = z^35*(z-1)^70*(z^2+2*z+3)^15.
```

The quadratic factor in Delta is absent from the singular-consistency gcd, so its roots are inconsistent in the singular branch. The value z=0 is impossible; z=1 is handled separately.

At z=1, with T=binomial(20,u) and c=C, the equations give

```
D = -T
A = 3*c + 18 - (u-2)*T
B = -4*c - 19 + (u-1)*T.
```

For each u=6,...,18, the remaining order-2 and order-5 resultants in QQ[c] have gcd 1. Thus the coincident-witness branch is impossible too.

## 6. Family {1,2,6,u}, 7 <= u <= 18

For each of these 12 supports, the exact determinant and singular-consistency gcd are

```
Delta(z) = z*(z-1)^2*(z^3+2*z^2+3*z+4)
gcd(Delta,A0,B0,C0) = z*(z-1)^2
degree(R_2) = 564
degree(R_6) = 484
gcd(R_2,R_6) = z^34*(z-1)^68*(z^3+2*z^2+3*z+4)^14.
```

The cubic factor of the resultant gcd is also a factor of Delta, but it is absent from the singular-consistency gcd. Thus its roots cannot satisfy the singular Cramer equations. Away from Delta=0, the only possible common resultant roots are z=0 and z=1; zero is impossible because the order-u witness is nonzero, and z=1 is the coincident-witness branch.

At z=1, with T=binomial(20,u) and c=C, the equations give

```
D = -T
A = 4*c + 18 - (u-2)*T
B = -5*c - 19 + (u-1)*T.
```

For each u=7,...,18, the remaining order-2 and order-6 resultants in QQ[c] have degrees 24 and 20 and gcd 1. Hence the coincident-witness branch is impossible too. The symbolic scan checks the Cramer identities, determinant, singular gcd, resultant gcd and degrees, and the z=1 solution for every member of the family.

## 7. Family {1,2,7,u}, 8 <= u <= 18

For each of these 11 supports, direct exact calculations at both endpoints u=8 and u=18 agree with the following invariant resultant pattern; the CI scan recomputes each intermediate support separately:

```
Delta(z) = z*(z-1)^2*(z^4+2*z^3+3*z^2+4*z+5)
gcd(Delta,A0,B0,C0) = z*(z-1)^2
degree(R_2) = 591
degree(R_7) = 491
gcd(R_2,R_7) = z^33*(z-1)^66*(z^4+2*z^3+3*z^2+4*z+5)^13.
```

The quartic factor of the resultant gcd is also a factor of Delta, but is absent from the singular-consistency gcd. Thus it contributes no singular solutions. Away from Delta=0, the only possible common resultant roots are z=0 and z=1; zero is impossible because the order-u witness is nonzero, and z=1 is handled separately.

At z=1, with T=binomial(20,u) and c=C, the equations give

```
D = -T
A = 5*c + 18 - (u-2)*T
B = -6*c - 19 + (u-1)*T.
```

For u=8 and u=18, direct exact rational resultants in orders 2 and 7 have degrees 25 and 20 and gcd 1. The full 11-case CI scan checks the same identities, degree data, and coincident-branch gcd for every u=8,...,18. A separate second-CAS audit remains desirable.

## 8. Family {1,2,8,u}, 9 <= u <= 18

For every one of these 10 supports, the exact calculation gives

```
Delta(z) = z*(z-1)^2*(z^5+2*z^4+3*z^3+4*z^2+5*z+6)
gcd(Delta,A0,B0,C0) = z*(z-1)^2
degree(R_2) = 616
degree(R_8) = 496
gcd(R_2,R_8) = z^32*(z-1)^64*(z^5+2*z^4+3*z^3+4*z^2+5*z+6)^12
```

At z=1, with T=binomial(20,u) and c=C, the equations give

```
D = -T
A = 6*c + 18 - (u-2)*T
B = -7*c - 19 + (u-1)*T
```

For each u=9,...,18, the remaining order-2 and order-8 resultants in QQ[c] have degrees 26 and 20 and gcd 1. The local exact-arithmetic audit recomputed both generic resultants, their gcd, the singular-consistency gcd, and the coincident-branch gcd for all ten exponents.

## 9. Reproduction and scope

Run the full 75-support scan from the repository root:

```sh
python research/casas-alvero/degree20_support_four_high_exponent_families.py
```

Run one family member, for example:

```sh
python research/casas-alvero/degree20_support_four_high_exponent_families.py --family 123 --u 4
python research/casas-alvero/degree20_support_four_high_exponent_families.py --family 124 --u 18
```

Write the per-support certificate index:

```sh
python research/casas-alvero/degree20_support_four_high_exponent_families.py --json degree20_support_four_high_exponent_families.json
```

The implementation uses exact SymPy polynomial resultants and gcds over ZZ and QQ, and checks the Cramer identities and coincident-branch equations symbolically. The original 42-case calculation was separately rerun with direct rational resultants and gcds. The added 12-case, 11-case, and 10-case families are included in the exhaustive symbolic regression and CI run; a second computer-algebra system audit of these newer families remains desirable.

This direct characteristic-zero elimination excludes all witness patterns for these 75 support sets, including the three- and four-distinct-nonzero-witness cases. It is not conditional on Jandhyala's claimed multiplicity bound M<=6, and it does not rely on finite-field specialization. The other 2,985 support-four sets are addressed separately by the all-roots valuation descent and residual-support sieve in Attack 07 / Audit 07; support sizes five and above remain open in this research line, as does the unrestricted Casas-Alvero conjecture.
