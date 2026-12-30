# Fixed-degree compact extension through genuine shared-conjugator systems

This gives a degree-two trace detector for additional non-free finite-stage presentation classes. It does NOT prove that arbitrary rational NIU stages admit these presentations. The exact distinction between actual relative presentations and arbitrarily selected consequences is essential.

## 1. One shared conjugator, arbitrarily many independent conjugating variables

Let G be any group, and form the relative presentation

    J = <G,y,x_1,...,x_k | x_i y x_i^(-1) = w_i y (1<=i<=k)>,

where w_i are old words in G. The x_i appear only in their indicated relations; no further relators are permitted. Given sigma:G→SU2, identify SU2 with norm-one Hamilton quaternions. Write W_i=sigma(w_i). There is an extension to J if and only if

    dim_R span{W_i-I : 1<=i<=k} <= 3.

Indeed, X_i Y X_i^(-1)=W_i Y is solvable in SU2 iff tr(Y)=tr(W_i Y), since unit quaternions of equal real part are conjugate (including the central cases). These are homogeneous real linear conditions Re((W_i-1)Y)=0 on Y in the four-dimensional quaternion space. The pairing Re(ab) is nondegenerate: for a≠0, take b=conj(a) to obtain the positive norm squared. Thus a nonzero common solution exists iff the indicated rank is at most three. Normalize it by its Euclidean norm to obtain a unit quaternion Y, then choose each X_i independently by conjugacy. If Y central, trace equality forces all W_i=1, and any X_i works.

Consequences:

* For at most three targets, EVERY sigma extends, not merely those near the trivial point.
* For arbitrary many targets contained in a union of two abelian old subgroups, EVERY sigma extends. Each commuting family in SU2 lies in a common one-dimensional circle (unless central, which is even simpler). Its unit quaternion imaginary parts lie in a single real line. All W_i-1 therefore lie in the span of 1 and at most two imaginary vectors, dimension at most three.
* A natural rational trace solution is NOT sufficient for extension of an arbitrary compact rep if the span reaches four.

This is not just a collection of separate commutator polygons: all relations share y, and the extension solves their exact compatibility condition.

## 2. Variable powers of the shared conjugator

More generally allow

    x_i y^(m_i) x_i^(-1) = w_i y^(m_i),

where all m_i are nonzero integers with the same 2-adic valuation v, and the x_i remain private. Under either condition (k<=3 or the union-of-two-abelian-subgroups condition), every sigma:G→SU2 extends.

Proof. Write W_i=a_i+v_i (real scalar and imaginary vector), and Y=cos(theta)+u sin(theta) with |u|=1 imaginary. Trace equality is equivalent to

    v_i·u sin(m_i theta) = (a_i−1) cos(m_i theta).

Set theta_0=pi/2^(v+1). Every cos(m_i theta_0)=0, every sin nonzero. If span{v_i} has dimension <=2, choose u unit orthogonal to the span; this solves every equation at theta_0. This covers the two-abelian-subgroups case, all central targets, and all dependent triples.

Otherwise k<=3 gives exactly three independent v_i. On the open interval containing theta_0 bounded by the adjacent poles of any cot(m_i theta), the linear system

    v_i·u(theta)=(a_i−1) cot(m_i theta)

has a unique continuous real vector solution. It vanishes at theta_0. At an endpoint, at least one cot term diverges, and its coefficient a_i−1 is nonzero because v_i≠0. Hence the norm of u(theta) tends to infinity there. By the intermediate value theorem the norm is one at some theta in the interval. This Y solves all trace constraints. Choose the X_i by SU2 conjugacy exactly as before. Negative exponents cause no issue.

The common-valuation assumption really matters in this argument: if two old targets equal -I, then both cos(m_i theta) must vanish, which can fail for exponents of different 2-adic valuations.

## 3. Cyclic networks, not requiring sequential independence of shared y-variables

Now take r shared variables y_1,...,y_r. For each j, introduce k_j private variables x_ji with relations

    x_ji y_j^(m_ji) x_ji^(-1)
         = w_ji(G, y_1,...,y_r) y_j^(m_ji),

where all m_ji are odd integers and no x variable occurs in any target word. The target words can involve all y's, including their own y_j, with arbitrary cycles of dependence. Suppose that for each w_ji the exponent sum of every shared y_l is even, and k_j<=3 for all j. Then EVERY old SU2 representation extends.

Fix sigma on G and evaluate W_ji(Y) continuously on (S^3)^r. For each relation define the real scalar

    f_ji(Y)=Re((W_ji(Y)-1) Y_j^(m_ji)).

Under an independent sign substitution Y_l→−Y_l, W_ji remains unchanged (the scalar -I is central, and the exponent sum is even); f_ji changes sign iff l=j because m_ji is odd. Let B=(RP^3)^r be the quotient by these independent signs, and L_j the pullback of the tautological real line bundle from its jth factor. The collection f_ji defines a continuous section of the real vector bundle

    E = direct_sum_j L_j^(⊕k_j).

Its top mod-two Stiefel–Whitney class is prod_j a_j^(k_j), where a_j=w_1(L_j); this is nonzero in

    H*(B;F2)=F2[a_1,...,a_r]/(a_1^4,...,a_r^4)

because every k_j<=3. (The empty equation case is immediate.) A real vector bundle of positive rank with a nowhere-zero section splits off a trivial line via a continuous metric, whence its top Stiefel–Whitney class would vanish by the Whitney product formula. Therefore the section has a zero. Lift it to a tuple Y, satisfying every trace constraint simultaneously, then choose all private X_ji independently by SU2 conjugacy. This proves an exact extension, even for cyclic reuse of shared variables.

## 4. General parity network on trace-zero quaternions

In the same setup we can drop the even-exponent assumption at the expense of a more specific cohomological criterion. Choose Y_j pure imaginary unit quaternions, the sphere S^2, so odd m_ji gives Y_j^(m_ji)=±Y_j and Re(Y_j^(m_ji))=0. Thus the scalar constraints are

    f_ji(Y)=Re(W_ji(Y) Y_j^(m_ji))=0.

Let e_ji,l be the exponent sum of y_l in w_ji modulo 2. Under sign flip l, this scalar transforms by (-1)^(e_ji,l + delta_jl), the parity of the target word plus that of the right-hand power. Over B=(RP^2)^r the corresponding real line bundle is tensor_l L_l^(e_ji,l + delta_jl) (exponents mod 2). Its first SW class is the linear form L_ji=sum_l (e_ji,l+delta_jl) a_l. The direct sum of these real lines has nonzero top SW class whenever

    product_{j,i} L_ji != 0 in F2[a_1,...,a_r]/(a_1^3,...,a_r^3).

Under precisely this sufficient combinatorial condition, the same nowhere-zero-section argument supplies simultaneous trace equalities and hence independent SU2 conjugators extending every old rep. No claim of necessity of this cohomological condition.

For example with r=2, two equations for y1 with targets of even parity in y1 and y2 and one equation for y2 with even parity give a_1² a_2 nonzero, while allowing arbitrary even-exponent circular dependence in the targets. More generally the polynomial is an explicit test on the parity incidence matrix, not a bound on total word length.

## 5. Mixing with full-rank relative word equation blocks

There is a second, independent extension operation. Attach q variables and k equations R_i=1 with actual words in old and new variables. If the k×q exponent-sum matrix on new variables has full row rank k over Q, every old SU2 rep extends. Choose k pivot variables with nonzero determinant exponent-sum submatrix M, fix the others at 1, and evaluate the word map SU2^k→SU2^k with the old matrices fixed. The map on H^3 of each output factor has coefficients precisely its exponent-sum row (multiplication pulls back the generator of H^3(S^3;Z) to the sum of the factor generators, inversion negates, constants are translations homotopic to identity). Therefore the topological degree is det M ≠0. A nonzero degree continuous map between connected closed oriented manifolds of equal dimension is surjective, so the tuple of identities has a preimage. This is global, not merely an implicit-function theorem near the trivial rep.

One can iterate any sequence of the extension operations above; the old group for a later block can include all previously constructed variables. Full-rank blocks alone cannot kill an old abelianization class (linear equations over Q always solve the new coordinates), but the shared-commutator blocks CAN, while still preserving every old compact representation. For a free group with basis a,b, the two shared relations [x_1,y]=a and [x_2,y]=b kill both old abelian generators and extend every old compact representation. This is an abstract example; no claim that this presentation has an actual rational NIU embedding.

## 6. Consequence for the actual tower and exact remaining gap

Fix a finitely generated free core F≤H, choose h∈F with tr_nat(h)>2. There exists sigma:F→SU2 with sigma(h)≠I: the word map in free generators is not identically I on SL2(C)^rank by the faithful natural tuple, and SU2 is Zariski dense in SL2(C) (its real Lie algebra su2 complexifies to sl2), so it cannot vanish on every compact tuple. Its detecting trace lies in [-2,2), outside both possible degree-two character traces 2 and tr_nat(h).

If arbitrarily late **actual** finitely generated stages containing F have relative presentations built from the extension blocks above (or merely admit such a presentation whose relations imply ALL their actual relations), the detector extends throughout those stages with the same fixed dimension 2 and witness h. Algebraic compactness then gives a nonstandard trace rep of H in degree two, contradicting Springer uniqueness. This accommodates shared conjugators with genuine cyclic dependencies as well as many variable power and full-rank equation systems; independence of every commutator polygon is not necessary.

The missing theorem is existence of such a presentation structure for cofinal NIU stages, or an alternate fixed-degree detector. Extra genuine relators involving private variables invalidate the construction unless already consequences. In particular none of the cohomological arguments permits deleting relators or redefining shared group elements, and no implication from rational NIU plus all-place density to this block structure has been shown. No proof of the full tower obstruction or unipotent membership is claimed.
