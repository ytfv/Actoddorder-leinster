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
