# Exact finite-field type-II theta lift and its role in the Leinster problem

## Status

This is an exact representation-theoretic construction of the polynomial
\[
\Phi_m(Q)=\sum_{j=0}^m {m\brack j}_Q Q^j.
\]
It is a genuine advance over a heuristic local-density analogy. It does **not**
by itself prove the odd-order Leinster infinitude statement, and it does not
yet identify the other terms in the proposed normal-subgroup sum.

## 1. Set-up

Let \(F=\mathbb F_Q\), let \(V,W\) be finite-dimensional \(F\)-vector spaces
with \(\dim V=m\), \(\dim W=r\geq m+1\), and fix \(e\in W\setminus\{0\}\).
Put
\[
G_W=\mathrm{GL}(W),\qquad
P=\{h\in G_W:h(e)=e\}.
\]
Let
\[
\mathcal X=\operatorname{Hom}_F(W,V),\qquad
\Omega=\mathbb C[\mathcal X].
\]
Use the natural linear-action model
\[
((g,h)\cdot f)(X)=f(g^{-1}Xh)
\]
for \((g,h)\in\mathrm{GL}(V)\times G_W\). This is the matrix-space model
often used for the type-II oscillator/Weil representation. Be precise about
the convention: in some normalisations the Weil action has determinant
characters; the natural linear-action version is the one used here. The
dimension calculation below concerns this explicitly specified action.

Take \(\pi=\operatorname{Ind}_{P}^{G_W}\mathbf 1\). Finite-group Frobenius
reciprocity gives
\[
\operatorname{Hom}_{G_W}(\pi,\Omega)\simeq\Omega^P.
\]
Since \(\Omega\) is the permutation module on \(\mathcal X\), its \(P\)-fixed
subspace has one basis vector for each \(P\)-orbit. Thus its dimension is
the number of orbits. This is the dimension of the aggregate big theta lift
of the (usually reducible) induced representation \(\pi\), not necessarily
the dimension of the lift of any one irreducible constituent.

## 2. Orbit classification

For \(X:W\to V\), set
\[
U_X=\operatorname{im}X,\qquad v_X=X(e).
\]
If \(h\in P\), then \(\operatorname{im}(Xh)=\operatorname{im}X\) and
\((Xh)(e)=X(e)\). Hence \((U_X,v_X)\), with \(v_X\in U_X\), is constant on
orbits.

Conversely, suppose \(X,Y:W\to V\) are surjective onto the same subspace
\(U\), and \(X(e)=Y(e)\). There is an isomorphism \(h:W\to W\) with
\(h(e)=e\) and \(Xh=Y\). One way to see this is to pass to the quotient
maps when \(v=X(e)\ne0\): the induced isomorphism
\(W/\ker Y\to W/\ker X\) sends the class of \(e\) to itself and lifts to
an isomorphism fixing \(e\). When \(v=0\), both kernels contain \(e\);
choose an isomorphism of kernels fixing \(e\), then extend compatibly to
complements. Thus the pair \((U_X,v_X)\) classifies the orbit.

Every pair \((U,v)\), \(U\leq V\), \(v\in U\), occurs: choose a complement
to \(Fe\) in \(W\), map \(e\) to \(v\), and choose the restriction on the
complement to be surjective onto \(U\). This is possible because
\(r-1\geq m\geq\dim U\).

Therefore
\[
P\backslash\mathcal X\ \longleftrightarrow\
\{(U,v):U\leq V,\ v\in U\}.
\]

## 3. Exact count

There are \({m\brack j}_Q\) subspaces \(U\leq V\) of dimension \(j\), and
each has \(Q^j\) vectors. Hence
\[
\dim\operatorname{Hom}_{G_W}(\pi,\Omega)
=|P\backslash\mathcal X|
=\sum_{j=0}^m {m\brack j}_Q Q^j
=\Phi_m(Q).
\]

This proves the polynomial exactly, with no asymptotic or local-density
approximation.

## 4. Scope and caveats

1. The symbol \(Q\) denotes the finite-field cardinality; it must not be
   confused with a prime parameter elsewhere in the group construction.
2. The action convention matters. If a determinant-character twist is used
   instead of the natural linear action, the \(P\)-fixed-space calculation
   must be redone; it cannot simply be copied.
3. The induced representation is reducible in general. The dimension is
   the sum of the dimensions of the multiplicity spaces of its irreducible
   constituents, counted with their induced multiplicities.
4. The construction produces \(\Phi_m(Q)\). It does not automatically
   produce \(\sigma(n)/n\), a prime-power Euler factor, or a Leinster group.
   An explicit identity connecting the \(\Phi_m(Q)\) factors to every term
   of the relevant normal-subgroup-sum equation is still required.
5. The orbit argument works for \(r\ge m+1\); the convenient choice
   \(r=m+1\) is the smallest allowed dimension.

## 5. How this enters the infinitude proof

For the proposed two-factor construction, the first contribution
\(\Phi_y(Q_1)\Phi_x(Q_2)\) can be realised as the dimension of a tensor
product of the two corresponding aggregate theta lifts. The remaining
contributions in the proposed equation (1) need separate constructions or
an independent representation-theoretic explanation.

The proof programme is now:

- derive the complete normal-subgroup sum of the proposed semidirect product
  directly from its subgroup lattice;
- identify each summand, not just the first, with an explicit orbit count or
  theta multiplicity;
- prove the resulting exact Diophantine identity has infinitely many
  admissible parameter choices;
- verify odd order, coprimality, and pairwise non-isomorphism.

The theta calculation above discharges the first local representation
construction only. The arithmetic infinitude step remains the central
unproved obstacle.
