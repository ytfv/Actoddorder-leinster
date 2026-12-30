# Obstruction to extracting a small tree from the actual local actions

**Status:** rigorous limitations, not a proof of NIU impossibility. This addresses the global no-small-splitting theorem from the prior small-edge FA note. Let \(H\leq \mathrm{SL}_2(\mathbb Q)\) be Zariski dense, with closure \(\mathrm{SL}_2(\mathbb Q_p)\) for each \(p\), as established in the hypothetical residual case. Let \(T_p\) denote the geometric Bruhat–Tits tree with edge length 1, standard vertex \(o_p\). For standard lattice/adjacent direction descriptions see [Casselman, The Bruhat–Tits tree of SL(2)](https://personal.math.ubc.ca/~cass/research/pdf/Tree.pdf).

## 1. No small edges in any minimal refinement of a local tree

Suppose \(T'\to T_p\) is an equivariant simplicial collapse of a minimal simplicial \(H\)-tree. Then **every edge stabilizer of \(T'\) is Zariski dense**.

Indeed, finite valence of \(T_p\) is essential. For a vertex \(v\), the fiber is a subtree \(Y_v\), with precisely one attachment point for each incident edge of \(T_p\) (duplicate points allowed). Minimality implies \(Y_v\) is the convex hull of these finitely many points: replacing all vertex fibers by their attachment-point hulls and retaining surviving edges would otherwise give a proper invariant subtree. Thus a finite-index subgroup of \(H_v\), the kernel of the permutation action on incident edges, fixes all of \(Y_v\) pointwise. The group \(H_v\) is dense in the open local vertex stabilizer, hence Zariski dense. Any finite-index subgroup remains Zariski dense by connectedness of \(\mathrm{SL}_2\). So every collapsed edge stabilizer contains a Zariski-dense subgroup. Every uncollapsed edge has exactly the original edge stabilizer, which is likewise dense in an open local subgroup. The same argument applies to a minimal real-tree blowup by vertex fibers with a prescribed single attachment for each incident edge.

In particular an internal JSJ decomposition of a vertex group does not directly give an \(H\)-tree with small edges: all incident edge groups have finite index and force a finite orbit of attachments. A refinement of the actual Bass–Serre tree cannot reveal a virtually solvable edge, even if one ignores global character uniqueness.

## 2. Arbitrary escaping-prime pointed ultralimits have a fixed point

Choose a finite subset \(F\subset H\) whose Q-linear span is \(M_2(\mathbb Q)\), possible by irreducibility and rationality. For all but finitely many primes each matrix is integral, and reductions span \(M_2(\mathbb F_p)\): simply clear denominators and exclude the determinant of four independent matrix columns. They cannot preserve a common line in \(\mathbb F_p^2\).

At every such prime, all of \(F\) fix \(o_p\). For any \(x\ne o_p\) some \(f\in F\) moves the first direction from \(o_p\) toward \(x\), because the adjacent directions identify equivariantly with \(\mathbb P^1(\mathbb F_p)\) and no line is common invariant. Consequently
\[
\max_{f\in F} d_p(x,fx)=2d_p(x,o_p).
\]
The equality also holds at \(x=o_p\).

Take a nonprincipal ultrafilter and any sequence \(p_n\) escaping each finite set along it, arbitrary basepoints \(x_n\), arbitrary positive scales \(\lambda_n\). Assume the diagonal \(H\)-action exists on the pointed metric ultralimit of \((T_{p_n},d_{p_n}/\lambda_n,x_n)\), i.e. \(d(x_n,hx_n)/\lambda_n\) is bounded along the ultrafilter for each fixed \(h\). The displayed equality for the finite set \(F\) implies that \(d(x_n,o_{p_n})/\lambda_n\) is bounded. Hence the standard vertices define a point in the ultralimit. Every fixed rational matrix is integral at almost every prime and fixes the corresponding standard vertex, so this point is **globally fixed by all of \(H\)**. Thus even a moving basepoint and arbitrary renormalization cannot produce a fixed-point-free small action by going to ever larger denominators/primes.

## 3. Fixed-prime rescaling

For a fixed \(p\), no finite Zariski-dense subset \(F\) as above has a common invariant end of \(T_p\), whose boundary is \(\mathbb P^1(\mathbb Q_p)\). There is a constant \(C\) such that for every \(x\in T_p\)
\[
\max_{f\in F}d_p(x,fx)\ge 2d_p(o_p,x)-C.
\]
To prove this, the minimum over \(f\) of the Gromov products \((x\mid fx)_{o_p}\) is uniformly bounded: otherwise take a sequence with all such products tending to infinity. By local finiteness, a subsequence of \(x\) converges to an end \(\xi\). By continuity on the boundary and the diverging products, every \(f\) fixes \(\xi\), impossible. Finally \(d(o_p,fx)\ge d(o_p,x)-d(o_p,fo_p)\) gives the claimed inequality.

If \(\lambda_n\to\infty\) along the ultrafilter at the fixed prime, existence of the action implies bounded scaled distances to \(o_p\), and \(o_p\) again gives a globally fixed point (all fixed \(h\) have bounded unscaled displacement there). If \(\lambda_n\to 0\), choose \(h\in H\) of positive translation length, available by local density and the open condition \(|\mathrm{tr}(h)|_p>1\). Its displacement anywhere is at least its positive translation length, so no diagonal action exists. If \(\lambda_n\to\lambda\in(0,\infty)\), the inequality bounds the unscaled basepoint distance to \(o_p\); properness of \(T_p\) therefore identifies any pointed ultralimit with the same tree, rescaled by \(\lambda^{-1}\), with its original action. It retains large arc stabilizers.

Combining the cases: any ultrafilter on the sequence of primes either concentrates at one prime or escapes every finite set; a positive scale has an extended nonnegative ultralimit. All diagonal ultralimit actions of the original rational rank-two local trees are thus either fixed-point actions or the original rescaled tree with Zariski-dense edge stabilizers. In particular the finite-stage character pinning cannot be circumvented simply by scaling the existing denominator actions to make small stabilizers.

## 4. Real projective action and laminations

Assume also real density (as in the hypothetical residual case). If \(\mathcal L\) is a nonempty \(H\)-invariant family of unoriented geodesics in the hyperbolic plane, it cannot be pairwise noncrossing. Given \(\ell\in\mathcal L\), the subset of real Möbius elements taking \(\ell\) to a geodesic crossing it transversely is open nonempty, so meets \(H\). This applies even if the family is not closed, even if endpoints are restricted to rational projective points, and prevents the simplest dual-tree construction from an invariant lamination of the projective circle. Rational point stabilizers themselves are small in NIU (a triangular subgroup injects into its diagonal torus), but small point stabilizers alone do not create an invariant noncrossing geometry.

## Remaining gap

These limitations do not exclude deformation families unrelated to the original rational local embeddings or arbitrary non-geometric trees. The existing p-tree actions have large edge stabilizers, and neither a minimal refinement of them nor an arbitrary diagonal asymptotic limit of them can supply the required small action. The NIU contradiction remains open in this route.
