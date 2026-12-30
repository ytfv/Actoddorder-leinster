# Virtual normality of integral subgroup: explicit countermodel and necessary completion restrictions

This note addresses the remaining full-rational-commensurator case after 2390e9f. The distinction between commensuration by the modular lattice and by the entire rational group is essential.

## 1. A modular counterexample with all the lattice-level hypotheses

**Proposition.** There exists an infinite-index, unipotent-free subgroup \(\Lambda_0\le\Gamma=PSL_2(\mathbb Z)\) which is commensurated by \(\Gamma\), is profinitely dense in \(\Gamma\) (hence congruence-dense), and is not commensurable with a normal subgroup of \(\Gamma\).

**Construction.** Let \(F=\Gamma(2)\) denote the projective principal congruence subgroup, normal of index 6, free on two oriented cusp generators \(x=E(2),y=F(-2)\). Its three cusp conjugacy classes are represented by \(x,y,(xy)^{-1}\). The group \(Q=\Gamma/F\cong S_3\) acts faithfully on these three cusps. Fix a prime \(p\ge5\), write \(A=PSL_2(\mathbb Q_p)\), \(K=PSL_2(\mathbb Z_p)\), and set
\[
 g=\operatorname{diag}(p,p^{-1}),\qquad k_r=E(p^r)F(p^r),\qquad
 \psi(x)=g,\quad \psi(y)=g^m k_r
\]
for \(m\ge2\) and \(r\) sufficiently large. All matrices here are taken projectively.

The individual representation \(\psi:F\to A\) is Zariski dense. Its algebraic closure contains the split torus from g and the element \(k_r\), which has both off-diagonal entries nonzero and lies neither in either Borel subgroup containing that torus nor its normalizer; these exhaust proper algebraic subgroups containing the torus (up to finite extensions, with the same argument). It is nondiscrete because \(k_r\ne1\) has infinite order in a torsion-free compact principal congruence subgroup. The Lie algebra of its topological closure is therefore nonzero and invariant under the Zariski dense image, hence all \(\mathfrak{sl}_2\). The closure is open and unbounded, therefore all A (use the local Cartan/root argument of cc9344d). The translation lengths of \(\psi(x),\psi(y),\psi(xy)\) on the p-adic tree are respectively \(2,2m,2(m+1)\), since the traces have valuations \(-1,-m,-(m+1)\). In particular they are pairwise distinct and nonzero.

Induce \(\psi\) from the normal subgroup F to obtain the standard permutation-wreath homomorphism
\[
 \phi:\Gamma\to A^6\rtimes Q.
\]
Explicitly, choose representatives \(t_i\) of \(\Gamma/F\); the six F-coordinate representations are \(f\mapsto \psi(t_i^{-1}ft_i)\), and the other elements of \(\Gamma\) permute the coordinates and conjugate by the corresponding cocycle values.

**The image of F is Zariski dense in the full product.** Each coordinate is Zariski dense. If the connected component of the algebraic closure were proper, algebraic Goursat for a subdirect product of connected simple adjoint groups would link two factors by an algebraic isomorphism on a finite-index subgroup of F. Such an isomorphism of \(PSL_2\) preserves squared trace (all automorphisms of the algebraic group are inner over the algebraic closure) and hence preserves p-adic translation length. But the two coordinate conjugations differ by a nonidentity element of \(Q=S_3\), which permutes the three cusp classes nontrivially. Since the three lengths are distinct, the corresponding cusp element has different lengths in those coordinates, and so does every positive power of it, including a power in the finite-index subgroup. Contradiction.

**The image of F is topologically dense in the full product.** The joint closure is nondiscrete: take \(w=[x,y]\). For fixed m, as \(r\to\infty\) the representation tends to the abelian representation \(x\mapsto g,\ y\mapsto g^m\). The finitely many coordinate conjugates \(t_i^{-1}wt_i\) are in \([F,F]\), hence all their images tend to identity. Choose r so large that every coordinate lies in a torsion-free compact congruence subgroup. The first coordinate is nonidentity, because \(g\) and \(k_r\) do not commute. Thus w has infinite order and relatively compact image jointly; the closure is nondiscrete.

By the p-adic closed subgroup theorem its nonzero Lie algebra is invariant under the Zariski dense product image and therefore an ideal in the direct sum of six simple Lie algebras. Moreover the closure is normalized by \(\phi(\Gamma)\), which acts transitively on these six factors. Hence the ideal is all six factors and the closure is open. Intersect it with each pure local factor: the intersection is open and normalized by the dense projection to that factor, hence open normal in the simple group A, therefore A. Thus the closure is the entire \(A^6\).

Since \(\phi(\Gamma)\) also maps onto Q, its closure is the whole wreath \(W=A^6\rtimes Q\).

Define
\[
 \Lambda_0=\phi^{-1}(K^6\rtimes Q).
\]
It is commensurated by \(\Gamma\) as the preimage of a compact open subgroup under a dense representation. It has infinite index because W is noncompact. It is NIU: a nontrivial modular parabolic has a nontrivial power in F conjugate there to a nonzero power of one of the three cusp generators. Its image under \(\psi\) is hyperbolic, so cannot lie in K. Thus no such parabolic can lie in \(\Lambda_0\).

It is profinitely dense: for every finite quotient \(\pi:\Gamma\to B\), the joint closure of \((\phi,\pi)(F)\) in \(A^6\times\pi(F)\) projects onto both factors. (Projection onto the first is closed because the second is finite.) By Goursat it is the entire product, as \(A^6\) has no nontrivial finite continuous quotient. Thus \(\Lambda_0\cap F\) surjects onto \(\pi(F)\); additionally \(\Lambda_0\) surjects onto \(Q=\Gamma/F\), since \(\phi(\Gamma)\) is dense and \(K^6\rtimes Q\) meets every Q-coset in an open subset. These two facts imply \(\pi(\Lambda_0)=B\).

Finally W has no nontrivial compact normal subgroup: such a subgroup meets \(A^6\) trivially by simplicity of its local factors, so is finite, and its conjugation by \(A^6\) is trivial (no finite quotients). But \(C_W(A^6)=1\): a centralizing element must have trivial permutation and then trivial entries since A is centerless. If \(\Lambda_0\) were commensurable with a normal subgroup of \(\Gamma\), the image closure of that subgroup in W would be compact normal, hence trivial, forcing \(\phi(\Lambda_0)\) finite by commensurability, contrary to its dense image in the infinite compact open subgroup. \(\square\)

Thus even full profinite density, NIU, and integral commensuration together do not imply virtual normality. The missing additional hypothesis is rational commensuration by **all** G, not by the lattice alone.

## 2. Why this countermodel does not have full rational commensurator

The above construction actually permits proving that \(\operatorname{Comm}_{PSL_2(\mathbb Q)}(\Lambda_0)\ne PSL_2(\mathbb Q)\), without assuming Greenberg–Shalom.

Assume otherwise. Form \(C=G//\Lambda_0\), \(D=\overline\Gamma^C\). The restriction of the action to \(\Gamma/\Lambda_0\) gives a continuous open quotient \(q_0:D\to\Gamma//\Lambda_0\) with compact normal kernel (it lies in the compact open point stabilizer). The latter completion is exactly W: the compact open subgroup in W has trivial normal core by the last paragraph of Section 1, and W's action on its cosets is a topological isomorphism onto the Schlichting completion.

For any finite-index subgroup \(\Gamma_1\le\Gamma\), its closure \(D_1\) is finite index and open in D, and \(q_0(D_1)\) is finite index in W, hence contains \(A^6\). Every such finite-index subgroup of W has no nontrivial compact normal subgroup, by the same centralizer argument in Section 1. Therefore \(D_1\cap\ker(q_0)\) is the unique maximal compact normal subgroup of \(D_1\).

For \(a\in G\), arithmeticity of the modular group ensures \(\Gamma\cap a^{-1}\Gamma a\) and its corresponding conjugate are finite index in \(\Gamma\). Conjugation by a in C maps their closures isomorphically. It must send the unique maximal compact normal subgroups to one another, so induces an isomorphism between the corresponding finite-index subgroups of W. Their common characteristic finite residual is \(A^6\) (the intersection of all closed finite-index subgroups: no such subgroup can omit any of \(A^6\)). We obtain an automorphism of \(A^6\).

These automorphisms give a well-defined homomorphism \(G\to \operatorname{Aut}_{cts}(A^6)\): to compose two of them restrict first to the finite-index intersection of the relevant rational conjugation domains; its image closure in W still contains all of \(A^6\), so the induced restrictions agree. For \(a\in\Gamma\) the automorphism is conjugation by \(\phi(a)\).

The continuous automorphisms of \(A^6\) permute its six simple factors (they are the minimal nontrivial closed normal subgroups). Hence \(G\) would map to \(S_6\), and this map would agree on \(\Gamma\) with the nontrivial S3 coordinate-permutation action of W. This is impossible since \(G=PSL_2(\mathbb Q)\) has no nontrivial finite quotient.

This yields a useful independent **conditional obstruction** for the actual Springer branch: a modular Schlichting completion whose finite-index residual is a finite product of topologically simple noncompact centerless factors with nontrivial modular permutation action, and whose finite-index open subgroups have no compact normal subgroup, cannot arise from a fully rationally commensurated subgroup. It does not assert that every possible completion has such a structure.

## 3. A precise growth/relative-ends sufficient condition

Let \(\Lambda\) be the actual integral subgroup in the full-Comm NIU branch. The modular completion \(W_\Lambda=\Gamma//\Lambda\) is compactly generated (compact open coset stabilizer plus finite modular generators). If \(W_\Lambda\) has a compact open normal subgroup, then \(\Lambda\) is commensurable with a normal subgroup of \(\Gamma\) by taking its rational preimage. Fisher–Mj–van Limbeek's normal-subgroup commensurator theorem (https://arxiv.org/abs/2202.04027 , Theorem 1.3) then gives a contradiction: that normal subgroup is infinite and has the same full rational commensurator, so is finite index in the modular lattice, incompatible with NIU.

An exact sufficient condition is **polynomial growth of a Cayley–Abels graph of \(W_\Lambda\)**. The Haar volume growth of the compactly generated tdlc group agrees, up to constants and linear changes of scale, with the cardinality growth of balls in its Cayley–Abels graph (compact stabilizer, each coset equal measure). Losert's structure theorem for compactly generated locally compact groups of polynomial growth gives a compact normal subgroup with Lie quotient; that quotient here is tdlc and hence discrete. Thus the compact normal subgroup is open, yielding the preceding contradiction. Primary reference: Losert, *On the structure of groups with polynomial growth III*, https://arxiv.org/abs/2002.09197 , introduction and preceding structure theorem references; also Losert's original Oberwolfach report statement https://oda.mfo.de/bitstream/handle/mfo/812/full-text.pdf?isAllowed=y&sequence=1 .

Consequently the relative coset graph cannot have polynomial growth. This includes the two-ended locally finite vertex-transitive graph case (two-ended compactly generated locally compact groups are compact-by-virtually cyclic). No polynomial growth bound follows from the stated hypotheses.

A second precise sufficient condition is **weak separability**: by Caprace–Kropholler–Reid–Wesolek, https://arxiv.org/abs/1706.06853 , the residual closure (intersection of virtually normal overgroups) of a commensurated subgroup in a group generated by finitely many cosets is virtually normal. If \(\Lambda\) equals its residual closure, Fisher–Mj–van Limbeek again applies. Our explicit construction shows one cannot infer such weak separability merely from profinite density, NIU, and modular commensuration.

The actual full rational commensurator branch therefore requires a modular completion of non-polynomial growth, not compact-by-discrete, not weakly separable, and not of the factor-permuting type in Section 2. These are strict necessary conditions, not a proof of impossibility.
