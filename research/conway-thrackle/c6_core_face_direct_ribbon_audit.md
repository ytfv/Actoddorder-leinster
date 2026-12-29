# Direct C6 core-face audit from the rotation system

This is a finite base-case certificate for the crossing-core theorem. It uses the actual dart rotation system, rather than the interlacement projection formula used by the JavaScript census.

## What is enumerated

For \(C_6\), each of the six original edges has three independent edges, so there are \(6^6=46{,}656\) labelled crossing-order assignments. For each assignment the program tests all \(2^9=512\) crossing rotations. It constructs the full planarization on 48 darts and counts face cycles of \(\operatorname{rot}\circ\operatorname{rev}\). The sphere test is \(V-E+F=2\), with \(V=15\) and \(E=24\).

## Recovering crossing-core faces

A core face is generally a union of several faces of the full cycle drawing: restoring the crossing-free terminal arcs can split a core face. Therefore it would be incorrect to test only whether one full face contains a vertex cover.

At each original degree-two vertex \(i\), the two darts incident with that vertex lie on the two sides of the terminal arc that runs through \(i\), from the last internal crossing on one edge to the first internal crossing on the next. Removing that terminal arc merges those two full faces. The program unions their face IDs in a disjoint-set structure, for every original vertex. The resulting components are exactly the faces of the crossing core. Each component is then tested for being a vertex cover of \(C_6\).

This distinction also explains why the two-sided full-face mask checker is not, by itself, a core-face checker: marking both faces at a vertex fixes the incidence convention, but does not perform the required face mergers.

## Reproduction and result

Run:

~~~sh
g++ -O3 -std=c++17 c6_core_face_direct_ribbon_audit.cpp -o c6_core_face_direct_ribbon_audit
./c6_core_face_direct_ribbon_audit
~~~

Independently replayed output:

~~~text
total=23887872 planar=16 core_face_vertex_covers=0
[[0,3],[1,4],[2,5]] : 16
~~~

Thus all 16 planar labelled C6 patterns have the same three core-face vertex sets, none of which covers the cycle. This validates the C6 base used by the uniform core-face argument. It does not validate the all-length geometric classification by computation and does not prove the unrestricted figure-eight exclusion.
