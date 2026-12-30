# Counterexample to pruned-core face-cover strengthening

A tempting way to eliminate the k=2 simultaneous core-core case (see core_core_intersection_rank.md) is to prune the short degree-two tip of one core; its remainder lies in one face of the other core. Unfortunately the strengthened single-lobe statement "a face of the core pruned at one degree-two self-crossing cannot contain a vertex cover" is FALSE already for C6.

Order the nine independent-edge crossing labels lexicographically by pair of original edge indices, as in C6_crossing_core_cover_census.js. Use word, grouped by oriented original edge,

    [0,2,1] [3,5,4] [6,0,7] [8,3,1] [2,6,4] [5,8,7].

Its zero-diagonal F2 interlacement matrix is symmetric idempotent (diagonal vector all zero), hence this is a realizable plane cycle. Original vertex sets in the three occupied core faces are {0,3}, {1,4}, {2,5}. The retained segment between crossing labels 2 and 1 on original edge 0 has incident core faces {2,5} and {1,4}. Its endpoint crossing 1 is degree two in the core because it is the last crossing along edges 0 and 3. Delete crossing 1 and its two incident retained segments. The two core faces merge, and their union contains {1,2,4,5}, a vertex cover of C6.

Verification by exact extension of the existing census: for every Euler interval form its active crossing vector s and projected face labels (Xs,(I+X)s). Associate each occupied full checkerboard face to the corresponding original-vertex core-face component (union via terminal chords). For the interval between labels 2 and 1 the projected labels belong to components 2 and 1 respectively in the above order. In all 16 planar signed C6 possibilities at least one retained segment separates two occupied core faces whose vertex union is a cover.

This is a counterexample only to the proposed pruning strengthening, not to Conway's conjecture. In particular the k=2 symmetric core-intersection case cannot be excluded merely by claiming the core-cover theorem survives a single degree-two tip removal.
Explicit bitmask certificate (bit i corresponds to crossing i): interlacement rows [126,497,497,497,399,399,399,126,126]; original vertex projected face pairs [(0,0),(126,121),(399,432),(0,254),(126,394),(399,47)]. The interval after the first two symbols has active mask 5 and projected pair (399,394), incident to vertex 2's first-color face and vertex 4's second-color face. The row masks directly satisfy X^2=X over F2.
