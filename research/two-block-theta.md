# Two-block theta construction with different action kernels

## Construction

Let K = C_(p^2), with generator g. Choose distinct odd primes q and r
such that p divides q-1 and p^2 divides r-1. Choose scalars

- alpha in F_q^× of exact order p;
- beta in F_r^× of exact order p^2.

Let V_q = F_q^m and V_r = F_r^n. Define the K-action by alpha on V_q
and beta on V_r, and put

    G = (V_q ⊕ V_r) ⋊ K.

The action on V_q has kernel K_1 = <g^p>, of order p. The action on
V_r is faithful. These are the two different action kernels.

## Normal-subgroup count

For a normal subgroup N of G, put D = image of N in K and
W = N intersect (V_q ⊕ V_r). The standard normal-subgroup criterion for
a semidirect product says that W is K-invariant and D acts trivially on
(V_q ⊕ V_r)/W. (See the normal-subgroup criterion for V ⋊ K in the
semidirect-product literature; it is the module-theoretic form of the
classification being used here.)

Because the two summands have different characteristics, W splits as
W_q ⊕ W_r. The three possibilities for D give:

1. D = 1: W_q and W_r are arbitrary subspaces. Contribution
   Phi_m(q) Phi_n(r).
2. D = K_1: the action on V_q is trivial, so W_q is arbitrary; the
   action on V_r is nontrivial, so W_r = V_r. Contribution
   p Phi_m(q) r^n.
3. D = K: both actions are nontrivial, so W_q = V_q and W_r = V_r.
   Contribution p^2 q^m r^n.

Here Phi_d(s) = sum_{U ≤ F_s^d} |U| is the weighted subspace-lattice
polynomial (the Gaussian-binomial sum).

Therefore the predicted formula is

    D(G) = Phi_m(q) Phi_n(r)
           + p Phi_m(q) r^n
           + p^2 q^m r^n,

and |G| = p^2 q^m r^n. The corresponding exact target is

    Phi_m(q) (Phi_n(r) + p r^n) = p^2 q^m r^n.

The three-layer formula is the actual structural benefit of using
different action kernels: it creates a mixed theta term, rather than
multiplying by an unrelated cyclic correction.

## Rank-one obstruction

For m = n = 1, Phi_1(s) = 1+s, so the target becomes

    (1+q)(1+(p+1)r) = p^2 q r.

For p ≥ 3, q ≥ 2, r ≥ 1 this has no positive-integer solutions. Indeed,
it rearranges to

    q ((p^2-p-1)r - 1) = (p+1)r + 1.

But

    2((p^2-p-1)r - 1) - ((p+1)r+1)
      = (2p^2-3p-3)r - 3 > 0

for p ≥ 3 and r ≥ 1. Since q ≥ 2, the left side of the rearranged
equation is strictly larger than its right side, a contradiction.

This rank-one no-go is formalised in Leinster/TwoBlockTheta.lean.
It does not rule out m,n ≥ 2.

## Does this skip the Diophantine problem?

Not yet. The construction replaces the old equation by a more structured
theta equation, but it does not make the equality automatic. In fact,
since Phi_m(q) is coprime to q, the equation forces Phi_m(q) to be
supported only on primes dividing p r. Similarly, since
Phi_n(r)+p r^n is coprime to r, that factor must be supported only on
primes dividing p q. These are strong smoothness constraints.

The next viable attack is to exploit those constraints together with
the order conditions p | q-1 and p^2 | r-1, or to add a third block with
a third action kernel. A proof of infinitude would require an identity
valid for infinitely many admissible parameters, not just isolated
solutions.

## Formalisation status

- Rank-one theta/Frobenius bridge: Lean arithmetic module added.
- Two-block predicted normal-sum expression: Lean definition and exact
  Leinster-equation reduction added.
- Rank-one no-solution theorem for p ≥ 3: Lean proof added, pending CI.
- General normal-subgroup classification for the two-block semidirect
  product: mathematical argument recorded, not yet formalised.
- Higher-dimensional solutions or an infinite family: not obtained.
