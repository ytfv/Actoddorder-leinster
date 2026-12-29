# Even figure-eight Gauss matrix: block reduction and exact relaxation countermodels

Status: partial research, not a proof of Conway's conjecture. The purpose is to isolate the mixed-lobe algebraic obstruction and prevent false low-rank arguments. Context: Filković, arXiv:2612.39642v1, §§2–3, and the team's checkerboard/circuit-nullity reduction. All matrices below are over F2.

Let p,q≥6 be even. Traverse the two lobes A,B in order from their common vertex, and smooth the touching rotation by joining across lobes to form one Euler word. Omit the root symbol. There is a crossing symbol for each independent edge pair; each symbol occurs twice, once in each involved edge block. Write the interlacement adjacency matrix I (zero diagonal), and B=I+D with D diagonal. The team's checkerboard criterion imposes B²=B and Ba=0, where a is the indicator of mixed-lobe crossings. We use these as necessary conditions here, not claim a new sufficiency proof.

## 1. First parity relaxation has uniform models

Each original edge block has odd length: N−3 or N−5, N=p+q. Index all occurrence positions from 0. Hence block starts alternate parity. Let H be the graph whose vertices are original edge labels and edges are crossing symbols. Prescribe orientation imbalance b_i=+1 for blocks starting at even occurrence position, −1 otherwise. The sum is zero. For a cut S of smaller-side size k, each vertex on the smaller side is missing at most four crossing-neighbours on the other side. Hence |δ(S)|≥k(N−k−4)≥k≥|Σ_{i∈S} b_i|. The standard prescribed-outdegree criterion follows by capacitated bipartite matching: each crossing edge supplies one unit to one of its two endpoints, each vertex demands (d_i+b_i)/2 units; Hall inequalities are exactly the cut inequalities. So an orientation with these imbalances exists. Put outgoing crossing labels at even positions, incoming at odd positions. Each symbol has opposite-parity occurrences, hence even interlacement degree (the parity of its degree equals the number of occurrences strictly between its two visits). Thus diag(B²)=diag(B) has models at every even p,q≥6. These are abstract words, not plane drawings.

## 2. Exact block decomposition

Order symbols AA,BB,M (mixed). Internal A and internal B chords never interlace, so

    B = [ X   0   U  ]
        [ 0   Y   V  ]
        [ Uᵀ Vᵀ W  ].

Write 1 for the all-ones vector in mixed-index space. Ba=0 says U1=V1=W1=0. The block identities from B²=B are

    X²+UUᵀ=X,  Y²+VVᵀ=Y,  UVᵀ=0,
    XU+UW=U,  YV+VW=V,
    W²+W=UᵀU+VᵀV.

A row of U is the indicator of the consecutive mixed occurrences strictly between the two visits of an internal A crossing, in A's mixed order. V is analogous. In particular U1=V1=0 says each such interval has even length.

## 3. Uniform model even for UVᵀ=0, UUᵀ=VVᵀ=0

Index edges around each lobe by 0,…,p−1 or 0,…,q−1. On every even-index edge put all mixed crossings in a contiguous chunk at the START of the edge; on every odd-index edge put them at the END. The remaining internal symbols occupy the other contiguous chunk. Let s_i be the cut-incidence vector of internal A crossing pairs with one edge label <i and the other ≥i. A mixed symbol on A edge i has U-column s_i if i is even and s_{i+1} if i is odd. Thus edge pairs (1,2),(3,4),… share a column; center-incident edges 0,p−1 both have zero column, since s_0=s_p=0. The same applies to V on B.

Every pair of nonzero column groups has exactly 2×2=4 mixed crossing symbols, because the only missing mixed pairs involve the two center-incident edges of each lobe. Hence Σ_c u(c)v(c)ᵀ=0, proving UVᵀ=0 identically. Each group also has even cardinality, yielding UUᵀ=VVᵀ=0 and U1=V1=0. This is a genuine countermodel to any assertion that mixed interval rectangle parity alone must fail.

One can also satisfy every even-chord condition. Internal crossings on each lobe separately have odd block lengths p−3 or q−3. The complement of cyclic edge adjacency has missing degree two, so the orientation argument in §1 applies with cut bound k(p−k−2)≥k for p≥6, and similarly q. Every mixed block length is even (q or q−2 on A, p or p−2 on B), so it does not change internal endpoint parity. For mixed symbols orient the bipartite crossing graph Eulerianly (all degrees even), and assign its outgoing/incoming edges to even/odd *global* occurrence positions in each mixed chunk. Thus every crossing symbol has opposite-parity visits. Define D_M by the row sums of the mixed interlacement adjacency, so W1=0. In this specific chunk model the mixed rank and global position parity agree, so mixed ranks themselves are opposite parity and D_M=0. The internal diagonal is unconstrained by Ba=0. Hence all these necessary relaxations hold. The remaining B² block equations are NOT asserted to hold.

If desired, choose the internal orders from individual planar even-cycle thrackles (which exist), and their own checkerboard diagonals X,Y. Then X²=X,Y²=Y, so even the two within-self equations hold, since UUᵀ=VVᵀ=0. The unsolved identities are the cross equations and the W² equation.

## 4. Within-self equations reduce to individual-lobe idempotence, generally

For any U with even intervals, let E=diag(ε_r), where ε_r is the parity of the number of mixed visits before the first occurrence of internal chord r. For rows r,s, their dot product is zero if the intervals are disjoint or nested (even lengths), and equals ε_r+ε_s if their internal chord endpoints interlace. This remains valid if interval endpoints share a gap in the mixed order, since the overlap length may then be zero. Therefore

    UUᵀ = I_A E + E I_A,

where I_A is the internal interlacement adjacency. Put X₀=X+E. As E²=E and X has off-diagonal I_A, the equation X²+X=UUᵀ is exactly X₀²=X₀. Similarly Y₀=Y+F with F the B mixed-prefix parity diagonal. Consequently no new obstruction arises from the within-self equations once the two individual lobes have suitable idempotent matrices and their mixed intervals are even.

## 5. Cross equations as alternating projection equalities

Let a(c),b(c) be the zero-based ranks of mixed symbol c in the A and B mixed orders, respectively, both orders permutations of the M=pq−4 symbols. Mixed symbols interlace exactly when their two ranks agree in relative order. Let T_A(c,d)=[a(c)<a(d)] and T_B similarly, and J be all ones. The zero-diagonal mixed adjacency is J+Id+T_A+T_B. Its row sum is 1+a(c)+b(c) because M is even. Thus W1=0 fixes the mixed diagonal uniquely and gives

    W = J + T_A + T_B + diag(a+b).

For a column u(c) of U, and r an internal row with first mixed gap g_r and interval even length, the number of its mixed symbols before c in A order is 0 mod2 outside the interval, and a(c)−g_r inside it. In vector notation

    Σ_{a(d)<a(c)} u(d) = (a(c) Id+E)u(c).

Using U1=0, substitute into XU+UW=U and X=X₀+E. The equation is precisely

    P_b(c):=Σ_{b(d)<b(c)}u(d) = (X₀+Id+b(c)Id)u(c).

Hence writing c_0,…,c_{M−1} in B mixed order, it is equivalent to

* (X₀+Id)u(c_0)=0 and (X₀+Id)u(c_{M−1})=0;
* for even b, X₀u(c_b)=X₀u(c_{b+1});
* for odd b, (X₀+Id)u(c_b)=(X₀+Id)u(c_{b+1}).

Necessity follows by P_{b+1}=P_b+u(c_b), and sufficiency by induction from P_0=0 (the final equation follows from U1=0). The symmetric statement holds for V in A mixed order. When X₀ is idempotent this says alternate consecutive pairs agree under each complementary projection. It is suggestive of the checkerboard dual-face walk through one lobe by the other, but no planar reconstruction is inferred.

In the paired chunk model, each nonzero U-state is an independent cut vector s_{2k} (independence follows from connectivity of the internal crossing graph, whose incidence map has kernel only constants). For two consecutive mixed symbols c,d in A mixed order with same U-state, the cross equation gives U(W_c+W_d)=0. Their W-column difference away from c,d is the indicator of the interval strictly between their B ranks (endpoints, if included, cancel since U-states equal). Thus that B interval contains an even number of visits of every nonzero U-state group. Equivalently each nonzero group flips one coordinate of a parity walk, and every occurrence of that group flips along the same hypercube edge. The used hypercube edges form a forest (a cycle would use some coordinate twice, impossible if at most one edge per coordinate). This restriction alone still has backtracking models: arrange same groups consecutively in pairs. The final W² equation and consistency with individual lobe projections remain essential.

## 6. Nonclaims and next step

No obstruction to all identities has been proved. The rank-zero/cut-space approach cannot stop at even interlacement degrees, Ba=0, UVᵀ=0, or within-self idempotence. The remaining alternating face-class equalities and W²+W=UᵀU+VᵀV must be combined with actual edge-block constraints. Filković's finite SAT exclusions do not imply a uniform contradiction. The constructed abstract patterns do not certify realizability or give a thrackle counterexample.
