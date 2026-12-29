# Exact multipoint rank failure even with a high-derivative row

This is a stronger hostile test of a proposed extension of the pairwise Pascal argument. It is **not** a Casas–Alvero counterexample; it shows that simply counting more root-value and high-derivative interpolation rows than Taylor monomials is not enough at three or more interior nodes.

Take
\[
F(X)=X^2(X^3-1)(X^3-2)=2X^2-3X^5+X^8.
\]
The maximum root multiplicity is M=2 at 0. The three roots of X³=1 form an equilateral triangle of radius 1; the three roots of X³=2 form a concentric equilateral triangle of radius 2^{1/3}>1. The outer triangle is the convex hull, so 0 and all three cube roots of 1 are strictly interior root labels, while the cube roots of 2 are boundary roots.

At every ζ with ζ³=1,
\[
F(\zeta)=0,
\qquad
F''(\zeta)=4-60\zeta^3+56\zeta^6=0.
\]
At the center,
\[
F'''(0)=0.
\]
Thus the three-term Taylor polynomial at the interior root 0 satisfies:
- three distinct root-value conditions at the other interior labels ζ,ωζ,ω²ζ;
- a high-derivative condition of order M=2 at each of those same labels;
- a further high-derivative condition of order 3 at the center.

There are more displayed interpolation conditions than the three supported monomials X²,X⁵,X⁸, yet their matrix is singular because the nonzero coefficient vector (2,−3,1) satisfies all of them. In particular, the q=2 derivative row at an interior cube root can be dependent on the root-value rows in this structured sparse setting.

The example fails the full Casas–Alvero property (for instance, the fourth derivative has no common root with F), so it does not challenge the conjecture. It does rule out a purely dimension-counting multipoint argument. Any successful extension must exploit the *complete consecutive family* of derivative orders M,…,n−1, or additional relations between the different witness locations; a few extra rows, even at high orders, do not suffice.
