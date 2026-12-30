# All-word NIU models realizing both primitive order-two trace patterns

The necessary conditions for perfect rank-two split pairs with primitive order two in springer-1979-agent-construct3-primitive-torsion-perfect-patterns.md allow either the same or opposite integral trace choice at p=2,3. Both patterns can be realized by explicit non-elementary rational NIU groups. The groups below are **not perfect**; in fact they are free products C₂*Z projectively.

For r,t>1 rational define

 y=r+r^-1, h=r-r^-1,
 z=h(t-t^-1)/2, d=h(t+t^-1)/2,
 A=[[0,-1],[1,0]],
 B=[[(y+d)/2,z/2],[-z/2,(y-d)/2]].

Since d²-z²=h²=y²-4, B has determinant one and eigenvalues r,r^-1. Also tr(B)=y,tr(AB)=z, and AB-BA=d[[0,1],[1,0]], whose square is d²I. Both A and B are inverted by the split inverter [[0,1],[1,0]]. The projective A has order two.

## Opposite integral choices

Take r=16, t=499/243. Then y=257/16 and h=255/16, so v₂(y)=-4 and v₃(y)=0. As v₂(t-1)=8,v₂(t+1)=1, v₂(z)=-4+9-1=4. At 3, v₃(h)=1 and v₃(t)=-5, so v₃(z)=-4.

Thus tr(B) is nonintegral at 2 and integral at 3, while tr(AB) is integral at 2 and nonintegral at 3.

## Same integral choice

Take r=36,t=73/37. Then y=1297/36 and h=1295/36, both of valuation -2 at 2 and3. Now t-1=36/37 has valuation 2 at both, while t+1=110/37 has valuation 1 at 2 and 0 at 3. Thus v₂(z)=-2+3-1=0 and v₃(z)=-2+2=0.

Here tr(B) is nonintegral and tr(AB) integral at both primes.

Both examples satisfy the exact split trace relation d²=y²+z²-4 and primitive-order2 condition. They are non-elementary and Zariski dense by the ping-pong argument below.

## All-word NIU certificate

In real slope coordinate x=second/first, B has fixed slopes α=-(t-1)/(t+1) and β=-(t+1)/(t-1), with α attracting (eigenvalue r>1) and β repelling. In the first example they are -128/371 and -371/128; in the second, -18/55 and -55/18. Both pairs have separation less than 3. Put I_α,I_β closed intervals of radii 0.1,0.5 respectively around these slopes. They are disjoint and wholly negative.

The cross ratio (x-α)/(x-β) is multiplied by r^-2 under B. Outside I_β its absolute value is at most 1+3/.5=7, including infinity. Thus after applying B it is at most 7/256 (since r≥16), making displacement from α at most 3(7/256)/(1-7/256)<.1. Similarly outside I_α the inverse cross ratio is at most 1+3/.1=31, and B^-1 maps into displacement at most 3(31/256)/(1-31/256)<.5 from β. Hence B^±1, and all positive powers of either letter, map the complement of the opposite interval strictly inside their own attracting interval.

A acts by x↦-1/x and interchanges negative and positive slopes. Set I_A=A(I_α∪I_β), a union of two compact positive intervals, disjoint from B's domains. A maps B's two domains into I_A, and every nontrivial power of B maps I_A strictly into its respective negative attracting interval. The free-product ping-pong lemma gives <A,B>≅C₂*Z projectively.

For completeness, every nontrivial cyclically reduced mixed word can be conjugated into the form B^{n₁} A ... B^{n_k} A, with each n_i nonzero. It maps the closed attracting interval of its first B-block strictly into itself. Its inverse maps the positive interval A(I_sign(-n_k)) strictly into itself by the same argument. Thus the word has two distinct fixed real lines by the interval fixed point theorem, and is nonidentity by strictness. It is hyperbolic. Pure A words are finite order and pure B words hyperbolic. This proves NIU for all words, including in the original SL₂ lift (no nonidentity trace ±2 except the scalar signs).

## Every finite place is nondiscrete

At every prime not dividing r, B is diagonalizable over Q with eigenvalues r,r^-1 p-adic units, so its infinite cyclic powers lie in a compact subgroup. At primes dividing r (2 only in the first example, 2 and3 in the second), tr(AB)=z is integral by the calculations above, so its cyclic powers are bounded by Cayley–Hamilton. This cyclic subgroup is infinite because z>2 in both examples. Hence the whole group is individually nondiscrete at every finite prime. Its real discrete Schottky action is the local discreteness exception.

These are genuine NIU realizations of both remaining small-prime patterns, even with no finite-place discreteness. The groups have projective abelianization C₂×Z, so perfectness is excluded for them. They therefore show that the local trace pattern and NIU alone do not settle the primitive-order2 perfect case.
