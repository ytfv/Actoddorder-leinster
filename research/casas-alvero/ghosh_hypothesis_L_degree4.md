# Ghosh Hypothesis L: unconditional degree-four case

Status: proved. This note establishes Hypothesis L for n=4, for every word and unused index, with exponent B=2. It does not address n>=5.

## Setup

By relabelling, take j_1=1 and u=4, and write
[
(z_1,z_2,z_3,z_4)=(0,0,x,y).
]
The remaining selected indices j_2,j_3 belong to {1,2,3}. The lowest-degree homogeneous parts of Q_2 and Q_3 are
[
E_2=e_2(z_k-z_{j_2}),qquad E_3=e_1(z_k-z_{j_3}).
]
Direct expansion gives
[
E_2=xyquad(j_2=1,2),qquad E_2=3x^2-2xyquad(j_2=3),
]
and
[
E_3=x+yquad(j_3=1,2),qquad E_3=y-3xquad(j_3=3).
]

## No common projective zero

There are four cases.

1. If j_2 is 1 or 2 and j_3 is 1 or 2, then xy=x+y=0 implies x=y=0.
2. If j_2 is 1 or 2 and j_3=3, then xy=y-3x=0 implies x=y=0.
3. If j_2=3 and j_3 is 1 or 2, then y=-x and 3x^2-2xy=5x^2=0, so x=y=0.
4. If j_2=j_3=3, then y=3x and 3x^2-2xy=-3x^2=0, so x=y=0.

Thus E_2,E_3 have no common zero on the unit sphere. By compactness there is delta>0 such that
[
max(|E_2(v)|,|E_3(v)|)geqdelta
]
for every v in C^2 with ||v||=1.

## Uniform estimate

The exact definitions give
[
Q_{2,mathbf c}(rv)=r^2E_2(v)+O_K(r^3),qquad
Q_{3,mathbf c}(rv)=rE_3(v)+O_K(r^2),
]
uniformly for c in any fixed compact K and unit v. This follows because the remaining terms are homogeneous of degrees 3 and 2 respectively, with coefficients bounded on K.

Choose r small enough that the first error is at most (delta/2)r^2 and the second at most (delta/2)r. If |E_2(v)|>=delta/2, then |Q_2(rv)|>=(delta/2)r^2. Otherwise |E_3(v)|>=delta, so |Q_3(rv)|>=(delta/2)r. For r<=1 this is at least (delta/2)r^2.

Therefore, after possibly decreasing the radius,
[
|Q_{mathbf c}(y)|geq A_K|y|^2
]
for all sufficiently small y, uniformly for c in K. Taking K to be a compact neighborhood of the finite grid G_4 proves Hypothesis L for n=4, with B=2.

## Scope and limitation

This proof uses the special degree-four fact that E_2 and E_3 have no common nonzero zero. It is not an all-degree proof and makes no assertion that the leading homogeneous E_i have only the origin as a common zero for n>=5. No counterexample to Hypothesis L is produced here.
