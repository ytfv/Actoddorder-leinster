# Mixed-gap intersection and Gauss projection constraints

Status: necessary conditions and an exact algebraic attack, not a proof of the unrestricted conjecture.

For an even figure-eight with touching cyclic order at the common vertex, locally reconnect the four arcs into a single immersed circle, traversing the two original lobes consecutively (reverse one traversal if necessary). This smoothing can be performed without any additional crossings: the cyclic order consists of two consecutive pairs of lobe half-edges, and the alternative noncrossing pairing joins the lobes. The resulting Gauss word has a block per original edge. Independent original edges meet once, adjacent ones do not cross. All block lengths are odd, since an edge not incident the common vertex meets p+q-3 independent edges and one incident there meets p+q-5.

Let J be its binary chord-interlacement adjacency matrix. The theorem of Shtylla, Traldi, Zulli (https://arxiv.org/abs/0709.2933) implies the existence of a diagonal D with (J+D)^2=J+D over GF(2). Partition crossing labels into self-crossings of lobe A, self-crossings of lobe B, and the M=pq-4 mixed crossings. The A-B block is zero because all A self-visits precede all B self-visits. Let X and Y denote the respective A-mixed and B-mixed blocks. Then the A-B block of the idempotence equation is XY^T=0.

More strongly, keep original orientations and let s_m be the oriented sign of mixed crossing m. Row X_x is the indicator of mixed visits between the two visits to A's self-crossing x, and similarly Y_y on B. These linear subpaths are closed immersed loops because both endpoints are the same self-crossing. They can be rounded or perturbed locally at their own basepoints without changing mixed crossings; the basepoints of one lobe's self-crossings cannot lie on the other lobe under the generic drawing convention. Algebraic intersection of any two closed oriented loops in the plane is zero. Accordingly,

    X diag(s_m) Y^T = 0,
    X s = 0, Y s = 0, sum_m s_m = 0.

This identity includes a canonical unimodular formulation. Order the M mixed visits along A and separately along B. Define prefix height F(i,j) as the sum of signs of mixed labels whose A order is ≤i and B order ≤j. Then F(0,j)=F(i,0)=0, and for each A self-crossing with endpoint gap locations i1,i2 and B self-crossing with endpoint gap locations j1,j2,

    F(i2,j2)-F(i1,j2)-F(i2,j1)+F(i1,j1)=0.

The M-by-M submatrix of F with indices 1,...,M is L P diag(s) L^T, up to the convention on permutation matrix P, where L is the lower triangular matrix with all entries on/below the diagonal 1. In particular its determinant has absolute value 1. This imposes a paired condition on two partitions of the prefix gaps.

Indeed form the A gap graph with vertices 0,...,M and an edge joining the gap indices of the two visits to each self-crossing. Isolated gaps count as components; loops have zero incidence vector. The rank of X over either GF(2) or Q is M+1 minus the number of components, because signed differences of successive prefix rows identify the graph-incidence span with the interval-row span. Similarly for Y. Nondegeneracy of diag(s) yields rank(X)+rank(Y)≤M. In an actual drawing every row interval contains an even number of mixed crossings by algebraic sign balance. The open issue is obtaining a lower rank bound, or sharper restrictions from the unimodular height, that force contradiction; arbitrary coarse block-order patterns can have much smaller rank.

## Exact signed cut equations for fixed crossing orders

Every integer equation K2 of Filković's cut model (https://arxiv.org/html/2612.39642v1) is affine linear in the oriented crossing signs when the crossing orders and local rotations are fixed. To see this, put a linear origin at the beginning of the left bank of the cut. The indicator of Q in a positive cyclic interval (P1,P2) equals [P1<Q]-[P2<Q]+[P2<P1] as an integer; the last term cancels when taking the difference for Q1,Q2. Compare two ordinary bank endpoints p and q, with bank signs ℓ_p,ℓ_q∈{+1,-1} (left,right). Set O=1 if p's underlying crossing precedes q's in the cut-edge order, else 0. For distinct underlying crossings,

    2[p<q]-1 = O ℓ_p -(1-O)ℓ_q.

If they come from the same crossing, they are opposite bank endpoints and the comparison sign is simply ℓ_p. A corner at the far endpoint of the cut lies between the banks, so comparisons with bank endpoints are ±ℓ; the near corner always follows both. Comparisons of corners are fixed by rotation. Thus the right side of K2, after multiplying by 2, is affine in crossing signs with known coefficients. The left side is already linear, since whether a given mixed crossing falls on selected legs depends only on its order and endpoints, and the orientation of each leg is known. This may be used for rank tests or a signed linear feasibility formulation without an additional nonlinear dependence on bank-side variables.

## A rejected shortcut

One might try to compress J acting on the matrix U whose columns indicate all crossing labels incident to a given original edge. Although the blocks have odd lengths, it is NOT true that a row of JU has value one for every full block between that crossing's endpoints. A label appearing in that block may have its other visit inside the same interval, which cancels its interlacement contribution. The interval-row shortcut therefore gives false contradictions even on small examples and must not be used.
