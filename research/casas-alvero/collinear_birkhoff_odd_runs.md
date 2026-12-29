# Real/collinear derivative witnesses: supported odd-run obstruction

**Status:** Unconditional restricted witness-pattern obstruction using classical Birkhoff interpolation; independently checking applicability and novelty. Not a proof for arbitrary real-witness words or complex configurations.

Suppose a nontrivial characteristic-zero CA polynomial of degree n has a chosen witness for each derivative order 1,…,n−1, all on one affine real line. Normalize that line to the real axis, leaving k≥2 distinct witness nodes \(x_1<\cdots<x_k\). The polynomial has value zero at every node. Record an incidence matrix with a 1 in column0 at each node, and exactly one 1 in each derivative column \(1,\ldots,n-1\) for its chosen witness; column n all zeros. Total prescribed zeros n+k−1.

A positive run means a maximal consecutive sequence of 1 entries in a single row, with first column strictly positive. A supported run has some entry at strictly smaller column in both an earlier and a later row. Here every positive run at an interior node is supported because the original matrix has all column0 roots. Initial blocks beginning in column0 cannot be supported. Extremal-node runs cannot be supported.

The classical Atkinson–Sharma regularity criterion (Atkinson and Sharma, SIAM J. Numer. Anal. 6 (1969), 230–235, https://doi.org/10.1137/0706021) states that a square interpolation incidence with n+1 entries, the Pólya prefix condition, and no supported odd-length run is poised for every strictly ordered real choice of nodes. (See also the formulation in the research paper https://www.sciencedirect.com/science/article/pii/S0885064X16300772, Theorem 8.)

If the original incidence has at most k−2 odd positive runs at interior nodes, delete the terminal entry of each of those runs (leaving an even run or deleting a singleton). These deletions cannot create a new run or support. To obtain exactly k−2 deletions total, repeatedly delete the terminal entry of an initial block beginning at column0, preserving it as initial or deleting it; initially at least k such entries exist. These deletions likewise cannot introduce a supported odd run. The remaining n+1 conditions satisfy Pólya: in first j+1 columns (0≤j≤n−1), original count k+j, so after at most k−2 deletions at least j+2 remain; all n+1 entries are in first n+1 columns. Hence the remaining homogeneous interpolation problem has only the zero polynomial, contradiction to monicity. Therefore:

\[
\boxed{\text{Any collinear-witness CA counterexample must have at least }k-1\text{ odd noninitial runs at interior witness nodes.}}
\]

This does not assume all roots lie on the real axis. For k=2 it recovers the two-site impossibility; for k=3, at least two odd positive runs at the middle node are necessary. It does not exclude arbitrary interleaved words: degree9 with derivative word A,B,C,A,B,C,A,B at A<B<C gives three odd middle runs and only one redundant entry to delete. That word is an obstruction to this sufficient regularity method, not a CA counterexample.
