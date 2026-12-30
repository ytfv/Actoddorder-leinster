# Repeated-generator compatibility after marker/Nielsen polygon genericization

This note audits the extension from isolated product-of-commutator polygons to an arbitrary finite trace-pinning table. It does not dispute the isolated polygon construction; it identifies unavoidable repeated-generator cycles and an exact shared-commutator trace constraint.

## Repeated transition matrices yield an intrinsic 8-edge gauge cycle

Use rank-two determinant tables to encode local occurrences of a generator s. Suppose two occurrences have source ordered bases (u1,u2), (u3,u4) and image bases (v1,v2), (v3,v4). Assume each basis bracket is nonzero and preserved on passing to image. Each occurrence gives a unique determinant-one transition
\[
A_1=[v_1\ v_2][u_1\ u_2]^{-1},\qquad A_2=[v_3\ v_4][u_3\ u_4]^{-1}.
\]
To glue them as the same generator, the exact remaining condition is equality of the four cross brackets
\[
\det(u_i,u_j)=\det(v_i,v_j),\quad i=1,2,\ j=3,4.
\]
Indeed, if these hold, nondegeneracy of the determinant pairing against the basis (u1,u2) forces A_1^{-1}v_j=u_j for j=3,4, hence A_1=A_2. Conversely common A immediately gives them.

Even allowing local vertex gauges, a necessary gauge-invariant condition (when the cross brackets are nonzero) is the projective crossratio equality
\[
\frac{[u_1,u_3][u_2,u_4]}{[u_1,u_4][u_2,u_3]}
=
\frac{[v_1,v_3][v_2,v_4]}{[v_1,v_4][v_2,v_3]}.
\]
Here [u,w]=det(u,w). In the actual table each pair of corresponding edges has IDENTICAL relative H element, hence identical torus label and scalar. This condition is a balanced eight-edge dependency: one source quadrilateral minus its image quadrilateral. If the eight vertices are distinct projectively and the four source relative torus labels are pairwise distinct (genericity often improves this), it is primitive on its support. Vertex balance forces one alternating coefficient per quadrilateral; label balance forces those coefficients opposite. Neither quadrilateral alone is label-balanced. Thus genericization can isolate this intrinsically global dependency rather than remove it.

The crossratio condition alone is not sufficient for equality of determinant-one transitions (one also needs all four brackets, or projective transition equality plus scale data). But it is an exact unavoidable part of the obstruction. With a fixed anchor basis, comparison of each occurrence against that basis suffices instead of comparing all pairs of occurrences. These duplicate translated cross grids are precisely what distinguishes a representation of the finite presentation from independent representations of local polygons.

Moving frame formulation: choose frames k_i at path vertices and replace an edge labeled s by k_i^{-1}s k_j. Then the product around any closed path equals k_base^{-1}(original word)k_base. Upon deformation, if all occurrences of s still share one matrix X_s, the same telescoping identity holds. Solving transformed polygons with freely chosen occurrence transitions but without these common-generator equalities discards the original holonomy constraint. Tietze-equivalent additions of marker variables and Nielsen replacements preserving the common-generator equations cannot change the genuine finite representation variety up to its usual redundant-generator isomorphisms. They can improve the geometry of a presentation table, but not remove the repeated-generator equations while retaining equivalence.

## Boundary marker signature audit (isolated product)

For topology2's formal boundary construction write h=c_1...c_r, P_j=c_1...c_j, d_i=[a_i,y_i], S_j=d_{j+1}...d_r, A_k=d_1...d_k, B_j=P_jS_j. The d_i freely generate a free factor relative to H in formal H*F(y) by reduced-word normal form (a_i noncentral projectively). Distinct nonzero primitive abelianization signatures of mixed words prevent commutation; equal signatures can commute only as literally equal words, since primitive exponent vectors force primitive root exponents ±1 in the free product tree centralizer. Boundary duplicates A_r=B_0, A_0=1, B_r=h are treated once.

The A-A and B-B difference signatures are positive/negative interval vectors. For A_k^-1 B_j the signature is negative initial interval of length min(k,j) plus positive terminal interval starting at max(k,j)+1. Thus swapped (k,j) is the only potential interior same-signature collision. Free normal form excludes equality for k,j>0 distinct; boundary k=0 reduces to P_j=1. A-A vs B-B inverse equality needs terminal interval tail empty and P_i=P_j (thus a repeated terminal prefix), which can be removed as a redundant loop. Collisions with h^m and B_j against marker suffix words require P_j=h^m (target must preserve this prefix equality), besides already identified identical vertices. Reversing signs corresponds to inverse words. These observations justify why marking helps a single product polygon: assign compatible targets to the distinct prefixes, in particular P_j'=h'^m whenever P_j=h^m, then each target increment P_{j-1}'^-1 P_j' can be freely chosen as a commutator by choosing its factors. They do NOT give arbitrary target prefixes when those prefixes also occur in a pre-existing finite table or are tied by repeated old generators.

Specializing formal distinct words using generic y_i in actual Zariski-dense H requires nontrivial mixed word maps. This can be checked for a finite collection over Laurent series by choosing variable hyperbolics with attracting and repelling rational lines avoiding finitely many constant-coefficient translates; leading ping-pong then keeps the reduced words nontrivial projectively. Zariski density gives actual specializations outside those polynomial zero sets. This addresses accidental commutation coincidences, not the exact identical relative words arising from repeated generator action just described.

## Shared commutator generator: exact finite arithmetic restriction

If c_i=[a,b_i] in actual H, then
\[
\operatorname{tr}(a^{-1}(c_i-I))=0,
\]
because a^{-1}c_i=b_i a^{-1}b_i^{-1}. For a noncentral a, the conjugacy class of a^{-1} has affine span the full trace-fixed hyperplane in M₂: its differences span sl₂ by irreducibility of the adjoint module. The actual b_i in Zariski-dense H therefore give differences D_i=c_i−I spanning the exact three-dimensional hyperplane a·sl₂. Thus three independent actual outputs determine a^{-1} projectively as the trace-orthogonal complement, and every four outputs satisfy the polynomial rank constraint det(vec(D_1),...,vec(D_4))=0. The analogous shared second generator condition is tr(b(c_i−I))=0 for c_i=[a_i,b].

This yields a sharp trace reconstruction without recovering matrix entries. Choose three independent D_i, put G_ij=tr(D_iD_j), B_i=tr D_i, and t=tr(a). Rationality of t implies tr(a^-2)=t²−2≠0. The trace form is nondegenerate on the hyperplane (its complement is the nonisotropic line a^-1), so G invertible. Projecting I onto the D_i span and its orthogonal complement gives
\[
R:=2-B^T G^{-1}B=\frac{t^2}{t^2-2},\qquad t^2=\frac{2R}{R-1}.
\]
Here the trace form on I is 2, and contribution of the normal line is (tr(a^-1))²/tr(a^-2). Consequently traces of three commutator outputs and their pair products fix the square of the common first generator's trace. The same equations must hold under any actual determinant-table reconstruction; if the predeformed boundary keeps these Gram traces fixed, that generator cannot have a genuinely varying trace. Arbitrarily assigning independent output matrices in marker polygons with a common factor would violate these equations in general.

## Status

These are exact restrictions in actual H, not a generic countermodel. They explain why proving fresh relative torus labels for isolated commutator polygons does not yet prove finite satisfiability of arbitrary pinning tables. The missing step is finding simultaneous target matrices satisfying the cross-grid and shared-factor equations while changing the one fixed character witness, or showing these equations cannot all arise from a rational NIU group with the hypotheses. No such proof is obtained here.
