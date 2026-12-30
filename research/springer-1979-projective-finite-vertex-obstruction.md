# Projective finite-vertex obstruction at a dense p-tree amalgam

This is a partial obstruction, not a solution of Springer 19.79. It rules out a specific proposed projective-representation construction even at finite stages, independent of the no-finite-quotients condition. In particular the potentially exceptional octahedral lift at p=2 cannot solve the gluing problem.

## Statement

Let K be a subgroup of SL₂(Q) whose image is dense in SL₂(Q_p). Put D=diag(1,p), A=K∩SL₂(Z_p), B=K∩D SL₂(Z_p)D⁻¹, and C=A∩B. The Bruhat–Tits tree has quotient one edge under K by density; the vertex and edge groups give K=A *_C B. In coordinates
```
C={ [a b; c d]∈A : c∈p Z_p },
D⁻¹[a b;c d]D=[a pb;c/p d].
```
Every homomorphism f:K→PGL₂(C) (here the coefficient field in the target is the complex numbers) whose vertex images f(A),f(B) are finite has finite total image.

This does **not** assume continuity of f on either vertex.

## Reduction

Write E=f(C). If E=f(A) or E=f(B), then the total image is the other finite vertex group. Otherwise E is proper in both.

The action of A on the p+1 neighbors of its vertex has image PSL₂(F_p) and stabilizer C. This action is doubly transitive; in particular C is maximal in A. Analogous statements hold for B. Consequently f⁻¹(E)∩A=C: it contains C and is proper in A. The coset actions on A/C and f(A)/E identify, giving a surjection f(A)→PSL₂(F_p) through which the local residue action factors. Likewise for B. All the required local reductions are full because K is dense and the compact open vertex and edge stabilizers have dense intersections with K.

By the classical classification of finite subgroups of PGL₂(complex) as cyclic, dihedral, A₄, S₄, A₅, p≥7 is impossible: the nonabelian simple group PSL₂(F_p) cannot be a quotient of any of these. For p=3,5 the surjection forces the vertex image to be respectively A₄,A₅, with isomorphism to the corresponding local residue image. Thus on C the two kernels are exactly those of reduction at the two adjacent vertices. They differ: approximate U(1) modulo p² inside C to obtain nontrivial reduction at A and trivial reduction at B. This contradicts equality of the two kernels with ker(f)∩C.

## The p=2 exception and its elimination

Here the local residue group is S₃. On C the two residue actions take values in their edge stabilizers C₂, with characters
```
α(g)=b mod 2,  β(g)=c/2 mod 2.
```
They are independent by density. Let N_A and N_B be the kernels of the local residue actions on A and B, respectively. Both are subgroups of C. The first is exactly the matrices congruent to I modulo 2 in A coordinates; the second is the analogous condition in D-conjugated coordinates. Both α and β factor through E by the preceding coset action argument.

The only finite projective groups surjecting S₃ are dihedral groups of suitable order (including S₃) and S₄. In the dihedral case the kernel of any surjection onto S₃ is cyclic: the rotation subgroup maps into the characteristic order-3 subgroup, and the reflections must map to reflections to obtain a noncyclic quotient. Therefore if f(A) is dihedral, then f(N_A) is cyclic. The restriction β|N_A factors through this cyclic group and so is invariant under conjugation by f(A), since a cyclic group has at most one nontrivial C₂ character. But β|N_A is **not** invariant under conjugation by A. Indeed take actual g∈N_A and a∈A sufficiently close modulo 4 to L(2)=[1 0;2 1] and J=[0 -1;1 0] respectively. Then β(g)=1 whereas β(aga⁻¹)=0, using the lower-left entry after conjugation. Both matrices in the test lie in N_A because it is normal in A. Density gives the required actual elements, not just limiting matrices. Similarly f(B) cannot be dihedral (using α restricted to N_B and the interchanged upper/lower entries in B coordinates).

Hence f(A),f(B) must both be S₄, each surjecting S₃ with kernel V₄. Here a naive kernel comparison of the natural mod-4 maps is not enough: the common edge image would be a D₈, with two distinct V₄ subgroups. An abstract lift to S₄ might initially appear to allow a swap of these subgroups. The following argument rules out all such lifts.

On N_A the character β is nonzero and factors as a character of f(N_A)=V₄. The conjugation action of f(A)=S₄ permutes the three nonidentity elements of V₄ transitively (the action factors as the usual S₃ action on the two-dimensional F₂-space). Thus the conjugates of a nontrivial character of V₄ separate its elements. Since f(A) is the full vertex image,
```
g∈N_A : f(g)=1  iff  β(aga⁻¹)=0 for every a∈A.
```
For g∈N_A write g=I+2X modulo 4, with X a matrix over F₂. Then the right-hand test is that the (2,1) entry of every SL₂(F₂)-conjugate of X vanishes, since all local residue conjugators occur. This is equivalent to X preserving all three lines of F₂², hence X is scalar. (Preserving the two coordinate lines makes X diagonal, and preserving their sum line makes the diagonal entries equal.) Consequently
```
ker(f)∩N_A = { g∈N_A : g≡±I mod 4 }.
```
There is no continuity hypothesis in this deduction; the opposite vertex's edge character forces the kernel.

In B coordinates the same argument uses the upper-right entry after dividing by 2, namely α|N_B, and gives
```
ker(f)∩N_B = { g∈N_B : D⁻¹gD≡±I mod 4 }.
```
Now choose an actual g∈K sufficiently close to U(2)=[1 2;0 1] modulo 8, which is possible by density and yields g∈C∩N_A∩N_B. In A coordinates g is noncentral modulo 4, while in B coordinates D⁻¹gD≡I modulo 4. Indeed the off-diagonal entries become 2b and c/2, both divisible by 4, and the diagonal entries are 1 modulo 4. The two forced kernel tests disagree. This contradiction eliminates the p=2 case.

## Consequence and limitation

Even projective finite images on both local vertices cannot be made to bend into an infinite global image once the full local tree action and residue independence are present. The conclusion applies to a finitely generated stage if it is locally dense at p, or more generally whenever the stated local conjugators and residue witnesses are available and the quotient graph is the indicated edge. It is stronger than using only residual finiteness of an amalgam of finite vertex images under the entire Springer group: it forces finite total image without assuming K has no finite quotients.

The same reduction shows why a useful projective representation with Zariski-dense total image must have Zariski-dense restrictions to both local vertices and the edge. Their finite indices give the same identity component of the algebraic closures. If that component is positive-dimensional proper, both vertex groups normalize it and cannot generate a Zariski-dense image; if finite (zero-dimensional), the theorem above applies.

What remains missing is a way to construct genuinely different Zariski-dense vertex projective characters that agree on C, or a different route to a nonidentity unipotent. The observation does not settle that problem, and does not justify claiming the main question solved.
