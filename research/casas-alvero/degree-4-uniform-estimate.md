# Degree four: exact local-uniformity check

**Status:** proved calculation; a small-case verification of the Hypothesis L framework. It is not new progress on the unrestricted conjecture, since degree four is already covered by known results.

## Normalisation

By relabelling the four labels, take j_1=1 and unused label u=4. Put z_1=z_4=0, z_2=x, z_3=y. Then j_2,j_3 each range independently over {1,2,3}.

For n=4, q=2 and

    G_4 = {3} x {2,1} = {(3,2),(3,1)}.

The exact components, obtained directly from the elementary-symmetric-polynomial definition, are as follows.

For the second derivative index:

    j_2=1: Q_2 = x y
    j_2=2: Q_2 = x(3x-2y) + c_2 x^2(-4x+3y)
    j_2=3: Q_2 = y(-2x+3y) + c_2 y^2(3x-4y)

For the third derivative index:

    j_3=1: Q_3 = x+y+c_3xy
    j_3=2: Q_3 = -3x+y+c_3(6x^2-3xy)
    j_3=3: Q_3 = x-3y+c_3(-3xy+6y^2).

These formulae cover all nine words after the normalisation.

## Uniform estimate

Let

    A_1(x,y)=xy,
    A_2(x,y)=x(3x-2y),
    A_3(x,y)=y(-2x+3y),

and

    L_1(x,y)=x+y,
    L_2(x,y)=-3x+y,
    L_3(x,y)=x-3y.

For every pair (a,b) in {1,2,3}^2, the two homogeneous polynomials A_a and L_b have no common nonzero zero in C^2. Indeed, the zero set of A_a is the union of two distinct lines, and none of these lines is the kernel of any L_b. Equivalently, the two linear factors of A_a are not proportional to L_b.

Consequently, by compactness of the unit sphere S^3 in C^2, there is m>0 such that

    |A_a(omega)| + |L_b(omega)| >= m

for every unit vector omega and every a,b in {1,2,3}.

Fix a compact coefficient neighbourhood K of G_4. The displayed formulae give constants C_1,C_2, uniform over c in K, such that for y=r omega, 0<r<=1,

    |Q_2(r omega,c)-r^2 A_a(omega)| <= C_1 r^3,
    |Q_3(r omega,c)-r L_b(omega)| <= C_2 r^2.

Choose r_0>0 sufficiently small, uniformly in a,b and c in K. If |L_b(omega)| >= 2 C_2 r, then

    |Q_3(r omega,c)| >= C_2 r^2.

Otherwise |L_b(omega)| < 2 C_2 r. For r_0 small enough, the unit-sphere inequality gives |A_a(omega)| >= m/2, and then

    |Q_2(r omega,c)| >= (m/2)r^2-C_1r^3 >= (m/4)r^2.

Thus there is A>0 such that

    ||(Q_2,Q_3)(y,c)|| >= A ||y||^2

for all c in K and ||y||<r_0. This proves Hypothesis L in degree four, with B=2, for every word and unused label.

## Why this calculation matters

1. It checks the indexing, normalization and coefficient dependence in Ghosh's Q-family.
2. It illustrates the right kind of uniform argument: the leading forms have no common projective zero, so a compactness argument gives a coefficient-uniform lower bound.
3. The estimate is stronger than merely checking that the origin is an isolated zero at each grid point. It controls coefficients in a whole compact neighbourhood of the grid.
4. The proof is a regression target for any future symbolic or Lean implementation.

## Verification checklist

- [x] All nine normalized words enumerated.
- [x] Both grid points included in one compact coefficient neighbourhood.
- [x] Exact polynomial identities displayed.
- [x] No-common-projective-zero condition checked by factor lines.
- [x] Uniform error bounds justified by boundedness of K.
- [x] Final exponent and lower-bound argument stated.

No computation in floating point is used.
