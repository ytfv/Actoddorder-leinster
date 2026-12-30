# General inversion-squareclass root/Nielsen chains

Let a rational matrix J be traceless with J²=ΔI, Δ∈Q×. Suppose a pair X,Y∈SL₂(Q) is inverted by J, i.e. JXJ^-1=X^-1 and similarly for Y.

## Inert-prime integrality lemma

Assume Δ is nonsquare and choose an odd prime p at which Δ is a unit and nonsquare modulo p. If B∈M₂(Z_p) satisfies B²=ΔI and tr B=0, then an integral change of basis makes B=[[0,Δ],[1,0]]: choose a primitive vector e, and (e,Be) is a basis mod p by irreducibility of the polynomial X²-Δ. A B-inverted matrix W∈SL₂(Q_p) consequently has the form

 W=[[a+b,Δd],[-d,a-b]],

and determinant one means b²-Δd²=a²-1. If tr W=2a is integral, so is a. Anisotropy modulo p gives v_p(b²-Δd²)=2min(v_p(b),v_p(d)) unless both are zero, whence b,d∈Z_p. Thus W is integral.

As in the preceding root note, if W^n is integral then the monic trace polynomial makes tr W integral. Consequently inverted roots of arbitrary degree preserve integrality at such an inert p.

## Full Nielsen update and root induction

Start with a rational inverted pair (X₀,Y₀), inverter J₀, and Δ nonsquare. At each stage take arbitrary Nielsen moves, or replace either generator by an n-th root of that generator in SL₂(Q) (with noncentral target). The generated groups increase under root replacement and remain the same under Nielsen changes.

For inversion or swap of a generator keep J. For the right Nielsen multiplication (X,Y)→(XY,Y) use J'=Y^-1J; it inverts XY and Y and satisfies J'²=ΔI. For left multiplication use J'=YJ. The corresponding moves with X,Y exchanged are analogous. Thus under Nielsen changes the current inverter is of the form hJ₀ with h in the current group, and always squares to ΔI (trace zero follows by this construction or determinant and noncentrality).

For a root replacement X=W^n noncentral, the root W commutes with X. If X is semisimple regular, its centralizer in SL₂ is a torus, and the previous inverter acts by the torus inversion, so J also inverts W. For X unipotent up to sign, its centralizer consists of scalar-sign times one-dimensional unipotent group; conjugating its nilpotent direction to its negative likewise inverts every centralizer element. One may alternatively note that an inverter with globally nonsquare Δ cannot preserve a rational line, so a nontrivial rational unipotent target cannot occur here. Central targets require a separate explicit inversion hypothesis.

Choose any odd inert prime of Q(√Δ) outside the denominator support of X₀,Y₀,J₀ and outside the primes dividing Δ. Infinitely many such p exist by the usual quadratic prime splitting theorem (equivalently Dirichlet in a quadratic nonresidue class). Initially generators and inverter are integral. Nielsen updates preserve this because they multiply integral matrices. Root updates preserve it by the inert-prime lemma, and keep the inverter. Thus inductively every generator at every stage is integral at p. The whole union is bounded and residually finite at each such p, so cannot be a nontrivial no-finite-quotient Springer image.

This argument does not require an inverter to be conjugate to J₀ by an earlier group element: its square Δ and integrality are enough. In particular the right multiplication update J'=Y^-1J, not generally a conjugation, causes no gap.

## Split squareclass genuinely evades the integrality lemma

Let J=diag(1,-1), so Δ=1. At every odd prime p≥5 define

 W=[[p,1/p],[p(p²-1),p]],
 X=W²=[[2p²-1,2],[2p²(p²-1),2p²-1]],
 Z=[[2,1],[3,2]].

All have determinant one and are inverted by J. The initial two generators X,Z are integral, and generate a Zariski-dense group: both are real hyperbolic with distinct unordered eigenline pairs (their off-diagonal ratios differ), and cannot share just one eigenline either because their real split pairs are symmetric under the rational J. Explicitly their two eigenline slopes have squared values  p²(p²-1) and 3, respectively, which are distinct. The root W of X is nonintegral and

 tr(WZ)=4p+p(p²-1)+3/p

has negative p-valuation. Hence the new group <W,Z> is genuinely p-unbounded (not just nonintegral in the chosen basis). This is a rank-two root-extension countermodel to any proposed uniform split-inverter integrality theorem. The commutator-difference squareclass is split: for two J-inverted matrices their difference of matrix products is a scalar multiple of J, nonzero for the displayed pairs.

Adjusting Z to [[p,1],[p²-1,p]] gives the same example at p=3; the displayed Z also works at p=2. These are individual root steps, not infinite all-prime-unbounded chains, and no abstract perfectness is claimed.

## Necessary condition in the split case

At a previously good prime, a newly nonintegral root W has integral trace t but nonunit Chebyshev coefficient U_{n-1}(t) in W^n=U_{n-1}(t)W-U_{n-2}(t)I. Therefore its old target X=W^n has tr(X)²-4≡0 mod p, since

 tr(X)²-4=(t²-4)U_{n-1}(t)².

This restricts new denominator primes to discriminant primes of earlier targets, but Nielsen operations can change these targets; no finite-prime bound follows in general.

The nonsquare exclusion covers the stated triangular-power/Nielsen construction class only. It does not prove that arbitrary rank-two inclusions factor through this class, nor does it solve the split squareclass case.
