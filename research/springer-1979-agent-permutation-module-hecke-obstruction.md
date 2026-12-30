# Permutation modules and Hecke compression in the maximal primitive branch

**Status:** rigorous obstructions to the proposed extraction of finite-dimensional representations. The unipotent-existence gap remains.

Use the preceding full-commensurator reduction: G=SL₂(Q), H globally maximal full-Springer NIU, M=N_G(H) maximal proper NIU, X=G/M infinite primitive, o=M. H is normal in M and its only finite orbit on X is {o}. The preserved subgroup Λ≤H is Zariski dense and commensurated by all G, so every Λ-orbit on X is finite.

## 1. Exact finite-dimensional representation radical of the permutation module

Let k=Q or C, with finite-dimensional rational modules complexified when applying the representation-detection results. For any x=gM∈X its H-stabilizer
\[
P_x=H\cap gMg^{-1}
\]
contains Λ_x=Λ∩gΛg⁻¹, finite index in Λ. This Λ_x is Zariski dense and commensurated by H. By the earlier commensurated-overlap detection theorem, every finite-dimensional H-module V satisfies
\[
V^{P_x}=V^H,\qquad H^1(H,V)\longrightarrow H^1(P_x,V)\ \text{injective}.
\]
Indeed the invariant equality follows from equality of full algebraic closures for Λ_x and H, not merely semisimplification. The cohomology injection follows by writing a cocycle as the affine/block representation on V⊕k: if the extension has an invariant complement on P_x, it has one on Λ_x and hence on H.

Write Y=H·x and k[Y]=k[H/P_x]. Frobenius reciprocity gives
\[
\operatorname{Hom}_H(k[Y],V)=V^{P_x}=V^H.
\]
Explicitly a module map sends δ_x to a P_x-fixed vector, necessarily H-fixed, and therefore is constant on all basis vectors in Y. Consequently every finite-dimensional quotient of k[Y] is trivial and factors through the ordinary augmentation k[Y]→k.

More strongly, let I_Y denote the augmentation kernel. **There is no nonzero H-map I_Y→V for any finite-dimensional H-module V.** Apply Hom(-,V) and Ext to
\[
0\to I_Y\to k[Y]\to k\to0.
\]
The relevant exact portion is
\[
0\to V^H\to V^{P_x}\to\operatorname{Hom}_H(I_Y,V)
\to H^1(H,V)\to H^1(P_x,V).
\]
The first map is an isomorphism, and the final map injective as proved above; exactness gives the assertion. Here the indicated Ext/H¹ identification is the usual Shapiro adjunction for the induced permutation module.

The intersection of kernels of **all** maps from k[X] to finite-dimensional H-modules is therefore exactly
\[
R=\bigoplus_{Y\in H\backslash X} I_Y.
\]
All maps kill every I_Y, and each orbit's augmentation defines a separate scalar-valued map detecting its own coefficient sum. The quotient k[X]/R is the trivial direct sum k[H\X]. The radical R has no nonzero finite-dimensional quotient (restrict any map to the summands); in particular its coinvariants vanish and [H,R]=R in the additive module sense. It also has no nonzero finite-dimensional H-submodule: any such submodule consists of vectors supported on a common finite set (choose a basis and union their supports), and invariance forces the union of supports to be H-invariant. The only nonempty finite H-orbit is {o}, while every element of R has zero coefficient there.

The only finite-dimensional H-submodule of k[X] of positive dimension is thus kδ_o. A finite-dimensional quotient of any finite-codimension H-submodule of k[X] is also trivial: its kernel has finite codimension in k[X], so the quotient is a submodule of a finite-dimensional quotient of k[X]. Arbitrary infinite-codimension subquotients are not excluded by this argument.

For orientation, the next relative extension term is
\[
H^1(H,V)\to H^1(P_x,V)\to\operatorname{Ext}^1_H(I_Y,V)
 \to H^2(H,V)\to H^2(P_x,V).
\]
The injectivity already proved does not establish surjectivity, nor does it force the Ext¹ term to vanish. No higher-degree relative-homology shortcut is asserted.

## 2. Actual global Hecke operators: no finite-dimensional invariant subspace in ℓ²

Let P be the orthogonal averaging projection onto Λ-invariant functions on ℓ²(X). On each finite Λ-orbit O,
\[
(Pf)(x)=|O|^{-1}\sum_{y\in O}f(y).
\]
Write T_g=P g P restricted to ℓ²(X)^Λ, for the natural unitary permutation action of G. These are the normalized Hecke averaging operators, and T_g* = T_{g^{-1}}.

**Theorem.** There is no nonzero finite-dimensional subspace W≤ℓ²(X)^Λ invariant under all T_g, g∈G.

Proof. W is reducing for these operators because their adjoints belong to the same family. Let w₀ be the orthogonal projection of δ_o to W. For h∈H, T_hδ_o=δ_o and hence T_hw₀=w₀, by commutation with the reducing projection. Since h is unitary and P orthogonal, equality
\(\|Phw₀\|=\|w₀\|=\|hw₀\|\)
forces hw₀∈im P. Therefore hw₀=w₀. An H-invariant square-summable function is constant on H-orbits, necessarily zero on each infinite orbit. It follows that w₀=cδ_o.

If w₀=0, then for every g and w∈W, T_gw∈W gives
\[
0=\langle\delta_o,T_gw\rangle=\langle\delta_o,gw\rangle.
\]
Transitivity says all coordinates of w vanish, contradiction. Thus c≠0, δ_o∈W. But T_gδ_o is the normalized indicator of the finite Λ-orbit of go. These vectors for distinct Λ-orbits are linearly independent, and there are infinitely many orbits since X is infinite and each is finite. Contradiction. QED.

This excludes also bounded linear finite-dimensional Hecke quotients of the Hilbert invariant space (adjoint would give a finite-dimensional invariant subspace). The operator family must be all G, not only h∈H; for the H-only operators the line kδ_o is invariant.

## 3. Stronger: no finite-dimensional global Hecke subspace even in c₀(X)

Let c₀(X) be the Banach space of functions vanishing at infinity, with sup norm. Averaging P over finite Λ-orbits preserves c₀ and contracts sup norm. Indeed for fixed ε>0 only finitely many coordinates of f exceed ε, and only finitely many finite orbits meet this set. Outside their union the average has magnitude ≤ε.

Suppose W≤c₀(X)^Λ is nonzero finite-dimensional and invariant under all T_g. Evaluation at o is nonzero on W; otherwise evaluation on every T_gw would vanish, giving w(g⁻¹o)=0 by P fixing the singleton orbit {o}. Choose finite B and the nonempty compact convex set
\[
C=\{w\in W:w(o)=1,\ \|w\|_\infty\le B\}.
\]
For every h∈H, T_h preserves C (evaluation unchanged and sup norm contracted).

We need a strict convexity argument without assuming ℓ². For n≥1 let \(\phi_n(z)=(|z|-1/n)_+^2\). Compactness of C in c₀ implies uniform finite tails: for each n, only finitely many coordinates can have |w(x)|>1/n for any w∈C. (Use a finite sup-norm 1/(2n)-net and take union of the corresponding finite tails.) Thus
\[
J(w)=\sum_{n\ge1}c_n\sum_{x\in X}\phi_n(w(x))
\]
with all c_n>0 sufficiently small defines a finite continuous function on C by uniform convergence; for example use c_n=2^{-n}/(1+B²N_n), where N_n bounds the union of such coordinate sets over C.

Each φ_n is convex on the real or complex scalar field. J is strictly convex on C: for two distinct w,z take a coordinate where values differ; as n→∞, φ_n converges to the strictly convex squared norm there, so at some n the midpoint inequality is strict. All other terms are convex. Permutations preserve the (possibly extended-valued) J on all functions, and finite-orbit averaging decreases each term by Jensen. If a function is not already Λ-invariant, pick two unequal entries in one finite orbit; for sufficiently large n the Jensen inequality on that orbit is strict, again by convergence to the squared norm. Hence averaging strictly decreases J whenever the original J is finite and the function is not Λ-invariant.

The unique minimizer z of J on C is fixed by every T_h: these maps preserve C and J(T_h z)≤J(hz)=J(z). Equality, by the preceding strictness criterion, implies hz already Λ-invariant and hence hz=z. An H-invariant c₀ function vanishes on every infinite orbit, so z=δ_o. As in §2, its G-Hecke translates are infinitely many independent finite-orbit indicators, contradiction.

Thus no nonzero finite-dimensional W exists in c₀(X)^Λ.

**Dual consequence.** Any finite-dimensional algebraic Hecke quotient of finitely supported Λ-invariant functions has dual coefficient functions in the full space of Λ-invariant functions. Its nonzero dual subspaces cannot contain even one c₀ coefficient: the coefficient's Hecke orbit span is a finite-dimensional invariant subspace in c₀, impossible. To see the pairing explicitly, use the ordinary coordinate sum on finitely supported functions; a dual functional is represented uniquely by a function constant on each finite Λ-orbit, and adjoint Hecke action corresponds to T_{g^{-1}} on this function. The trivial augmentation quotient persists (its dual function is the constant 1, not in c₀), so this is not an exclusion of all algebraic Hecke quotients.

## 4. Why a finite-dimensional signed Hecke module alone need not lift to a finite group module

Here is an explicit abstract countermodel that preserves much of the Springer representation information, though not faithful rational rank two or the actual primitive action.

Let K=SL₂(Q), L=SL₂(Z), I=K/L infinite, i₀=L, and F=A₅. Let A be the restricted direct sum of copies F_i for i∈I, and J=A⋊K, with the natural permutation of lamps by K.

Every finite-dimensional complex representation of J kills A. If one lamp image is nontrivial it is nonabelian (F simple perfect); all lamp images must then be nontrivial by K-transitivity. Distinct lamp images commute. Each new nonabelian commuting image strictly decreases the algebra of matrices centralizing all the lamp images so far: its matrices lie in the previous centralizer, but not all commute with its own nonabelian image. This contradicts finite dimension of End(V) after sufficiently many lamps. Hence every finite-dimensional J-rep factors through K. K has the full Springer uniqueness, no finite quotients, and is perfect; J therefore has the full abstract Springer uniqueness and no finite quotients, and is perfect since its lamps are perfect.

Let
\[
P_*=\big(\bigoplus_{i\ne i_0}F_i\big)\rtimes L.
\]
This is commensurated by J: all lamps normalize it (the omitted lamp at i₀ commutes with P_* because L fixes i₀), while conjugation by k∈K changes the omitted index to ki₀ and the base subgroup to kLk⁻¹, commensurate with L. The intersections differ by finitely many finite lamp factors and finite-index restrictions of L. P_* detects the full algebraic closure of every finite-dimensional J-representation, since its projection L is ZD commensurated in K and the previously proved detection theorem applies there.

The coset set J/P_* identifies with pairs (i,f)∈I×F: the first coordinate records the K/L coset, the second the lamp value at that index. Lamps act fiberwise by left multiplication; K permutes the fibers. P_* fixes the entire base fiber F over i₀ pointwise, while its other orbits are finite (L has finite orbits on I by commensuration, and each fiber is finite).

Let W_* be the ordinary augmentation kernel of k[F] supported on the base fiber, a nonzero finite-dimensional signed space. It is P_*-invariant. Every normalized Hecke operator P_* g P_* preserves W_*: if g moves the fiber away from i₀, averaging over its finite lamp group annihilates the augmentation vector; if g preserves the base fiber, it merely permutes entries and averaging is trivial. Yet the J-span of W_* is the direct sum of the fiber augmentations over infinitely many i, hence infinite-dimensional. It has no nonzero finite-dimensional J-quotient: every such representation kills each lamp group, so averages over the individual lamp fibers annihilate all its images. Thus a nontrivial finite-dimensional signed Hecke space need not lift to a finite-dimensional group representation even with abstract full Springer uniqueness and all-representation-detecting commensurated subgroup.

The countermodel is not a faithful rank-two rational subgroup, and its fiber-block action is imprimitive. It does not satisfy the actual singleton-fixed-orbit hypothesis. Sections 2–3 are stronger restrictions in the actual primitive case and do not rely on this countermodel. The example isolates why the Hecke-to-group lifting principle alone is false.

## Remaining gap

Direct finite-dimensional permutation submodules and quotients are completely controlled by all-representation detection. Their relative augmentation radicals have no nontrivial finite-dimensional quotients; global Hecke finite-dimensional subspaces with decaying coefficients are impossible. Any successful algebraic Hecke quotient must therefore involve nondecaying coefficient functions or a genuinely different construction; no route from such a quotient to a new finite-dimensional H-irrep has been established.


## 5. Finite representation ideals give a nonseparated module filtration

Let A=k[H], and R the permutation representation radical of §1. For **every** two-sided finite-codimension ideal J⊂A,
\[
JR=R.
\]
Otherwise R/JR is a nonzero module over the finite-dimensional algebra A/J. Every nonzero module over a finite-dimensional algebra has a nonzero finite-dimensional simple quotient, even if the module is not finitely generated: if its quotient by the action of the Jacobson radical were zero, nilpotence of that radical would force the whole module zero. The quotient is consequently a nonzero module over a semisimple Artinian algebra and has a simple quotient. Composing gives a forbidden nonzero finite-dimensional H-map from R. QED.

For a cyclic orbit permutation module P_Y=k[Y], the quotient P_Y/JP_Y is finite dimensional by cyclicity and therefore trivial by §1. If J is contained in the augmentation ideal of A then augmentation survives and JP_Y=I_Y. Otherwise the augmentation of J is nonzero; the trivial quotient P_Y/I_Y is generated by the action of J, so JP_Y=P_Y. Thus the exact finite-ideal action on each orbit module is known.

In particular let J_d be the common annihilator of symmetric-power representations of degrees 0,…,d of the faithful rational inclusion. This ideal has finite codimension and lies in the augmentation ideal. Therefore
\[
J_d k[X]=R,\qquad J_dR=R\quad\text{for every }d.
\]
Nevertheless \(\bigcap_d J_d=0\) in A itself. Indeed for any nonzero finite-support group-ring element choose a polynomial in matrix entries separating one of its support matrices from the rest (multiply suitable affine linear separators). Such a polynomial is a sum of matrix coefficients of tensor powers of the standard representation, which split into symmetric powers over characteristic zero. Some symmetric-power matrix coefficient must detect the given group-ring element.

This is therefore an exact **nonseparated induced representation-adic filtration**: the representation ideals separate the faithful rational group algebra, but their action on the permutation module is the same nonzero augmentation radical at every depth. The inverse limit of module quotients k[X]/J_dk[X] is just the trivial k[H\X], and the kernel of this completion map is R. The induced completion of R itself is zero. No tensor-product exchange with infinite products is assumed here.

This further excludes rescuing the finite-dimensional permutation extraction simply by increasing the number of symmetric powers or passing to all finite-degree representation quotients.
