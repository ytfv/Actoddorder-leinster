# Exact obstruction to a naive multipoint Pascal extension

**Purpose.** Record a concrete counterexample to the tempting claim that Taylor sparsity at one interior root, together with vanishing at several other interior roots, automatically gives a full-rank interpolation matrix. This is not a Casas–Alvero counterexample.

Consider
\[
F(X)=X^7-9X^4+8X=X(X^3-1)(X^3-8).
\]
Its distinct roots are
\[
0,\quad 1,\omega,\omega^2,\quad
2,2\omega,2\omega^2,
\qquad \omega^3=1,\ \omega\ne1.
\]
All seven roots are simple. The three roots 2,2ω,2ω² are the vertices of the outer equilateral triangle of circumradius 2. The roots 1,ω,ω² form the concentric triangle scaled by 1/2, and 0 is its center. Hence 0,1,ω,ω² are all strictly interior points of the convex hull of the full root set.

Expand at the interior root 0. The Taylor support is only
\[
\{1,4,7\},\qquad F(X)=8X-9X^4+X^7.
\]
At each of the other three interior roots z∈{1,ω,ω²}, we have z³=1 and therefore z⁴=z, z⁷=z. The evaluation row on the three supported monomials is
\[
(z,z^4,z^7)=(z,z,z).
\]
Thus the three evaluation rows are proportional and have rank one, not three, even though the three nodes are distinct and all four relevant root labels are interior.

Equivalently, the nonzero three-term polynomial F itself vanishes at all three nodes. So a general multipoint claim of the form “three distinct interior root constraints force a three-term Taylor polynomial to vanish identically” is false, even in a configuration with a strict interior root at the expansion center.

This does **not** refute the Casas–Alvero conjecture: F does not have the required common-root property for all derivatives. It only shows why the two-node Pascal-minor proof cannot be extended by counting additional root-value rows alone. Any successful multipoint extension must use the assigned *higher derivative* rows in an essential way, or exploit additional Casas–Alvero identities beyond the sparse Taylor support.
