# All-degree obstruction for rational inverted-root towers

This is an unconditional restriction on one proposed method of building an exotic faithful rational image. It is not a proof that every Springer image has such a construction.

## Integral traces of roots

Let p be any prime and Y∈SL₂(Q_p). For every n≥1, tr(Y^n)=P_n(tr Y), where P_0=2,P_1=X,P_{n+1}=XP_n-P_{n-1}. P_n is monic of degree n. Hence if tr(Y^n)∈Z_p then tr Y∈Z_p: a negative valuation of tr Y makes the leading monomial have strictly lower valuation than all others.

## The fixed half-turn inverter lemma

Let p≡3 mod4 be an odd prime. Put J=[[0,-1],[1,0]]. Suppose Y∈SL₂(Q_p), JYJ^-1=Y^-1 and tr Y∈Z_p. The inversion condition makes Y symmetric, so write

 Y=[[u+v,w],[w,u-v]].

Then u=tr(Y)/2∈Z_p and determinant one gives v²+w²=u²-1∈Z_p. Since -1 is nonsquare in F_p, v_p(v²+w²)=2 min(v_p(v),v_p(w)) for (v,w)≠(0,0): after rescaling by the smaller valuation, the two squares cannot cancel modulo p. Therefore v,w∈Z_p and Y∈SL₂(Z_p).

More generally any B∈SL₂(Z_p) of trace zero is GL₂(Z_p)-conjugate to J. Its characteristic polynomial X²+1 is irreducible mod p; for any primitive vector e, the pair (e,Be) is a basis mod p and hence over Z_p. In that basis B is J. Consequently the same conclusion applies whenever BYB^-1=Y^-1.

## Theorem: arbitrary-degree internal-inverter root towers stay bounded

Start with any finitely generated K₀≤SL₂(Q). At successive stages adjoin finitely or countably many elements Y∈SL₂(Q), each subject to:
* Y^n lies in the subgroup constructed before adjoining Y, for some positive n;
* some trace-zero B already in that subgroup inverts Y.

Arbitrary word operations, Nielsen changes of a generating tuple, and conjugations by elements of the previous subgroup are allowed. There is no restriction on root degrees and the inverter can vary at every step.

For every p≡3 mod4 outside the initial denominator support, K₀ is integral. Inductively B is integral; the monic trace identity makes the adjoined root's trace integral; the inverter lemma makes Y integral. Thus the entire union lies in SL₂(Z_p), simultaneously at infinitely many p≡3 mod4.

The same conclusion holds if the inverter is supplied for the noncentral target X=Y^n rather than Y itself: a rational trace-zero B cannot invert a nontrivial unipotent (the unique rational fixed line would be invariant under B, whose eigenvalues ±i are nonrational). Thus X is semisimple regular. Since Y commutes with X, it lies in the determinant-one torus of X, and B interchanges the two eigenspaces and acts by inversion on that entire torus. Hence BYB^-1=Y^-1 automatically. Central targets need the explicit inversion condition.

A nontrivial subgroup of SL₂(Z_p) is residually finite, by reduction modulo p^m with intersection of kernels trivial. No nontrivial such tower union can have no finite quotients. This includes every two-generator rational root/Nielsen construction with a fixed rational order-four inverter J (after one rational change of basis), and also constructions with changing internal half-turn inverters.

## Independent restricted-degree variant without inverters

For any p, let n satisfy gcd(n,p(p²-1))=1. If Y^n∈SL₂(Z_p), then Y∈SL₂(Z_p) even without inversion. Indeed t=tr Y is integral, and Cayley–Hamilton gives

 Y^n=U_{n-1}(t)Y-U_{n-2}(t)I,

where U_0=1,U_1=X,U_{k+1}=X U_k-U_{k-1} (and U_-1=0). The leading coefficient here is a p-adic unit: for distinct residual eigenvalues λ,λ^-1 in F_{p²}, vanishing would imply λ^{2n}=1, hence λ²=1 by coprimality, contradiction; for repeated λ=±1 it equals nλ^{n-1}≠0 mod p. Solving for Y proves integrality.

In particular if all root degrees are supported on a fixed finite set of primes ℓ≥5, choose a prime p outside initial denominators with p≠0,±1 mod every ℓ. CRT and Dirichlet give infinitely many such p (choose any allowed residue at every ℓ). The same induction makes every root tower bounded at p, with no assumptions on targets or inverters.

## What is not proved

Arbitrary groups satisfying the Springer hypothesis need not be root-generated from a finite stage, and even a rank-two directed chain can have inclusions not factorizable into Nielsen moves and internally inverted roots. The theorem excludes this entire construction class; it does not establish that all faithful rational rank-two stages or all Zariski-dense no-finite-quotient groups belong to it.
