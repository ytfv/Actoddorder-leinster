# Dualizing Steinberg modules remain irreducible under the dense rational subgroup

This strengthens the compact-support mixed cohomology computation. It gives top-degree vanishing for all symmetric powers and identifies the representation-theoretic reason finite-dimensional uniqueness does not directly control the dualizing coefficient.

Let P be a nonempty finite set of finite primes. Assume K≤SL₂(Q) is Zariski-dense and projects densely to G_P=∏_{p∈P}SL₂(Q_p). Then for every n≥0, the complex H-module
```
D_P ⊗ V_n,   D_P=⊗_{p∈P} St_p,   V_n=Sym^n(C²),
```
is irreducible and infinite-dimensional (here H=K as a discrete abstract group). St_p is the standard smooth Steinberg representation, equivalently the compactly supported top cohomology H_c¹(T_p,C); it is irreducible nontrivial, and their tensor is irreducible smooth for the product. This uses the standard irreducibility theorem for Steinberg representations.

Proof. For every compact open U⊂G_P, K∩U is infinite by projection density, commensurated by K, hence Zariski-dense: its connected algebraic closure is normalized by K, nontrivial, so full SL₂. Thus the span of its action on V_n is all End(V_n) by irreducibility and Burnside (with n=0 immediate).

If W⊂D_P⊗V_n is an H-invariant subspace, take w∈W and write it with finite independent tensor factors w=Σd_i⊗v_i, choosing the v_i linearly independent by a tensor-rank decomposition. Smoothness supplies a compact open U fixing all d_i. Linear combinations of K∩U actions then isolate each d_i and replace its v_i by any v∈V_n. Hence W=E⊗V_n for a subspace E⊂D_P. The H-action preserves E, since the V_n action is invertible. Density and smoothness upgrade this to G_P-invariance: for d∈E and g∈G_P, choose an H projection in the open coset g Stab(d), so g d equals an actual H translate. Irreducibility of D_P gives E=0 or D_P.

In particular this dualizing tensor module has no nontrivial finite-dimensional subquotients, regardless of Springer uniqueness. One can likewise distinguish such tensor modules with different n by considering K∩U intertwiners and Zariski density.

## Application to top compact-support mixed cohomology

Suppose J is a minimal mixed discrete support including the real factor and P=J\{infinity} as above with dense projection. Let X=H²×∏T_p, d=2+|P|. Pass to torsion-free finite index for finite stages K. By compact-support Künneth the dualizing module H_c^d(X,C) is D_P (real orientation class trivial for SL₂R). The [compact-support duality statement](springer-1979-agent-topology2-mixed-compact-cohomology.md) now gives
```
H_c^d(K\X,V_n) = H_0(K,D_P⊗V_n) = 0
```
for every n: a nonzero coinvariant gives a nonzero trivial quotient, excluded by irreducibility/infinite dimension. Together with the cd-bound lower vanishing, compact-support groups can only appear in the intervening degrees.

This does not force ordinary H¹ flexibility or finite-index membership. In particular ordinary finite-dimensional Springer uniqueness places no requirement on group homology with these irreducible INFINITE-dimensional coefficient modules which actually govern compact-support Euler characteristics. The remaining end-cohomology problem is not resolved.
