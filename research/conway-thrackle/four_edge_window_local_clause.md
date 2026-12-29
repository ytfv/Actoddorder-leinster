# Four-edge window clause for the figure-eight order system

**Status: a uniformly valid local necessary condition, independently checked; not a proof of Conway's conjecture and not a counterexample.**

## 1. Four-consecutive-edge window lemma

Take four consecutive directed edges \(e_0,e_1,e_2,e_3\) of one lobe of a figure-eight \(C_p\vee C_q\), with \(p,q\ge6\) even. These four strands have all six pairwise crossings in the complete-strand blow-up: \(01,12,23\) are endpoint-gadget crossings at three degree-two vertices, and \(02,03,13\) are ordinary independent-edge crossings.

At each degree-two vertex, the endpoint gadget has one crossing between the two outward germs. Either sign contracts to the same original valence-two vertex: choose the two auxiliary free ends in either order inside the small disk, while keeping the two original edge attachments fixed. The three disks are disjoint, so choose the three gadget signs independently. Fix the adjacent-pair sign bits \(01,12,23\) to be \(1\) (negative in the ordered-pair convention). The signs for \(02,03,13\) remain free.

Because the adjacent pairs occur at endpoints of the corresponding strands, the crossing orders restricted to these four strands must be
\[
e_1:(e_0,e_3,e_2),\qquad e_2:(e_1,e_0,e_3).
\]
The two end strands have the choices
\[
e_0:(e_2,e_3,e_1)\ \text{or }(e_3,e_2,e_1),
\]
\[
e_3:(e_2,e_0,e_1)\ \text{or }(e_2,e_1,e_0).
\]

**Lemma.** The combination
\[
e_0:(e_3,e_2,e_1),\qquad e_3:(e_2,e_1,e_0)
\]
has no planar four-strand realization, regardless of the three ordinary-crossing signs. Each of the other three combinations has exactly two planar sign assignments.

The complete exact table, with sign bits ordered as \((01,02,03,12,13,23)\), is:

| Order on \(e_0\) | Order on \(e_3\) | Planar sign bits |
|---|---|---|
| \((2,3,1)\) | \((2,0,1)\) | \((1,0,1,1,0,1)\), \((1,1,0,1,1,1)\) |
| \((2,3,1)\) | \((2,1,0)\) | \((1,1,1,1,0,1)\), \((1,0,0,1,1,1)\) |
| \((3,2,1)\) | \((2,0,1)\) | \((1,1,0,1,0,1)\), \((1,0,1,1,1,1)\) |
| \((3,2,1)\) | \((2,1,0)\) | none |

## 2. Independent exact certificate

Run from this directory:

    python3 four_edge_window_exact_check.py

The checker constructs the four-strand dart rotation system. It then computes every face-boundary vector over \(\mathbb F_2\) and checks that the face boundaries span the full graph cycle space. The graph is connected with \(E=16\), \(V=14\), and cycle rank \(E-V+1=3\). For the capped orientable ribbon surface, the first homology has dimension
\[
\dim H_1=E-V+1-\operatorname{rank}(\text{face-boundary map}),
\]
so this dimension is zero exactly when the realization is on the sphere.

The script checks all \(4\cdot2^3=32\) admissible order/sign cases and asserts the complete table. This is a different planarity test from the branch's C++ face-count/genus census. The output ends:

    PASS: all 32 admissible order/sign cases independently checked.

## 3. How this fits the all-length attack

The lemma applies to every four-consecutive-edge window whose three internal vertices are degree two. There are \(p-3\) such windows on the first lobe and \(q-3\) on the second. It supplies a uniform clause on the crossing orders of the two end edges in each window.

It does **not** by itself exclude an even lobe: three of the four end-order combinations remain locally possible, and no argument has been proved that overlapping windows force the forbidden combination. Nor does this clause control four-strand restrictions involving both lobes or the degree-four touching vertex.

The branch's existing complete-four-strand locality theorem says that a full complete-strand arrangement is planar exactly when all of its four-strand restrictions are planar. Thus the present result is one explicit family of local clauses inside that global criterion; the remaining task is to combine it with the mixed-lobe four-strand clauses and the full rooted matrix conditions. The exact diagonal obstruction and mixed-defect quotient tools are already documented in:

- idempotent_diagonal_elimination.md
- mixed_defect_quotient_reduction.md
- gram_commutant_lemma.md
- complete_four_strand_locality.md

No implication from this one family of window clauses to a global contradiction is claimed. No bounded-length exclusion is being presented as a uniform proof.
