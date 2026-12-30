# Exact first-layer projective-orbit calculation

For the s=6 odd-relation candidate from the congruence-perfectness note, set a=216/46655, r=36, c=a²=r³/(r³-1)², q=1+1/c=P/r³ with P=r⁶-r³+1. Work projectively in coordinate y=x/a where x is second/first coordinate. Generator F acts by y↦ry, B by y↦-1/(cy), and A by

 A(y)=(y-q)/(y-1).

The dihedral group D=<F,B> preserves {∞,0}. A∞=1, A0=q. The two D-orbits are

 O1={r^n, -r^n/c : n∈Z},
 O2={q r^n, -r^n/(1+c) : n∈Z}.

They are disjoint: any prime p dividing P sees every O1 coordinate as a unit, whereas O2 coordinates have either strictly positive or strictly negative valuation. (P is coprime to r(r³-1).) D acts freely on each orbit: its nonidentity scalings cannot fix a nonzero finite point, and its inversion elements send positive to negative and vice versa.

**Claim.** For y,z∈O1∪O2, A(y)=z occurs exactly for the unordered pairs {r³,r^-³} and {q r³,q r^-³}. These correspond to the existing relator (AF³)³=1 and its inverse-conjugate variant.

**Proof.** The equality means (y-1)(z-1)=-1/c; thus precisely one of y,z is less than 1.

1. Both positive in O1: write y=r^n with n<0 and z=r^m with m>0. At 2 (or 3), the right side has valuation -3v(r), while the left side has valuation nv(r), so n=-3. Substitution gives m=3.

2. Mixed signs in O1: write y=-r^m/c<0, z=r^n>1, n>0. Then (r^m+c)(r^n-1)=1. At 2 this forces m=0 (since v(c)>0); the real left side then exceeds 1. Both negative impossible by sign.

3. Positive O2 y=q r^n, at p|P has strictly positive valuation. Since A(y)=(y-q)/(y-1), z also has positive valuation. This excludes O1 and negative O2, so z=q r^m.

4. Negative O2 y=-r^n/(1+c), at p|P has strictly negative valuation, so z≡1 mod p. Real ordering gives 1<z<q<r³. The only remaining possibility is positive O1 z=r^m with m=1 or 2. But r has order 18 modulo every prime p|P: (r³+1)P=r⁹+1, p∤6, and r³≡-1 would imply p|3. Thus r^m≠1, contradiction.

5. Both positive O2: order so y=q r^n<1, z=q r^m>1. Since r²<q<r³, n≤-3. At 2, v(q)=-3v(r), so v(y-1)=(n-3)v(r). The required valuation forces v(z-1)=-nv(r)>0. This happens only when m=3, when z=P and v(P-1)=3v(r). Thus n=-3. Substitution gives the claimed pair; indeed (q r^-³-1)(q r³-1)=-(r³-1)²/r³.

This proves the claim.

## Consequence for stabilizer loops

Any group word in alternating D and A factors with at most three A occurrences that stabilizes either 0 or ∞ represents a D element. With one A occurrence this is impossible; with two, a return requires the middle D factor to map A(0) or A(∞) to the other or itself, which is excluded by disjointness and freeness except the identity, so the A² cancels. With three, the middle A must map a point of one of O1,O2 to one of O1,O2, because the final A must land in {0,∞}. The claim forces a middle diagonal factor F³ or F^-³. The relation (AF³)³=1 (and (AF^-³)³=1 by conjugacy and inversion) rewrites AF^±³A as F^∓³AF^∓³, shortening the word to two A occurrences. Hence the earlier argument applies.

A D element that stabilizes a coordinate line is diagonal, not a nontrivial projective unipotent. This is an exact calculation for every integer exponent in these layers, not a bounded exponent search. It does NOT establish a global orbit normal form or NIU: words with arbitrarily many A occurrences remain uncontrolled, and a unipotent might fix a rational point outside K⋅{0,∞}. No further structural conclusion is claimed.
