# Exact finite path-window transition graphs: a limitation of local approaches

A directed k-edge simple thrackled path is specified by all crossing orders and signs. Its planarization rotation system is planar iff the number of faces is E−V+2 (connected orientable ribbon surface genus0). Consequently it suffices to enumerate signed order patterns whose planarization has genus0. Starting at the unique two-edge path, extend the path at its terminal vertex: in the existing planarization, the new last edge must traverse a face walk crossing one segment of each nonadjacent earlier edge exactly once and the adjacent last edge not at all. Enumerate all such face walks, inserting the new crossing in the selected segment's order and determining sign from which bank is entered. Check final planarization genus0. Every actual extension appears; conversely genus0 gives the rotation-system embedding and hence an actual thrackle of the path. The certificate uses oriented patterns (reflections not identified).

Exact counts: 2-edge path 1, 3-edge 2, 4-edge 6, 5-edge 40, 6-edge 474, 7-edge 9526. Independent brute-force 5-edge enumeration (288 crossing-order choices ×64 sign choices) confirms 40, and 4-edge orders/signs match the six Lovász–Pach–Szegedy types. All counts and transition graphs reproducible via path_window_transition_certificate.js.

For each k, put a vertex per k-edge pattern and arc U→V if some (k+1)-edge pattern restricts to U on its first k and V on its last k. Exact graph statistics:

| k | states | directed arcs | SCC size | states with self-loop |
|---|---:|---:|---:|---:|
|2|1|1|1|1|
|3|2|4|2|2|
|4|6|16|6|2|
|5|40|256|40|6|
|6|474|4860|474|8|

Every graph is strongly connected and contains a self-loop. Therefore for any two prescribed endpoint window patterns, every sufficiently large length (including either parity) has an allowed transition word. Proof: connect first pattern to a self-loop state and then to last pattern; insert any required number of self-loops. This is a rigorous obstruction to an argument using only independently realizable path windows through length7: it cannot force a parity obstruction on sufficiently long lobe interiors. This does **not** imply that the assembled transition words are globally realizable as paths or cycles; indeed overlap consistency of adjacent windows only constrains bounded-distance pairs. A full proof must exploit nonlocal crossing/rotation data, or additional global constraints that cannot be pumped in these graphs.

LPS's 4-path sign types a,b,c,A,B,C give transition set CC,cc,cb,CB,Ab,aB,ca,CA,aC,Ac,Aa,aA,bC,Bc,Bb,bB, consistent with their restricted nonzero-shift lemma. They excluded Θ(3,3,3) by exploiting no zero type in C6. The primitive full-order graphs above demonstrate why the same local extension alone cannot address arbitrary even lobes. No claim of a complete thrackle proof.
