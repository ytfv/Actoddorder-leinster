# Rational square-root finiteness along each odd primitive strip

Let A,B∈SL₂(Q) be Zariski-dense, A infinite-order semisimple. In its quadratic splitting field K choose A=diag(λ,λ^-1), B=[[α,b],[c,β]], and suppose q=αβ≠0. In particular q≠1 by density (bc=q−1 and a vanishing offdiagonal would give a common eigenline); q∈Q, since Galois either fixes or swaps the two eigenlines and hence the diagonal coefficients. For every fixed **odd** m≥1, only finitely many integers k can satisfy

    A^{-1}(A^{k+1}B)^m = X²,  X∈SL₂(Q).

The same holds projectively (square of X equal to either lift sign). This is a partial extension of fixed-fan root finiteness to every odd primitive strip. For each k the formal word is primitive: A and A^{k+1}B are a free basis, replacing the first generator by its inverse times the m-th power of the second also gives a free basis.

## Proof

Define C(t)=diag(t,t^-1)B and ε∈{2,−2}. Let

    F(t)=tr(A^{-1} C(t)^m)+ε.

For a square W=X² in SL₂, tr(W)+2=tr(X)². For −W=X², tr(W)−2=−tr(X)². Thus rational projective square roots imply that either F(λ^{k+1}) or −F(λ^{k+1}) is a square. The sign is harmless over the fixed extension K(i).

Each factor C(t) has rows Laurent monomials of degree +1 or −1. Its m-th power therefore has exponents −m,−m+2,…,m. In tr(A^-1 C(t)^m) the coefficients of t^m and t^-m are α^m/λ and β^m λ respectively: the extreme powers require all row indices equal. Since m is odd, the polynomial

    P(t)=t^m F(t)

has even powers plus precisely the odd monomial ε t^m. Its degree is 2m and its constant coefficient is nonzero.

**P cannot be a square in the algebraic closure of K[t].** Suppose P=Q(t)², and split Q=Q_even+Q_odd by parity. The odd part gives 2Q_even Q_odd=ε t^m. In a polynomial ring over a field a product equal to a nonzero monomial requires both factors to be monomials. As Q has nonzero constant coefficient and degree m, we obtain Q=u t^m+v, with uv=ε/2=±1. Comparing leading and constant coefficients gives (uv)²=(αβ)^m=q^m. For rational q and odd m this would force q=1, excluded. Thus P has a root of odd multiplicity. Its even degree and nonzero constant show there are at least two such roots in the algebraic closure, none equal to zero.

At each purported square, t=λ^{k+1} is nonzero, and after possibly multiplying the square root trace by i we obtain Z²=F(t). Multiplying by t^{m+1} (an even power) gives

    Y²=t P(t),   Y=t^{(m+1)/2} Z.

After dividing out square factors of P this is a hyperelliptic curve with at least four distinct branch points on the t-line: t=0,∞ and the two distinct nonzero odd-multiplicity roots. Its smooth projective model has genus≥1.

Choose a finite set S of places of a fixed number field containing K(i) and the factors needed to remove squares, also all denominators and nonzero leading coefficients, and all places where λ or λ^-1 is not integral. Then t=λ^{k+1} is an S-unit and Z is S-integral (its square is S-integral). The original Y is S-integral. The squarefree reduced model also has S-integral ordinate: its ordinate is the quotient by the square factor, whose square equals the S-integral value of the squarefree polynomial. Integrality at every omitted nonarchimedean place follows from valuations. If the removed square factor vanishes at t, this accounts for only finitely many t, and can be omitted. Siegel's S-integral-point theorem for positive-genus affine curves yields finitely many t in the reduced model. Since λ has infinite order, finitely many k. ∎

## Scope and limitation

This proof uses only the elementary leading-power and parity structure plus classical Siegel, as in the earlier even m=2 strip analysis (13344442). In the even case the parity argument does not apply, and genuine infinite square targets on the exceptional locus are already known. The conclusion controls square roots, not all root exponents, and each fixed strip separately, not arbitrary primitive words or moving Nielsen bases. It does not imply a unipotent, nor does it rule out a counterexample satisfying all Springer hypotheses. The arithmetic obstruction is an exact restriction on one possible construction strategy.
