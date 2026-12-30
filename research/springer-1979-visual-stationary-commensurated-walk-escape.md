# Symmetric visual-stationary laws on dense rational groups and quantitative coset escape

This develops the stationary/Blaschke route of quotient af9ed54. It uses only real density of H and convergence of its real-discrete core L at exponent 1. It does not derive any recurrence contradiction from Springer hypotheses.

## 1. Every countable real-dense H has a symmetric, full-support visual-stationary law

Work in PSL₂(R) on the unit disk with o=0, and let m be normalized visual Lebesgue measure. The Poisson kernel P_z(ξ) is the density of g_*m when z=g o. Assume H is countable and real-dense. There exists a symmetric probability μ on H with μ(h)>0 for every h∈H and
    Σ_h μ(h) P_{h o}(ξ)=1
uniformly on the circle. In particular μ generates H as a semigroup and m is μ-stationary.

Proof: For any strictly positive continuous f on S¹, its Poisson smoothing at radius r, namely the integral of f(η)P_{rη}(ξ) against m(η), converges uniformly to f as r→1. For fixed r<1 approximate the integral uniformly by finite positive combinations of kernels P_z with |z|=r. Crucially these can be approximated by *symmetric* kernel pairs (P_{h o}+P_{h^{-1}o})/2: for every z in the disk the orientation-preserving half-turn about the hyperbolic midpoint of o and z sends o to z and is its own inverse in PSL₂(R). Real density supplies h arbitrarily close to that half-turn, hence both h o and h⁻¹o arbitrarily close to z. Poisson kernels are uniformly continuous in the disk argument on compact subsets. Thus finite positive symmetric combinations approximate any positive continuous f uniformly.

First assign positive symmetric masses a_h=a_{h⁻¹} so small that Σ a_h sup P_{h o}<1/4; this countable sum converges uniformly. The residual f₀=1−Σ a_h P_{h o} is strictly positive continuous. Given residual f_j>0, use the approximation just proved to obtain a finite positive symmetric kernel combination ψ_j differing from f_j/2 by at most min f_j/4. Then f_j/4≤ψ_j≤3f_j/4 and f_{j+1}=f_j−ψ_j lies between f_j/4 and 3f_j/4. Hence f_j→0 uniformly, and all masses a_h and the ψ_j masses give a nonnegative symmetric measure whose kernel sum is exactly 1. Integrating gives total mass 1, and all a_h>0 gives full support. ∎

No finite moment/entropy assumption was used. Such a construction would not work for a discrete convergence-type group, precisely because its orbit is not dense. No finite-support law is asserted.

## 2. Every such law has quantitative escape from a convergence-type core

Let L≤H be real-discrete nonelementary and assume its orbit at o satisfies
    Σ_{l∈L} exp(−d(o,l o))<∞.
Choose o with trivial stabilizer in H (possible since H is countable and a nonidentity projective isometry fixes at most one interior point; conjugate disk coordinates afterward). Let B be the Blaschke product with simple zeros at the locally finite set L o. It is nonconstant, bounded by 1, and |B(l z)|=|B(z)| for l∈L, as in quotient af9ed54 (product of pseudohyperbolic distances, invariant under orbit permutations). In particular b(Lh)=|B(h o)| is a well-defined function on L\H, vanishing only at L.

Let μ be any full support visual-stationary law, symmetric or not, and X_n=h g₁...g_n with independent μ increments. For any bounded holomorphic f, the process f(X_n o) is a bounded complex martingale. Indeed Poisson integration and μ stationarity imply E[f(g o)]=f(o), and applying this to f∘X_n proves the conditional martingale identity. The conclusion holds for f=B. Put τ=inf{n≥0:X_n∈L}. When h∉L, optional stopping at τ∧n gives
    B(h o)=E[B(X_n o) 1_{τ>n}],
because B vanishes on L o. Taking absolute values and n→∞ yields
    P_h(τ=∞) ≥ |B(h o)| >0.
Thus the hitting probability of the basepoint in the right random walk on left cosets L\H is bounded above by 1−b(Lh). Starting at 1 and writing T=inf{n≥1:X_n∈L}, the Markov property gives the explicit bound
    P_1(T=∞) ≥ Σ_{h∈H} μ(h)|B(h o)| >0,
since any h∉L has positive μ mass and nonzero B(h o). Hence the irreducible coset walk is transient. If μ symmetric, the chain on the countable coset space is reversible for counting measure, so the escape probability equals the singleton's capacity for its Dirichlet form. In particular every finitely supported real function φ on L\H with φ(L)=1 has energy
    (1/2) Σ_{x∈L\H} Σ_g μ(g)|φ(xg)−φ(x)|² ≥ Σ_h μ(h)|B(h o)|.
This is the standard elementary capacity variational principle for a reversible Markov chain (prove on finite killed domains by solving the harmonic extension with boundary 0 and then increase domains). The bound requires no moment condition.

There is also a fixed-element first-return estimate using the Blaschke product C omitting the zero at o: C(o)≠0, C(l o)=0 for l∈L\{1}. Optional stopping gives
    (1−P_1(T<∞)) ≥ |C(o)| P_1(T<∞, X_T≠1).
In particular the RHS is at least |C(o)| μ(l) for any fixed l∈L\{1}.

## 3. Scope for Springer

The real-discrete core L in the mixed-discrete/full-commensurator branch is already known to have critical convergence. The actual dense H therefore admits the symmetric full-support visual-stationary law of §1, but every such law is necessarily transient on L\H, with a quantitative escape/capacity obstruction from §2. This is not recurrence of an ordinary walk on the Fuchsian quotient itself: it concerns the action of H on the commensurated cosets and gives a concrete obstruction for all these explicitly constructed symmetric measures.

The absence of finite-dimensional unitary representations of H alone does not force recurrence of this particular reversible coset walk (nor does coamenability in general). No such recurrence or capacity-zero statement is proved. Thus the unipotent existence gap remains open.