# Existential pinning and rational denominator growth

Partial work on Springer 19.79. This note does not establish the remaining unipotent-existence step.

Finite-stage matrix rigidity has the following interpretation. Fix a finite nonabelian rational core F in H with trivial projective centralizer. For every h∈H, some finite group equations over F, with witnesses in H, force the variable for h to equal h in SL₂(C). Could this force H to be finitely generated, or force its denominator primes to stay bounded in the absence of unipotents?

## 1. Explicit counterexample to denominator preservation

For **any prime p**, choose

    A₀ = [[0,-1],[1,kp−1]] ∈ SL₂(Z)

with k a positive integer large enough that tr(A₀)>2. Modulo p, A₀ has order three (its reduction satisfies A₀²+A₀+I=0 and is not I), including p=2 and p=3.

Let D=diag(1/p,1), and choose a sufficiently large positive integer m≡1 mod 3. Set

    x = D A₀^m D⁻¹,
    a = x³.

The matrix x is rational determinant one and hyperbolic. Its upper-right entry is the corresponding entry of A₀^m divided by p, which is nonintegral because A₀^m≡A₀ mod p. However A₀^{3m}≡I mod p, so a=x³ is integral.

Choose B₀∈SL₂(Z) hyperbolic with its two real fixed points disjoint from the fixed points of D A₀ D⁻¹; for example one can conjugate any fixed integral hyperbolic matrix by a sufficiently large integral upper translation. Take a sufficiently large power b=B₀^n with b≡I mod p² (such n are available by taking multiples of the order in the finite congruence quotient). Set c=x b x⁻¹.

Because x and x⁻¹ have denominators dividing p, the identity c=I+x(b−I)x⁻¹ implies c∈SL₂(Z).

The large powers m,n may be chosen so that K=<x,b> is a real Schottky group. Indeed take four pairwise disjoint small closed intervals around the two attracting and two repelling fixed points. Sufficiently large powers in either direction send the complement of the corresponding repelling interval into the interior of the attracting interval. Ping-pong then shows K is free; each cyclically reduced mixed word has two distinct real fixed points, one in each of its disjoint attracting/repelling intervals, and is therefore hyperbolic. The pure powers are hyperbolic too. In particular K contains no nonidentity unipotent.

Let the finite core be F={a,b,c}, all in SL₂(Z), and consider the equations over F

    X³ = a,
    X b X⁻¹ = c.

They have the witness x in the unipotent-free group K. Every solution X∈SL₂(C) centralizes a (because X³=a), and has the same conjugation effect on b as x. Hence x⁻¹X centralizes a and b. These two matrices have disjoint real fixed-point sets, so their simultaneous centralizer in SL₂(C) consists of ±I. The odd cube equation excludes the minus sign, giving **X=x uniquely**.

Thus finite existential pinning, even by just two elementary group equations with all constants and witnesses in an unipotent-free split rational matrix group, can introduce a completely new denominator prime. This disproves the naive invariant that definable/algebraic closure of an integral nonabelian core remains integral. The core above depends on p; it does not establish infinite definable closure of one fixed core.

### The same example with no integral infinite-order traces

Choose another prime q≠p and replace A₀ by

    A₀=[[0,-1],[1,t]],  t=(lp−q^r)/q^r,

where r≥1 and q∤l. Then A₀ lies in SL₂(Z[1/q]), is still order three mod p, and |t|_q=q^r>1, hence it acts hyperbolically on the q-adic Bruhat–Tits tree. The same D,x,a construction gives x with a new denominator p while a remains p-integral.

Choose B₀ in SL₂(Z[1/q]) hyperbolic at q with its two q-adic fixed ends distinct from those of D A₀ D⁻¹. For example an integral conjugate of diag(q,q⁻¹) can be chosen with the required pair of rational fixed points. Take n large and divisible by the order of B₀ modulo p², and m large with m≡1 mod 3. The same b,c then belong to SL₂(Z[1/q]); the conjugation check works over Z[1/q] because p remains distinct from q.

By the standard tree ping-pong construction, sufficiently large powers of two hyperbolic tree automorphisms with disjoint pairs of fixed ends generate a Schottky group: every nonidentity element, conjugate to a cyclically reduced word, is hyperbolic. Equivalently all nonidentity elements of <x,b> now have trace of q-adic absolute value greater than one. This is a discrete free q-adic subgroup and, in particular, it has no integral infinite-order traces.

The very same two equations over F={a,b,c} uniquely force the non-p-integral x. Thus denominator preservation fails **even in the no-integral-trace/finite-adelic-discrete branch**. Again this construction does not fix F while adding infinitely many primes.

## 2. A restricted closure process does preserve almost-all-prime integrality

Let Γ≤SL₂(Q) be finitely generated and Zariski dense. By strong approximation for SL₂, there is a finite set S such that Γ≤SL₂(Z_p) and its closure there equals SL₂(Z_p) for every p∉S.

Suppose Λ⊃Γ has finite index over Γ. At each p∉S, Λ has compact closure (a finite union of translates of a compact set), containing SL₂(Z_p). The latter is a maximal compact subgroup, so Λ⊂SL₂(Z_p).

Also any normalizer of Γ in SL₂(Q) normalizes its closure in SL₂(Q_p) at p∉S. The normalizer of SL₂(Z_p) is SL₂(Z_p) itself, seen from its unique fixed vertex on the Bruhat–Tits tree. Thus the rational normalizer introduces no denominator prime outside S.

These conclusions persist through arbitrary iterative finite-index overgroup and normalizer extensions retaining Γ: the subgroup at every such p is still contained and dense in SL₂(Z_p). They also persist on taking a union. Consequently these restricted closure mechanisms cannot produce a Springer candidate H, whose local images are unbounded at every prime.

The general existential closure operation is not covered: it may use roots and partial conjugation equations not corresponding to finite-index overgroups or full normalizers. Section 1 gives a concrete example.

## 3. Why CSA and Takahasi-type results are insufficient without additional hypotheses

A torsion-free CSA group need not have finitely generated definable closure of a finite nonabelian core. For instance Q*F₂ is torsion-free CSA, and its rational free factor is recovered by unique root equations from the element 1 in the additive rational factor, together with two free generators as the core. This example is not rational rank-two linear and its uniqueness here is within that CSA group, rather than uniqueness among all complex matrix solutions. It only warns against an inference from CSA alone.

The traditional Takahasi theorem gives finiteness of algebraic extensions of a fixed finitely generated subgroup in a fixed free group. A subgroup of SL₂(Q) without unipotents need not be a free group, and finite-stage equation pinning does not itself bound the ranks of finitely generated overgroups. The theorem therefore does not apply directly.

There is also a rank-two arithmetic illustration of why the *split* trace algebra is essential. Let D/Q be a division quaternion algebra. Let G=SL₁(D)(Q), and choose a finitely generated Zariski-dense S-arithmetic subgroup Λ with at least two split places in S. Every element h∈G commensurates Λ. Indeed any rational algebraic conjugation of an S-arithmetic lattice is commensurable with it: choose two conjugate localized orders, clear their denominators, and use a principal congruence subgroup inside their intersection in both directions.

For each h select noncommuting a,b in the finite-index subgroup Λ∩h⁻¹Λh. They and hah⁻¹,hbh⁻¹ are words in the fixed finite generating set of Λ. The finite system

    X a X⁻¹ = h a h⁻¹,
    X b X⁻¹ = h b h⁻¹

pins X up to central sign in the complex split matrix model (choose a,b generating a Zariski-dense subgroup, which is possible in that finite-index subgroup). In the projective group it pins X uniquely. Commutators of such pinned elements are pinned exactly even in SL₂(C), because the signs cancel. Accordingly the finite nonabelian core has an infinite projective existential closure and its exact matrix existential closure contains the derived group [G,G]. The latter is not finitely generated: G is dense in each split finite local factor by weak approximation, so the derived subgroup also has dense projection there since SL₂(Q_p) is perfect. There are infinitely many such primes; no finitely generated rational quaternion subgroup has denominators in infinitely many primes.

G is unipotent-free, as a division algebra has no nonzero nilpotents, but its rational trace algebra is **nonsplit**, and at a ramified finite prime it has nontrivial finite quotients. Thus this is not a counterexample to Springer. It does disprove any attempt to force finitely generated algebraic/existential closure using only absence of unipotents in a rank-two representation with rational traces, ignoring the split condition and the absence of finite quotients.

No theorem found establishes finite generation of the general existential closure in the split unipotent-free setting with all of Springer's hypotheses. Sections 1 and 2 identify exactly why simple denominator arguments do not suffice.
