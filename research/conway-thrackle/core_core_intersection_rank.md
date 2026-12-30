# Core-core intersection obstruction

Status: rigorous new necessary conditions; unrestricted figure-eight remains open. Derived from the crossing-core face-cover theorem in crossing_core_face_cover_proof.md. Let A and B be the two even lobes of a hypothetical plane thrackle, with crossing cores H_A and H_B. A core segment means an edge between consecutive self-crossings on one original edge, before mixed crossings are subdivided.

## At least two core-core crossings

The per-edge consequence of the core-cover theorem says every original A edge meets H_B, and conversely. Suppose H_A and H_B were disjoint. As connected H_B lies in a single complementary face F of H_A, choose an A edge e with both endpoints outside F; such e exists because no single face contains a vertex cover. The terminal portions of e lie in the other faces containing its endpoints, and the middle/core lies in H_A. Thus e cannot meet H_B, contradiction.

Every retained core segment s of H_A is non-bridge: removing all segments of its original edge a leaves the remaining original edge chains connected and spanning every self-crossing vertex, since each crossing on a belongs also to another edge. Connectivity of the remaining chains follows from connectivity of the complement of cycle adjacency after deleting one edge label. The same applies to H_B. If the cores met in exactly one crossing X, choose simple cycles containing the two crossed segments. Those two Jordan curves would cross exactly once, impossible. Hence at least two mixed crossings lie internally in both lobes.

## General cycle-space rank and cut constraint

Let k be the number of core-core crossings. Enumerate them. For each core H define the linear map R_H from its F2 cycle space to F2^k, taking a cycle to its incidence bits on the segments containing the crossing locations (repeated segment coordinates allowed). Put U_H=im R_H. In the plane any two closed mod-2 walks have even transverse intersection. Therefore

    U_A orthogonal to U_B.

Let c_H be the number of components of the core after removing the k marked interior points. Treat any open interval isolated between successive marked points as its own component. Subdivide the original segments so each marked point lies inside a distinct edge, then delete those edges. This gives the same count. The cycle rank difference of a connected graph before deletion and after deleting k edges is k-c_H+1. This is exactly rank(R_H), since its kernel is the cycle space of the deleted graph. Consequently

    c_A+c_B >= k+2.

All crossing locations are on nonbridges. Hence each U_H has full support (though not necessarily full rank), and each c_H<=k. Moreover, the components of H_B away from marked crossings lie in complementary faces of H_A, so H_B visits at most c_B such faces. For every A edge with neither terminal endpoint in these visited faces, its mandatory meeting with H_B must be a core-core crossing. These edges therefore number at most the distinct A labels represented among the k crossings. Symmetric statements hold for B.

## Full classification when k=2

For k=2, each U_H is nonzero and has full support. Orthogonality forces both equal span{(1,1)}. Thus deleting the two marked points disconnects each core. Either the points lie on the same retained segment, or their distinct segments form a 2-edge cut.

In the latter case, the two segments must meet a single degree-2 self-crossing vertex, where both respective original edge chains terminate. Proof: if both segments lie on the same original edge label, remaining label chains form a connected spanning graph, contradiction. If labels a,b differ, all remaining label chains still form a connected graph (the complement of cycle adjacency restricted to p-2>=4 vertices is connected: a nontrivial disconnect would require each label in either part to be cycle-adjacent to every label in the other; both parts then have size at most two, and a 2+2 split forces a four-cycle in the original p-cycle, impossible). This graph spans all self-crossing vertices except possibly a∩b (when these labels are independent). Disconnecting H after deletion of only two retained segments can therefore only isolate that single crossing. Each of its two labels contributes at least one retained segment (p-3>=3 crossings per edge). Isolation requires exactly one remaining-direction segment of each label, both deleted. This is precisely the asserted degree-2 configuration. Conversely deleting those two segments does isolate the vertex.

The two cores cannot both have their two marked points on single retained segments, since this would repeat one original mixed edge pair. Thus at least one lobe has the special adjacent-segment degree-2 configuration.

These restrictions are not a proof of k=2 impossibility. The visited-face counting inequality does not currently yield a uniform linear lower bound in p,q; a single core face can potentially contain many vertices, and the existing theorem only excludes a full vertex cover. Fundamental remaining gap: exclude arbitrary mutually interleaving crossing cores (or prove a global argument that strengthens these local rank/cut constraints).