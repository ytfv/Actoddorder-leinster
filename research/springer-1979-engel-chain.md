# Engel-adjacent commutator chains with arbitrary inner powers

A genuinely different family from the powered direct chains in research/springer-1979-infinite-commutator-chain.md. This result does not solve Springer 19.79.

**Theorem.** Let A_i∈SL₂(Q), i=0,1,2,..., satisfy

A_i=[[A_{i+1},A_{i+2}]^{m_i}, A_{i+1}],

where m_i are arbitrary integers. Then every A_i=I. The conclusion allows independent inversions/swaps of the inputs in either commutator, arbitrary inversion of the output, and conjugation of the inner or outer commutator by arbitrary powers of the adjacent A_{i+1}. Consequently functional-graph presentations with this same local Engel pattern have trivial rational SL₂ images.

In particular, for m_i=1 the output may be viewed as a product of one commutator with an adjacent conjugate of its inverse, rather than a single commutator of the next two generators.

## Exact trace equations

Write x_i=tr A_i, y_i=x_i−2, D_i for the inner commutator, d_i=tr D_i and r_i=d_i−2. Put f_m(t) for the integer polynomial defined by D^m=f_m(tr D)D−f_{m−1}(tr D)I, where f_0=0, f_1=1, f_{m+1}=t f_m−f_{m−1}, f_{−m}=−f_m. For m>0 it is monic of degree m−1. Define u_i=r_i f_{m_i}(d_i)².

Because A_i is an outer commutator whose one input is A_{i+1} (up to inversion), the adjacent product trace is either x_{i+1} or x_{i+1}(x_i−1). This is the usual trace identity tr([X,Y]Y)=tr Y, tr([X,Y]X)=tr X(tr([X,Y])−1), with inversions interchanging options via Cayley–Hamilton. Conjugation by the adjacent factor does not change its product trace. The Fricke commutator trace expression (invariant under replacing product trace z by xy−z and swapping inputs) now gives

r_i=y_{i+1}(y_{i+1}−y_{i+2}²−4y_{i+2}).                                   (1)

For the inner D_i and adjacent B=A_{i+1}, the product trace tr(D_i B) is either b or b(d_i−1), b=x_{i+1}. Thus Fricke yields

tr([D_i,B])−2=(d_i−2)(d_i+2−b²).

Taking a power of the first input scales the trace-minus-two by f_m(d_i)²: this follows from tr([X,Y])−2=−det(XY−YX) and Cayley–Hamilton. Hence the outer commutator gives y_i=u_i(d_i+2−b²). Substitute (1):

d_i+2−b²=r_i−y_{i+1}²−4y_{i+1}=−y_{i+1}x_{i+2}².

The exact second recurrence is therefore

y_i=−u_i y_{i+1}x_{i+2}².                                                    (2)

These equations do not depend on the sign/swap/local-conjugation options.

The groups K_i=⟨A_i,A_{i+1}⟩ are ascending, since A_i is a word in A_{i+1},A_{i+2}; their union K is perfect, because all generators are conjugates of commutators or inverses of them. If some m_i=0 then A_i=I and the original equations propagate identity backwards. If such indices occur infinitely, all A_i are I; otherwise discard a finite prefix, leaving the ascending union K unchanged, so all m_i≠0.

If y_i vanishes infinitely, (2) propagates each zero backwards and all y_i vanish. Then adjacent traces and product traces are 2, so each pair-generated K_i is reducible, hence solvable of derived length at most two. The ascending union K is solvable and perfect, hence trivial. Similarly infinitely many zeros of x_i force infinitely many y-zeros by (2); zeros of u_i force a y-zero directly. In the remaining case discard a finite prefix to assume y_i,x_i,u_i are all nonzero.

## 3-adic descent

Work at p=3, v=v_3. In particular v(2)=v(4)=0. Put E_i=|m_i|≥1. If v(r_i)=−k<0, monicity of f_m gives

v(u_i)=−(2E_i−1)k.                                                          (3)

If r_i is integral, u_i is integral as well. For nonintegral y_i, x_i has the same negative valuation.

**Lemma 1 (a negative following an integral).** Suppose v(y_{i−1})≥0 and v(y_i)=−a<0.

If y_{i+1} is integral, (1) at i−1 gives v(r_{i−1})=−2a. By (2),(3) at i−1,

0≤v(y_{i−1})=−2(2E_{i−1}−1)a−a+2v(x_{i+1}).

Thus v(x_{i+1})>0, so v(y_{i+1})=0 because 2 is a 3-adic unit. Since y_i is nonintegral, y_{i+2} must be nonintegral (otherwise r_i,u_i,y_{i+1},x_{i+2} are all integral in (2)). Let v(y_{i+2})=−c<0. Then (1) at i gives v(r_i)=−2c, and (2),(3) give a=4E_i c. Thus i+2 is another negative following an integral, of strictly smaller positive depth c=a/(4E_i).

If instead v(y_{i+1})=−b<0, (2) at i−1 implies v(u_{i−1})=v(y_{i−1})+a+2b>0. In particular r_{i−1} must be integral by (3). Equation (1) at i−1 then requires cancellation of y_i against y_{i+1}² (its square dominates its linear term), forcing a=2b.

**Lemma 2 (three consecutive negatives).** Suppose v(y_j)=−a, v(y_{j+1})=−b, v(y_{j+2})=−c, all negative. If b≠2c, then v(r_j)=−b−max(b,2c) by (1). Equations (2),(3) yield

a=(2E_j−1)(b+max(b,2c))+b+2c≥3b+2c>2b.

Consequently whenever a≤2b, cancellation is necessary and b=2c. Applying this repeatedly implies that after a pair of consecutive negative depths a≤2b, a continued consecutive negative run must halve at every next step; it cannot be infinite.

**Lemma 3 (end of such a run).** Suppose consecutive negatives at j−1,j have depths 2b,b and y_{j+1} is integral. Then v(r_{j−1})=−2b by (1), and (2),(3) at j−1 imply

−2b=−2(2E_{j−1}−1)b−b+2v(x_{j+1}),

so 2v(x_{j+1})=(4E_{j−1}−3)b>0. Again v(y_{j+1})=0. As in Lemma 1, y_{j+2} must be negative, with depth b/(4E_j). It follows an integral and is strictly smaller than b.

Now a negative following an integral is impossible. By Lemma 1 it either leads directly to a smaller negative following an integral, or to a negative pair with ratio two. In the latter case Lemma 2 forces halving until an integral appears (in finitely many steps since depths are positive integers), and Lemma 3 then supplies a smaller negative following an integral. Iterating either case gives impossible strict descent of positive integers.

The negative valuations must therefore form an initial consecutive run, possibly infinite. An infinite negative run is impossible: if no consecutive pair has a≤2b, the depths strictly decrease forever; otherwise Lemma 2 forces indefinite halving from that pair onward. Therefore every sufficiently late y_i is 3-integral.

## Bounded perfectness finishes

All sufficiently late x_i and adjacent product traces are 3-integral. The two-generator Fricke trace ring gives integral traces of K_i for all these late i; their ascending union is K. If K is absolutely reducible, it is solvable, hence trivial by perfectness. Otherwise four K matrices form a Q-basis of M₂(Q), and the inverse trace Gram matrix applied to Z₃⁴ bounds every K matrix over Q₃. K preserves a Z₃-lattice, and is conjugate into SL₂(Z₃). Its congruence quotients are solvable, since SL₂(F₃) is solvable (central quotient A₄) and successive congruence kernels are finite 3-groups. Perfectness forces trivial image in each, hence K=1. ∎

Functional-graph version: take any self-map f of any index set, and replace i+1,i+2 in the Engel pattern by f(i),f²(i). Applying the theorem to every forward ray (with repetitions permitted) proves all generators trivial.

The theorem requires the precise repeated adjacent factor in the outer Engel commutator. It does not establish that any element of a general perfect rational subgroup admits such a chain, nor does it handle arbitrary products of unrelated commutators. That is still missing in the Springer problem.


## Arbitrary outer powers as well

The theorem also holds for

A_i=[[A_{i+1},A_{i+2}]^{m_i}, A_{i+1}]^{k_i}

with arbitrary integers m_i,k_i, and the same independent sign, swap and adjacent-conjugation options. The first proof is the k_i=±1 case.

Let C_i be the outer commutator prior to taking its k_i-th power, and now write d_i=tr C_i, y_i=d_i−2, x_i=tr A_i, u_i=y_i f_{k_i}(d_i)². For the inner commutator D_i write r_i=tr D_i−2 and w_i=r_i f_{m_i}(r_i+2)². Then x_i²−4=(d_i+2)u_i. The powered adjacency trace calculation from research/springer-1979-infinite-commutator-chain.md gives tr(A_i A_{i+1}) either x_{i+1}t_i or x_{i+1}(x_i−t_i), where t_i=f_{k_i+1}(d_i)−f_{k_i}(d_i) and t_i²−x_i t_i+1=−u_i. Thus Fricke applied to the inner commutator yields

r_i=u_{i+1}(d_{i+1}+2−x_{i+2}²).                                            (4)

The trace of the outer commutator minus two is w_i(r_i+4−x_{i+1}²), by the same determinant-of-commutator and Fricke calculation as above. Substituting (4) and x_{i+1}²−4=(d_{i+1}+2)u_{i+1} yields

y_i=−w_i u_{i+1}x_{i+2}².                                                    (5)

These are the exact powered Engel analogues. K_i remains ascending with perfect union. If zero m_i or k_i occur infinitely, identities propagate backwards. Otherwise discard a finite prefix containing all zero exponents. Likewise infinitely many zeros among y_i,u_i,w_i,x_i propagate y-zeros backwards by (5). If every y_i=0, each x_i=2 and adjacent product trace=2 (since t_i=1), hence the adjacent pairs are reducible. Thus K solvable perfect and trivial. Otherwise discard a finite prefix so all these quantities are nonzero.

At p=3 put v=v_3, M_i=|m_i|≥1, L_i=|k_i|≥1. The monic Chebyshev polynomials give the valuation rules:

If v(y_i)=−a<0, then v(x_i)=−L_i a and v(u_i)=−(2L_i−1)a.
If v(r_i)=−c<0, then v(w_i)=−(2M_i−1)c.
For integral y_i, x_i and u_i are integral; for integral r_i, w_i is integral.
If y_i is integral and v(x_i)>0 then v(u_i)=0: indeed x_i²−4 is a 3-adic unit, and (d_i+2)u_i=x_i²−4 is a product of two integral quantities.

**Powered Lemma 1.** Suppose v(y_{i−1})≥0 and v(y_i)=−a<0. If y_{i+1} integral, (4) at i−1 gives v(r_{i−1})=−2L_i a. Then (5) gives

0≤v(y_{i−1})=−2(2M_{i−1}−1)L_i a−(2L_i−1)a+2v(x_{i+1}).

So v(x_{i+1})>0 and hence u_{i+1} is a unit. If y_{i+2} integral, (4),(5) contradict nonintegrality of y_i. Thus v(y_{i+2})=−c<0, v(r_i)=−2L_{i+2}c, and (5) gives a=4M_i L_{i+2}c. We have another negative following an integral, of strictly smaller depth c=a/(4M_i L_{i+2}).

If y_{i+1} negative of depth b, (5) at i−1 instead forces v(w_{i−1})>0 and hence r_{i−1} integral. Equation (4) at i−1 requires cancellation of d_i+2 against x_{i+1}², forcing a=2L_{i+1}b.

**Powered Lemma 2.** For three consecutive negative depths a,b,c at j,j+1,j+2, if b≠2L_{j+2}c then

v(r_j)=−(2L_{j+1}−1)b−max(b,2L_{j+2}c).

By (5),

a=(2M_j−1)[(2L_{j+1}−1)b+max(b,2L_{j+2}c)]
 +(2L_{j+1}−1)b+2L_{j+2}c
 ≥(4L_{j+1}−1)b+2L_{j+2}c>2L_{j+1}b.

Hence whenever a≤2L_{j+1}b, a next negative forces cancellation b=2L_{j+2}c, which is a new pair of the same type with at least halving. The continued run must terminate.

**Powered Lemma 3.** Suppose negative depths 2L_j b,b at j−1,j are followed by integral y_{j+1}. Then (4) gives v(r_{j−1})=−2L_j b. From (5),

2v(x_{j+1})=2L_j(2M_{j−1}−2)b+(2L_j−1)b>0.

Thus u_{j+1} is a unit; as before y_{j+2} must be negative with depth b/(4M_j L_{j+2}), strictly smaller and following an integral.

The three powered lemmas prove that no negative can follow an integral: in either case one obtains a smaller such negative, directly or through a terminating halving run. They also exclude an all-negative infinite ray: if no consecutive pair has a≤2L b, depths strictly decrease; otherwise Powered Lemma 2 gives indefinite halving. Therefore all sufficiently late y_i are 3-integral. The same then holds for x_i and t_i and both adjacent product trace options. Apply the ascending union, trace Gram pairing, invariant lattice and prosolvable SL₂(Z₃) argument above to conclude K=1.

This covers arbitrary independent nonzero inner and outer powers and all prior signing/swap/local conjugation variants, on every forward ray of an arbitrary functional graph. It still does not permit arbitrary products of distinct commutators, nor arbitrary powers on the repeated adjacent factor itself.


## Arbitrarily many Engel iterations, with varying powers

There is no upper bound needed on the inner Engel depth. For each i, choose any positive integer ℓ_i and integers k_i,m_{i,0},...,m_{i,ℓ_i−1}. Define B=A_{i+1}, C=A_{i+2} and

C_{i,0}=[B,C],    C_{i,j+1}=[C_{i,j}^{m_{i,j}},B]  (0≤j<ℓ_i),
A_i=C_{i,ℓ_i}^{k_i}.

Then every A_i=I. The same independent sign/swap/adjacent-power-conjugation options remain available at every commutator.

Write s_{i,j}=tr C_{i,j}−2. As in the powered proof, y_i=s_{i,ℓ_i}, x_i=tr A_i, u_i=y_i f_{k_i}(y_i+2)², and powered adjacency gives

s_{i,0}=u_{i+1}(y_{i+1}+4−x_{i+2}²).

The first iteration has the special exact cancellation

s_{i,1}=−s_{i,0} f_{m_{i,0}}(s_{i,0}+2)² u_{i+1}x_{i+2}².                    (6)

All later iterations satisfy the scalar recurrence

s_{i,j+1}=s_{i,j} f_{m_{i,j}}(s_{i,j}+2)²(s_{i,j}+4−x_{i+1}²).                 (7)

Indeed each inner commutator has adjacent product trace one of x_{i+1} and x_{i+1}(tr C_{i,j}−1), and the determinant scaling for its power gives (7). Formula (6) is (7) at j=0 after subtracting x_{i+1}²−4=(y_{i+1}+4)u_{i+1}.

The ascending union K remains perfect. Any zero power among the defining integers at index i yields A_i=I, and identity propagates backwards. Infinitely many such indices imply all identity. Infinitely many y_i-zeros likewise propagate backwards by (6),(7), giving adjacent pair traces all 2 and solvable perfect K. Infinitely many x_i-zeros imply infinitely many y-zeros two indices earlier by (6). After discarding a finite prefix, assume all defining powers, y_i, x_i and u_i nonzero. Put L_i=|k_i|≥1. If some intermediate s_{i,j}=0 for j≥1, its subsequent traces-minus-two stay zero, so y_i=0, already excluded in the remaining case.

### Local threshold at p=3

For fixed i write b=x_{i+1}. If b is integral and an intermediate s_{i,j} is negative in valuation, of depth d>0, (7) gives next depth 2|m_{i,j}|d (the term s_{i,j} dominates the parenthesized factor). Thus nonintegrality persists and depths at least double.

If b is nonintegral of depth B=−v(b)>0 and s_{i,j} has depth d>2B, again the next depth is 2|m_{i,j}|d>2B. If 0<d<2B, the b² term dominates and next depth is (2|m_{i,j}|−1)d+2B>2B. In particular a depth greater than 2B at the first iteration can never lead to final y_i integral or of depth at most 2B. This simple threshold replaces the use of an exact final trace equation in the shorter Engel proof.

Recall v(y_i)=−a<0 gives v(x_i)=−L_i a, v(u_i)=−(2L_i−1)a. If y_i integral all these quantities are integral; if additionally v(x_i)>0, then u_i is a unit by x_i²−4=(y_i+4)u_i and p=3.

### Negative after integral

Suppose v(y_{i−1})≥0 and v(y_i)=−a<0.

If y_{i+1} integral, s_{i−1,0} has depth 2L_i a. If v(x_{i+1})=0 then (6) at i−1 gives first-iteration depth

(2|m_{i−1,0}|−1)2L_i a+(2L_i−1)a ≥(4L_i−1)a>2L_i a.

But the adjacent B at index i−1 has depth L_i a, and the final y_{i−1} is integral, contradicting the threshold. Thus v(x_{i+1})>0 and u_{i+1} is a unit. If y_{i+2} integral, all the terms at index i in (6),(7) are integral, contradiction. Hence v(y_{i+2})=−c<0. The first iteration at i has depth 4|m_{i,0}|L_{i+2}c by (6); the adjacent x_{i+1} is integral, so this depth grows under every later iteration. Consequently c≤a/(4|m_{i,0}|L_{i+2})<a, a smaller negative following an integral.

If instead v(y_{i+1})=−b<0, suppose a≠2L_{i+1}b. Then no cancellation in s_{i−1,0}, whose depth is (2L_i−1)a+max(a,2L_{i+1}b). Formula (6) gives first-iteration depth at least

(4L_i−1)a+2L_{i+1}b>2L_i a.

The final y_{i−1} integral is again impossible. Thus a=2L_{i+1}b is necessary.

### Continued negative run and its end

Suppose three consecutive negatives at j,j+1,j+2 have depths a,b,c with a≤2L_{j+1}b. If b≠2L_{j+2}c, the first iteration at j has depth at least (4L_{j+1}−1)b+2L_{j+2}c>2L_{j+1}b, by the same calculation. Threshold implies final depth a>2L_{j+1}b, contradiction. Thus b=2L_{j+2}c, and repeated negatives must at least halve while the preceding ratio condition holds.

When depths 2L_j b,b at j−1,j are followed by integral y_{j+1}, if v(x_{j+1})=0 then first-iteration depth at j−1 is at least (4L_j−1)b>2L_j b, impossible for the final depth 2L_j b. Hence v(x_{j+1})>0 and u_{j+1} unit. Then y_{j+2} negative of depth c as in the preceding integral-next case, with c≤b/(4|m_{j,0}|L_{j+2})<b.

These are exactly the descent conditions needed above: any negative following an integral leads to a strictly smaller such negative, directly or after a terminating halving run. An infinite all-negative run is impossible, since if every consecutive pair has a>2L b then depths decrease, and otherwise the ratio condition forces indefinite halving. Therefore y_i and hence x_i and the adjacent product traces are 3-integral on a tail.

The ascending union, integral trace Gram argument, invariant lattice and prosolvable SL₂(Z₃) conclusion apply as before. Arbitrary depth, independent powers, signs and reversals throughout each local iteration, and arbitrary functional graphs are covered. The condition that at least one repeated-adjacent iteration occurs at every index (ℓ_i≥1) is used in the threshold proof; an arbitrary mixture with zero-iteration direct-powered indices is not claimed here.
