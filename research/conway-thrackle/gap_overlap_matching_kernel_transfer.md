# Occupied-gap overlap and matching-kernel transfer

30 Dec 2026. Exact necessary condition for actual plane even figure-eight thrackles. This combines the previous mixed symplectic matching rank identity with the gap-quotient rank; it does not exclude all crossing orders.

Let M=pq-4, W=1^perp/<1> with standard induced symplectic pairing, and B=[[X,0,U],[0,Y,V],[U^T,V^T,L]] the exact rooted matrix. Let G_A,G_B be the occupied-gap quotient graphs in mixed_gap_quotient_cut_transfer.md, with t_A,t_B gap edges and k_A,k_B component vertices. Let R,S denote the row spaces of U,V projected in W. Their dimensions are exactly r_A=t_A-k_A, r_B=t_B-k_B, since rows augmented by 1 span the respective cycle space lifted onto the M mixed visits and quotienting kills precisely the all-ones vector. UV^T=0 gives R orthogonal to S.

## 1. Gap-overlap graph and intersection dimension

Define the bipartite multigraph H with an A occupied gap and a B occupied gap as its two vertex classes. Every mixed crossing is an edge of H (actual multiplicity retained). Let its c connected components be H_1,...,H_c. Every vector in the intersection R∩S lifts to a mixed-coordinate vector constant on each A gap and each B gap: choose representatives from the two row spaces, differing by at most 1, and add 1 to one representative if needed. The augmented row spaces contain 1. Thus the representative is exactly an indicator of a union of connected components of H.

Conversely, any such indicator represents a class in R∩S iff its selected A gaps form a binary cycle of G_A and its selected B gaps form a binary cycle of G_B, by the exact cycle lifting theorem. (All selected vectors then have even weight, as U1=V1=0 and M even.) Let T be the (k_A+k_B)-by-c binary matrix whose column i gives the boundary of the edge subset of G_A consisting of A-gap vertices of H_i, followed by the same boundary on G_B. Then

    d=dim(R∩S)=c-rank(T)-1.

Indeed the component indicators have disjoint nonempty supports in the M-coordinate space, so the map from GF(2)^c to indicators is injective, and the two cycle tests are Tz=0. The all-component vector maps to 1 and belongs to ker T by Eulerianity. In particular connected H implies d=0.

## 2. Matching-component rank filter

Define Ubar:W -> GF(2)^{n_A} by Ubar[x]=Ux, well-defined since U1=0; its adjoint sends coefficient z to [U^T z] because every U row has even weight. Define Vbar similarly. Then

    Fbar=Ubar* Ubar+Vbar* Vbar,     F=L²+L.

Its image lies in R+S. The symplectic four-matching formula for Fbar therefore strengthens to

    M+2−sum_{alpha,beta}kappa_{alpha,beta}
       <= t_A-k_A+t_B-k_B-c+rank(T)+1.

This bound is at least as strong as the former bound by n_A+n_B and entirely computable from the gap topology and mixed orders. It combines both prior reductions.

## 3. Transfer of every alternating matching component

Let K be ker Fbar. In the matching proof, the four simultaneous eigenspace intersections of P and Q (each eigenvalue 0/1) are a direct sum equal to K. Indeed in the splitting im P⊕ker P the commutator has only off-diagonal blocks, and each kernel block splits via Q and I+Q, as in the original matching proof. Consequently K is spanned by classes of component indicators of the four unions A_alpha∪B_beta. Each indicator has even weight.

For any x in K, equality Fbar x=0 gives Ubar*Ubar x=Vbar*Vbar x∈R∩S. Hence

    dim Ubar(K) <= n_A-r_A+d,
    dim Vbar(K) <= n_B-r_B+d.

These bounds have direct tests: form the matrix whose columns are the XOR of U-column gap states over each alternating component, and analogously for V. Their ranks obey the displays. Stronger still, for each matching component I the vector U^T U 1_I, modulo 1, must be one of the allowed component indicators from §1, as must V^T V 1_I; the two classes must agree. This can be checked without building L or choosing X,Y diagonals. In particular if H is connected, each such vector is constant on all mixed visits, independently for both lobes.

A useful special case: if H is connected and projected U rows are independent, n_A=r_A, then U 1_I=0 for every I, not only UV^T=0. For a two-point alternating component I={x,y}, gap-state injectivity then forces x,y to lie in the same A physical gap. If both projected row systems are independent the same pair must lie in the same gap on both lobes; as each mixed original edge-pair occurs once, at least one gap must contain an original vertex. This is an exact conditional restriction; projected row independence is not assumed universally.

## 4. Order-only cycle filter

Let N be unsigned incidence matrix of H with one column per mixed visit. Equal gap columns imply that both U,V factor through N. Thus every z∈ker N (binary cycle of H, including parallel-edge digons) has U z=V z=0, so Fz=0 in the full M-coordinate space (not merely W). Equivalently every row of the explicitly mixed-order matrix J+K_AK_B+K_BK_A lies in the cut space of H. This is testable without the self-crossing labels once gap assignments are fixed. In particular parallel edges of H must have identical F columns. This filter applies even when the prior rank bound passes.

Limits: the full block equations imply every condition here; none is claimed sufficient. No proof of connected H or projected row independence for all cases, nor a uniform contradiction from the integrated inequality, is established. The result is an exact strengthening suited to pruning crossing orders and avoiding repeated work on weaker rank relaxations.

## 5. A new local three-visit exclusion from L-invariance

In addition to F, use the off-diagonal block identity XU+UL=U. For z=e_x+e_y where x,y are two mixed visits in the same A physical gap, U z=0, and consequently ULz=0. Recall L=J+K_A+K_B. Since z has even weight, Jz=0.

For any total order K and two distinct labels occupying positions i<j, K(e_i+e_j) is supported on the open interval of positions i+1,...,j-1, plus position i iff i is even and position j iff j is odd. This follows at once by summing the two columns of K. Its total weight is even. If x,y are in the same A physical gap and the A order interval does not wrap, this adjusted interval is entirely in that gap, and its U image is zero (all its column states are equal). If the gap wraps around root, the complementary cyclic interval is contained in that gap; K_Az differs from the indicator of that complementary adjusted interval by 1, also U-null. Thus U K_B z=0.

Let N_A be the map sending each mixed visit coordinate to its A gap, summing parity. Since the K_B interval is even, pairing with all rows of U plus 1 vanishes. By the quotient cycle theorem this says exactly

    N_A K_B(e_x+e_y) belongs to the cut space of G_A.

This is a new local rule for the B mixed order, independent of the exact self-label identity and diagonal; it depends only on A gap memberships, and is symmetric in A,B.

**Consecutive three-visit clause:** if consecutive B mixed visits have A-gap labels g,h,g, then necessarily h=g. Indeed the two outer positions differ by 2, so their checkerboard-adjusted B interval consists of the middle visit and exactly one endpoint. Its projected parity is e_g+e_h, which if g!=h would be a nonzero cut of size two in G_A. That is impossible by four-edge connectivity. The cyclic wrap case is the same because complementing the adjusted interval adds N_A1, itself a cut (the entire cycle of B has even intersection with every A cycle).

Likewise, for outer visits of the same A gap at B positions i,i+3, if i is odd the two interior visits must have equal A-gap labels, because then the adjusted interval consists of the two interior visits only. If i is even, the adjusted interval consists of all four visits, and since the endpoint labels cancel, the same two interior visits again must have equal A-gap labels. Thus **any four consecutive B mixed visits g,h,k,g satisfy h=k**. Again cyclic conventions preserve this statement because M is even and the total mixed parity projects to a cut.

More generally every pair of equal A-gap labels in B order bounds an adjusted B interval whose A-gap parity support is either empty or a nonzero cut of size at least four. For short intervals this provides exact clauses; for p>=8 any size-four cut also satisfies the locality condition of the gap quotient theorem. This rule is stronger than testing only rectangle parity UV^T=0; it uses the off-diagonal idempotence equation. No uniform impossibility of all gap words has yet been proved.
