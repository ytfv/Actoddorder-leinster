# Exact elimination of the diagonal in the rooted interlacement system

Status: an exact algebraic reduction and independently tested certificate generator. It does **not** yet prove that the remaining order constraints are inconsistent for all even p,q.

Let A be a symmetric zero-diagonal matrix over GF(2), let a be the distinguished root-interlacement vector, let D=diag(d_1,...,d_c), and set B=A+D. For the figure-eight application, a is 1 exactly on mixed-lobe crossings, so |a|=pq-4 is even.

## Theorem: exact diagonal-elimination criterion

There exists a diagonal D such that

    B^2=B,       Ba=0

if and only if all four conditions below hold.

1. Every row of A has even weight: A 1=0.
2. Every nonedge {i,j} of the interlacement graph has an even number of common neighbours: (A^2)_ij=0 whenever A_ij=0 and i≠j.
3. On every edge {i,j}, the equation
       d_i+d_j = 1+(A^2)_ij
   is consistent as a signed-graph two-colouring problem.
4. The mixed vertices are pinned by
       d_i=(Aa)_i  when a_i=1,
   while every vertex with a_i=0 satisfies (Aa)_i=0. The pins in each connected component of the signed graph must agree with its relative two-colouring.

The diagonal is then determined up to one global flip on each connected component containing no mixed vertex. Thus one does not need to enumerate 2^c diagonal choices.

### Proof

Write B_ij=A_ij+d_i delta_ij. On the diagonal,

    (B^2)_ii = sum_k B_ik^2 = sum_k B_ik
             = (A 1)_i+d_i.

Since B_ii=d_i, the diagonal equations are equivalent to A1=0.

For i≠j, symmetry and the zero diagonal of A give

    (B^2)_ij = sum_k A_ik A_jk + A_ij(d_i+d_j)
             = (A^2)_ij + A_ij(d_i+d_j).

Equating this to B_ij=A_ij gives exactly conditions 2 and 3.

Finally,

    (Ba)_i = (Aa)_i+d_i a_i.

If a_i=0 this forces (Aa)_i=0; if a_i=1 it fixes d_i=(Aa)_i. The remaining edge equations are a signed graph: each interlacement edge {i,j} carries label 1+(A^2)_ij and asks that the endpoint labels d_i,d_j differ by that amount. Such labels exist precisely when every cycle has even label-sum and all prescribed mixed pins are compatible along paths. This proves necessity and sufficiency. The implementation directly rechecks B^2=B and Ba=0 before returning a successful diagonal.

## What the certificates mean

The checker can reject a fixed crossing order with one of five exact witnesses:

- an odd-degree vertex of the interlacement graph;
- a self-crossing with an odd number of mixed neighbours (violating Ba=0);
- a nonadjacent pair with an odd common-neighbour count;
- a closed interlacement cycle whose signed edge labels sum to 1;
- two mixed vertices whose forced diagonal values disagree with the signed path joining them.

Each witness is locally checkable from A and a alone. This is stronger than merely reporting that a SAT instance has no diagonal assignment.

## Specialisation to the three crossing classes

Order indices as self-A, self-B, mixed and write

    A = [ P   0   U  ]
        [ 0   Q   V  ]
        [ U^T V^T R  ],       a=(0,0,1).

The diagonal conditions A1=0 and Ba=0 imply

    P1=0, Q1=0, U1=0, V1=0,
    d_mixed = R1 = U^T1+V^T1.

Thus every mixed diagonal bit is forced by its mixed-neighbour parity; all remaining diagonal freedom is on self-crossings. The nonedge common-neighbour test between self-A and self-B is precisely UV^T=0. The other common-neighbour and signed-cycle tests retain the within-lobe and self/mixed interactions that are lost by weaker rectangle-parity relaxations.

The outstanding uniform statement can now be posed without any diagonal variables:

**Target.** For every even p,q≥6 and every legal edge-by-edge crossing order of C_p∨C_q, at least one of the five obstruction types above occurs.

Proving this target would rule out the full rooted matrix system and, by the exact rooted circuit-nullity criterion, the thrackle. A successful diagonal output for a legal order is not yet to be called a counterexample until the returned full matrix is checked and the associated rotation system has genus zero. The matrix criterion itself gives that final realization test.

## Reproduction

The standalone Python 3 script in this directory has no third-party dependencies. Run:

    python3 idempotent_diagonal_elimination.py --self-test

It compares the signed-graph algorithm with brute-force enumeration of every diagonal D for every symmetric zero-diagonal matrix A of order at most five and every even-weight vector a. It also independently replays every failure certificate and directly verifies every returned success.

Recorded result on 29 December 2026:

    PASS; 16,933 exhaustive comparisons; largest order 5;
    all failure certificates independently replayed.

For a particular matrix, pipe JSON of the form

    {"A":[[0,1],[1,0]],"a":[1,1]}

to the script. The output is either a verified diagonal and B, or an explicit obstruction certificate.
