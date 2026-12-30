# Explicit rational NIU extension excluding mixed torsion character components

This is a partial finite-stage construction, **not** a counterexample or a proof of Springer/Kourovka 19.79. In particular both groups below are virtually free and have finite quotients.

## Matrices and the finite-stage embedding

Set
```
A = [[0, -1], [1, -1]]
C = [[8/7, 0], [15/112, 7/8]]
A_j = C^j A C^(-j).
K = <A,C>
F = <A_0,A_1,A_2>.
```
All matrices are in SL₂(Q). We have A³=I and A≠I. The eigenlines of C in the coordinate z=x/y are 0 and 2, the respective eigenvalues being 7/8 and 8/7.

### Certified NIU

At p=7, let o be the standard vertex of the Bruhat–Tits tree of SL₂(Q₇). A fixes o, and its action on the directions at o is z↦-1/(z-1) modulo 7. In particular A cycles the two disjoint triples {0,1,∞} and {2,6,4}. C has a translation axis through o (its eigenbasis has determinant a 7-adic unit and integral entries), with directions 0 and 2. The translation length of C is 2.

For each nonzero k, the path from o to C^k o has length 2|k|, and its outgoing direction is one of {0,2}; the reverse direction at C^k o, pulled back by C^(-k), is the other. For every i≠0 modulo 3, A^i maps both directions outside {0,2}.

Take a cyclically reduced alternating word W=C^(k₁) A^(i₁) ... C^(kᵣ) A^(iᵣ), where each k_j≠0 and i_j≠0 modulo 3. Concatenate the translates of the paths o→C^(k_j)o specified by successive prefixes, repeating the word in both directions. At every junction the pulled-back incoming direction is one of {0,2} and the pulled-back outgoing direction is one of A^(i_j){0,2}; these are disjoint. Thus no backtracking occurs; the resulting bi-infinite path in the tree is geodesic. W acts by a nonzero translation of length 2Σ|k_j|. Powers of C alone are likewise hyperbolic. Consequently every nontrivial cyclically reduced word in C₃*Z either maps to a nonidentity torsion power of A or a hyperbolic element, proving K≅C₃*Z.

A rational trace-two element acts elliptically on the p-adic tree: if not I it is conjugate over Q₇ to [[1,u],[0,1]], which fixes a lattice after rescaling. The only elliptic elements of K are conjugates of powers of A, none of whose nonidentity powers has trace two. Therefore K and F are NIU.

The kernel of K→Z with A↦0 and C↦1 is the free product of the cyclic groups <A_j>, j∈Z, by the standard normal form for C₃*Z. Hence F≅C₃*C₃*C₃.

### Both stages are real dense

A multiplication gives
```
tr(A_0 A_1) = -1 - 3*(15/112)^2 = -13219/12544.
```
This lies strictly between -2 and -1, so A₀A₁ is real elliptic of infinite order (finite-order rational determinant-one traces are rational algebraic integers in [-2,2], hence integral). Its powers are dense in its real circle subgroup. A₀ cannot normalize that circle: the normalizer in SL₂(R) of a rotation circle is the circle itself, and if A₀ belonged to it, then A₁=A₀^(-1)(A₀A₁) would also belong, contradicting the free product normal form. The closure contains two distinct rotation circles, which generate SL₂(R): their Lie algebras cannot lie in any common proper subalgebra, since proper real subalgebras containing an elliptic generator are one-dimensional. Thus F and K are real dense.

### A genuinely excluded representation component

In any complex two-dimensional representation of F into SL₂(C), each A_j satisfies X³=I, so its trace is 2 (identity) or -1. These discrete trace choices label clopen algebraic subsets of the representation/character varieties.

The subset with tr A₀=2, tr A₁=tr A₂=-1 contains irreducible representations: let A₀↦I, A₁↦diag(ζ,ζ⁻¹) for a primitive cube root ζ, and let A₂ be conjugate to that diagonal matrix with neither eigenline equal to a coordinate line. There is no common invariant line. For example conjugate by [[1,1],[1,2]], whose columns are both noncoordinate.

None of these representations extends to K, since all A_j are conjugate in K, and any representation of K must assign them equal traces. Thus an actual rational, real-dense NIU inclusion F≤K excludes whole nonstandard character components, including components with irreducible points. This exclusion works in any dimension for components distinguished by unequal conjugacy-invariant functions of the A_j.

The method does NOT eliminate the component where all three torsion generators have the same trace, nor the infinitely many exotic representations of K. Both F and K have finite quotients, and there is no claim that we can iterate the construction to the Springer group.

## No-go for iterating single-place-discrete torsion stages

Let Γ≤SL₂(Q) be discrete in SL₂(Q_p), for any finite p. Its Bruhat–Tits tree stabilizers are finite (intersection of a discrete subgroup with compact stabilizers); in SL₂(R) every finite subgroup is cyclic, since averaging a positive definite form conjugates it into SO₂ using positive determinant.

Each finite stabilizer B has a canonical homomorphism rot_B:B→R/Z sending a matrix to its oriented real rotation angle divided by 2π. This is independent of the orientation-preserving conjugation to SO₂: when an element is not ±I its angle is uniquely determined by conjugacy in SL₂(R), and the central cases have unique angles. The maps agree on subgroup inclusions and on conjugates by elements of Γ.

The quotient graph-of-groups presentation for Γ now assembles the vertex homomorphisms into Γ→R/Z: edge-relation compatibility follows from conjugation invariance, and all stable letters may be sent to zero. Every nonidentity torsion element fixes a vertex and has nonzero oriented rotation number there. Therefore every nonidentity torsion element of Γ survives in Γ_ab.

The same argument applies to any rational subgroup acting without inversions on a tree with finite vertex stabilizers, in particular finitely generated virtually free rational groups.

Consequently, a perfect rational H containing nonidentity torsion cannot be an increasing union of finite stages each discrete in *some* finite local place, even with a varying place at each stage. Indeed, a finite product of commutators expressing a fixed torsion element would already lie in one stage, contradicting that stage's rotation character.

This explains a limitation of the explicit finite-stage extension above: certifying NIU at a single reserved prime is compatible with removing mixed torsion components, but cannot yield a perfect group by increasing unions of such stages. One must leave that class, or avoid all nonidentity torsion, and still solve the remaining character-pinning problem.
