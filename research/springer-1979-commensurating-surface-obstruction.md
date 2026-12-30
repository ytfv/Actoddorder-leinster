# Commensurating rational cocompact surface extensions

Status: exact obstruction to graph-of-surface extensions and changing-prime constructions where old surface remains commensurated. Does not resolve unrestricted noncommensurating extensions or Springer.

Let Gamma<=SL2(Q) be the genus-two torsion-free cocompact Fuchsian subgroup of research/springer-1979-rational-niu-surface-test.md. Write bar for projectivization. Then bar Gamma has invariant trace field Q (all traces rational) and invariant quaternion algebra M2(Q) (the rational span of any finite-index subgroup is M2(Q) by Zariski density). In particular bar Gamma is not arithmetic: arithmetic Fuchsian groups with that invariant quaternion algebra over Q are commensurable with the modular group, hence nonuniform, whereas bar Gamma is cocompact. This also follows from the arithmetic trace characterization, Takeuchi, A characterization of arithmetic Fuchsian groups (1975), https://www.jstage.jst.go.jp/article/jmath1948/27/4/27_4_600/_article : arithmeticity would force every trace integral, and rational integral traces force boundedness at every finite prime, hence preservation of a global integral lattice, impossible for a closed surface subgroup of a virtually free group.

By the Margulis commensurator dichotomy for Fuchsian lattices, Comm_{PSL2(R)}(bar Gamma) is discrete. (The arithmetic equivalence of a dense commensurator is the standard lattice theorem.)

## 1. Uniform finite-extension bound

Suppose J<=SL2(Q) contains Gamma and commensurates it (each j conjugates Gamma to a commensurable subgroup). Then bar J sits inside that discrete commensurator. Because bar Gamma is a lattice and bar J discrete, [bar J:bar Gamma] is finite. Moreover bar J is cocompact; a finite extension of a cocompact lattice is cocompact.

A finite-order element of PSL2(Q) in the image of SL2(Q) has projective order only 1,2,3. Indeed for any SL2(Q) lift, an appropriate power is +/-I, so eigenvalues are roots of unity and its rational trace is an integer in {-2,-1,0,1,2}. The traces +/-2 correspond to scalars for finite-order matrices, trace 0 to projective order 2, and traces +/-1 to order 3.

For a compact hyperbolic orientable orbifold of genus g with r_2 cone points of order 2 and r_3 of order 3, the area divided by 2pi is 2g-2+r_2/2+2r_3/3, a strictly positive integer multiple of 1/6. Thus area(bar J\H²)>=pi/3, whereas area(bar Gamma\H²)=4pi. It follows that [bar J:bar Gamma]<=12. Since the scalar kernel has order at most two and Gamma injects projectively, [J:Gamma]<=24.

No such extension contains a nontrivial unipotent: the cocompact Fuchsian projection contains no parabolic elements, and any nontrivial trace-two unipotent would project to one.

## 2. Uniform extra compact character on a fixed element

Choose a fixed a in Gamma whose class in H_1(Gamma,Z)=Z^4 is nonzero, for example one of the standard doubled-torus generators. There exists a unitary one-dimensional character chi of Gamma with chi(a) != 1. For EVERY J as above, the induced unitary representation Ind_Gamma^J(chi) has dimension [J:Gamma]<=24. On restriction to Gamma, the identity coset summand is chi; in particular a does not act as identity. Pad by trivial summands to dimension 24, independent of J. Its trace at a differs from 24, since a unitary matrix of dimension 24 has trace 24 only if every eigenvalue equals 1.

Consequently an ascending exhaustion of J-infinity containing Gamma and commensurating it at all stages cannot exhibit Springer-type contraction on this fixed element, even in fixed dimension 24 (compact representations nontrivial on a are excluded for a Springer image by uniqueness of the standard noncompact symmetric-power irreducibles). Indeed the stronger finite-index bound already makes any such ascending chain eventually stationary. The uniform representation formulation makes explicit the obstruction to stagewise commensurating gluing.

## 3. Compact-open stabilizer propagation

Let J>=Gamma be an arbitrary rational extension. Let U be a compact-open subgroup of a product of finitely many nonarchimedean local factors, with Gamma intersect U of finite index in Gamma. This condition holds in particular at primes outside the denominators of Gamma, for any compact-open U therein, because Gamma has compact local closure and the intersection of a compact group with an open subgroup has finite index.

Set A=J intersect U (full preimage under the diagonal local map). A is commensurated in J, because any two compact-open subgroups of the local product are commensurable. If A is real-discrete, then it contains the cocompact Fuchsian lattice Gamma intersect U, necessarily at finite index. Thus A and Gamma are commensurable, and commensuration of A by J implies commensuration of Gamma by J. Section 1 applies. Therefore every real-nondiscrete extension J has a real-nondiscrete stabilizer A for every such U. Its real closure is actually full SL2(R), because it contains a Zariski-dense finite-index subgroup of Gamma, and its nonzero Lie algebra is invariant under that subgroup.

This gives a sharp obstruction to building a noncommensurating real-dense extension by gluing rational surface/free vertex groups along a freshly chosen local tree. A vertex group containing a finite-index copy of Gamma cannot be real-discrete unless the whole group is a finite extension of Gamma. Also, at a new prime where Gamma is bounded, the intersection of Gamma with any finite geodesic-segment stabilizer is finite index in Gamma, never cyclic. Hence fresh-prime tree ping-pong cannot create a cyclic edge directly from a bounded old surface vertex.

## 4. No escape by introducing new denominator primes

Suppose Gamma lies in SL2(Z[1/S0]) for finite S0 and a finitely generated extension J in SL2(Z[1/S1]), S1 superset S0. Then A=J intersect SL2(Z[1/S0]) is the compact-open preimage at the new primes S1 minus S0, and contains Gamma. If J is real nondiscrete, Section 3 forces A real dense. In fact A then has a finitely generated real-dense subgroup: choose sufficiently small noncommuting Zariski-dense pair near identity so that discreteness is impossible by Jorgensen's inequality, and use the Lie-closure argument. Thus a first real-dense extension of the rational cocompact surface cannot rely on genuinely new denominator primes: it already contains a real-dense subgroup over the old localization.

This does not assert that A is finitely generated, or that arbitrary noncommensurating extensions introduce unipotents. The genuinely unresolved case is a real-dense rational extension with already real-dense old-localization stabilizer, possibly after enlarging the finite generating set at the same denominator primes.
