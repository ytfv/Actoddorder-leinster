# Equal-block dimensions 2, 3, and 4

Let
\[
\Phi_d(s)=\sum_{j=0}^d {d\brack j}_s s^j.
\]
The exact two-block target for equal block dimensions is
\[
\Phi_d(q)(\Phi_d(r)+pr^d)=p^2q^dr^d.
\]

## Explicit polynomials

\[
\begin{aligned}
\Phi_2(s)&=2s^2+s+1,\\
\Phi_3(s)&=s^4+3s^3+2s^2+s+1,\\
\Phi_4(s)&=2s^6+2s^5+5s^4+3s^3+2s^2+s+1.
\end{aligned}
\]

## Dimension 3 and 4: growth contradiction

For s >= 2, Phi_3(s)>s^4 and Phi_4(s)>s^5. If 2 <= p < q, then for d=3 or 4,
\[
\begin{aligned}
\Phi_d(q)(\Phi_d(r)+pr^d)
&>q^{d+1}pr^d\\
&>p^2q^dr^d,
\end{aligned}
\]
because q>p. Thus neither equal-block dimension 3 nor equal-block dimension 4 can satisfy the target. The same argument only needs the first block to have dimension 3 or 4; the other theta factor need only be positive.

## Dimension 2: divisibility obstruction for every odd prime p

Put A=Phi_2(q)=2q^2+q+1 and B=Phi_2(r)+pr^2=(p+2)r^2+r+1. The target says AB=p^2q^2r^2. The congruence assumptions give q = r = 1 modulo p, hence A = 4 modulo p and B = 4 modulo p. Since p is odd, neither A nor B is divisible by p. But their product is divisible by p^2, contradicting Euclid's lemma that a prime dividing a product divides one factor.

So the equal-block dimension-two case is also impossible, without restricting p to 3.

## Status and scope

- The explicit theta polynomials and growth obstructions are encoded in Leinster/DimensionsTwoToFour.lean.
- That Lean module currently contains a dimension-two p=3 bound and the dimension-three/four growth theorems. The all-odd-prime dimension-two congruence argument above is recorded here but is not yet formalised in Lean.
- These are obstructions to this particular two-block target equation. They do not rule out unequal dimensions in general, other action-kernel patterns, or a different Frobenius/theta bridge.
