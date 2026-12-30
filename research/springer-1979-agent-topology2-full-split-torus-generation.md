# Full rational split torus plus an all-nonzero matrix generates SL₂(Q)

**Unconditional algebraic lemma.** Let

    T={D(t)=diag(t,t⁻¹): t∈Q×},
    g=[[a,b],[c,d]]∈SL₂(Q),  abcd≠0.

Then ⟨T,g⟩=SL₂(Q). In particular it contains a nonidentity unipotent. No density or Springer uniqueness assumption is needed. This is a statement for the *full rational torus*, not for an arbitrary infinite subgroup of it.

## Explicit rational triangular word

Put u=ad and v=bc, so u−v=1 and uv≠0. Write

    α(z)=g D(z) g⁻¹ = [[A(z), B(z)],[C(z), E(z)]],

where

    A(z)=u z−v/z,
    B(z)=ab(1/z−z),
    C(z)=cd(z−1/z),
    E(z)=u/z−v z.

Consider the word W=α(s)D(t)α(r). Its lower-left entry vanishes exactly when

    C(s)t A(r)+E(s)t⁻¹ C(r)=0.

For nonzero denominators and s,r≠±1 this is the condition

    t² = −[(u−v s²)(r²−1)]/[(s²−1)(u r²−v)].

We find a nontrivial rational solution by a tangent/secant construction on a quartic. Choose a sufficiently large positive rational integer x and put s=1/x,

    A₀=u x²−v,  B₀=x²−1,  k=A₀/B₀.

The required equation is then

    t² = k(r²−1)/(u r²−v).

Substitute Y=t(u r²−v), giving the quartic

    Y²=Q(r):=k(r²−1)(u r²−v).

It has the rational points (r,Y)=(x,A₀) (the trivial branch t=1) and (1,0). At the first point, provided A₀≠0, the tangent slope is

    Q'(x)/(2A₀) = 2u x + x/(x²−1).

Use the rational parabola P(r)=(r−1)(m r+n), where

    D₀=(x−1)²(x+1),
    m=u−1/D₀,
    n=u+(x²+x−1)/D₀.

Direct substitution verifies P(1)=0, P(x)=A₀, and P'(x)=2u x+x/(x²−1). Thus Q(r)−P(r)² has roots 1 and x (the latter counted at least twice). Its leading coefficient and cubic coefficient are respectively

    ku−m² = [u(x²−1)²−1]/D₀²,
    −2m(n−m).

For sufficiently large x the leading coefficient is nonzero. Vieta gives the fourth root

    r = 2m(n−m)/(ku−m²)−1−2x
      = −1− 2x²/[u(x²−1)²−1].

This is rational. Explicitly n−m=x(x+1)/D₀, and the displayed simplification follows at once from D₀(x+1)=(x²−1)².

Put

    t=P(r)/(u r²−v).

This is rational, and since Q(r)=P(r)² it solves the required equation for W. All degeneracies are avoided by taking x sufficiently large: s tends to zero, r tends to −1, but r≠−1 (the added fraction is nonzero) and hence r≠1,0,±s,±s⁻¹ for large x. The denominator u r²−v tends to u−v=1, A₀ and the leading coefficient are nonzero, and t²=k(r²−1)/(u r²−v) is nonzero. Also A(s),E(s),C(s),A(r),C(r) are nonzero for large x. Thus t∈Q× and W is upper triangular.

It remains to exclude diagonal W. Since B(z)/C(z)=−ab/(cd) is a fixed nonzero constant for z≠±1, if both off-diagonal entries vanished then elimination of t² from the two equations would give

    A(s)E(s) C(r)² = A(r)E(r) C(s)².

Using A(z)E(z)−B(z)C(z)=1, this simplifies to C(r)²=C(s)². Since C(z)=cd(z−z⁻¹), it implies r∈{s,−s,s⁻¹,−s⁻¹}, contrary to the above choice of x. Hence W has nonzero upper-right entry. Its diagonal has determinant one, so multiplying by the inverse diagonal, which belongs to T, gives a nonidentity upper unipotent in ⟨T,g⟩.

This constructs the required exact rational word, rather than a local limiting argument or an assertion about rational points on an arbitrary genus-one curve. The quartic tangent/secant gives the rational parameter explicitly.

## From one unipotent to the whole group

If E(β)=[[1,β],[0,1]] with β≠0 lies in the group, then conjugation by D(t) gives E(t²β). Every rational number u is a difference of rational squares,

    u=((u+1)/2)²−((u−1)/2)².

Using products and inverses of these conjugates (a zero square term means the identity), obtain E(Q) completely. Since c≠0, the element E(−a/c)g sends infinity to zero. Conjugating the upper root group by it gives the full lower root group (or gives a nontrivial lower root element and repeats the square argument). The two root groups generate SL₂(Q) by ordinary Gauss decomposition. This proves the lemma.

## Extension to arbitrary mixing g and exact NIU classification with full T

In fact any subgroup containing T but not contained in its normalizer is the whole SL₂(Q). If g is not all-nonzero and not diagonal/anti-diagonal, then one can obtain a nontrivial triangular element directly or first produce an all-nonzero element.

- If g has exactly one off-diagonal zero and a nonzero other off-diagonal, it is triangular and multiplying by its inverse diagonal gives an immediate root element.
- If g has exactly one diagonal zero (e.g. a=0,d≠0, b,c nonzero), then g D(t) g has entries [[bc/t,bd/t],[cd/t,bc t+d²/t]]. The first three are nonzero, and the fourth is nonzero for all but finitely many rational t. The case d=0 is symmetric.
- Two zero entries in a determinant-one matrix force it to be diagonal or anti-diagonal.

Thus the only proper subgroups of SL₂(Q) containing the *full* diagonal torus are contained in its normalizer (possibly the torus itself). Under NIU, a subgroup containing T therefore cannot have a mixing element. This implication is conditional on all rational torus parameters being present; the Springer hypotheses do not establish that, and this note is not a solution to the central gap.

As a weaker fact, if a group contains any noncentral diagonal element and an upper triangular element with nonzero off-diagonal, their commutator is directly a nontrivial upper unipotent. The new lemma goes further by manufacturing a triangular element from an arbitrary mixing element using full rational torus parameters.
