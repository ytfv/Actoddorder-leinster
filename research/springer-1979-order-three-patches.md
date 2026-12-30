# Finite trace patches for order-three elements

**Constructive partial result.** We obtain explicit unipotent-free rational groups with the Springer trace restriction on a nominated element in dimensions 1, 2 and 3. No claim about all elements or all dimensions.

## Torus with one order-three cone: dimensions 1 and 2

For \(g\in SL_2(\mathbb Q)\) of trace \(-1\), one has \(g^3=I\), and \(g\ne I\). In rational companion form \(g=\begin{pmatrix}-1&-1\\1&0\end{pmatrix}\), use the preceding rational commutator construction with \(t=-1,r=2\):
\[
A=\begin{pmatrix}5/2&-2\\1/2&0\end{pmatrix},
\quad B=\begin{pmatrix}-1/3&4/3\\-5/3&11/3\end{pmatrix}.
\]
Then \([A,B]=g\), and the trace triple \((5/2,10/3,19/6)\) has Fricke commutator trace \(-1\). Since all three entries exceed 2, this belongs to the noncompact Fricke component for that level. Goldman's *Action of the modular group on real SL(2)-characters of a one-holed torus*, §3.1 and Theorem 3.4.1, https://arxiv.org/pdf/math/0305096 , identifies this component with the holonomy of a hyperbolic torus with one cone angle \(2\arccos(-t/2)=2\pi/3\). This is a compact hyperbolic orbifold; its projective holonomy is discrete and faithful on the orbifold fundamental group. The defining relation \([A,B]^3=I\) holds exactly in the rational lift, so \(K=\langle A,B\rangle\) is isomorphic to the group with that presentation. It contains no nonidentity parabolic/unipotent.

Every one-dimensional complex representation kills \(g\) because it is a commutator. In every two-dimensional representation, \(g\) has determinant 1 and order dividing 3, so its trace is exactly one of \(2,-1\), the allowed trace values in the Springer patch for \(F=\{g\}\). In dimension 3 this torus construction fails: the usual diagonal clock and cyclic shift matrices over \(\mathbb C\) realizing the commutator \(\omega I\), where \(\omega^3=1\ne\omega\), satisfy the presentation and yield trace \(3\omega\), not an allowed real character value.

## A sphere with cone orders (2,2,2,3): dimensions 1, 2 and 3

We instead use the following explicit rational matrices:
\[
A=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
B=\begin{pmatrix}0&-2\\1/2&0\end{pmatrix},\quad
C=\begin{pmatrix}2/3&-1\\13/9&-2/3\end{pmatrix}.
\]
All have determinant one and trace zero, hence \(A^2=B^2=C^2=-I=:z\). Their product
\[
D=ABC=\begin{pmatrix}-1/3&1/2\\-26/9&4/3\end{pmatrix}
\]
has determinant 1 and trace 1, so \(D^3=-I=z\). Put \(g=-D\), of determinant one, trace \(-1\), order 3.

### Geometric certificate of absence of unipotents

Write bars for projective images in \(PSL_2(\mathbb R)\). Then \(\bar A,\bar B,\bar C\) are three hyperbolic-plane half-turns and \(\bar D\) is an elliptic element of order 3. Let \(q\in\mathbb H^2\) be its fixed point and form the geodesic triangle with successive vertices
\[
q_0=q,\qquad q_1=\bar Cq,\qquad
q_2=\bar B\bar Cq,\qquad \bar A q_2=q_0.
\]
These three vertices are distinct. For example, if \(q_1=q_0\), the half-turn \(\bar C\) fixes \(q_0\) and the product \(\bar A\bar B\) fixes \(q_0\). A product of distinct half-turns is a hyperbolic translation and fixes no interior point; if their centers coincide, their product is identity and \(\bar D=\bar C\) is order 2, contradiction. The same reasoning applies cyclically to the other possible coincidences, cyclically permuting the product and the starting point. If the distinct vertices were collinear, all three half-turn centers would be midpoints of segments on the same line. The product of three half-turns about collinear points is a half-turn (their restrictions to the line are affine reversals and their product is a reversal; an orientation-preserving hyperbolic isometry preserving a line and reversing it is the half-turn at its fixed point). This again contradicts \(\bar D\) having order 3. Thus the triangle is nondegenerate.

Each side is self-paired by the corresponding half-turn, exchanging its endpoints and fixing its midpoint. Subdivide it at its midpoint so it is now a pair of half-sides; the pairing maps the interior side of the triangle to the exterior, since it preserves orientation but reverses the directed side. Apply the classical Poincaré polygon theorem with the following cycles explicitly checked:
- Each side-midpoint is a cone-2 cycle: the polygon angle there is \(\pi\), and its cycle transformation is the corresponding half-turn.
- The three triangle corners form one vertex cycle; its transformation is \(\bar A\bar B\bar C=\bar D\), of order 3. The interior angles sum to \(2\pi/3\). Indeed following the side pairing around this cycle identifies the successive inward sectors by orientation-preserving isometries; each is on the next side of the preceding identified ray. The rotation angle of the cycle transformation, modulo \(2\pi\) and up to orientation, equals the sum of the three interior angles. That sum is strictly between 0 and \(\pi\) for the nondegenerate hyperbolic triangle. A nontrivial order-three rotation has angle \(2\pi/3\) or \(4\pi/3\), leaving \(2\pi/3\) as the only possible sum in that interval.

There are no ideal vertices, and after subdivision all listed side/vertex cycles satisfy the Poincaré polygon conditions (the cycles complete a neighborhood after twice or thrice traversing them, respectively). The quotient is therefore the compact orientable hyperbolic orbifold with sphere as underlying surface and cone orders \(2,2,2,3\), and the orientation-preserving group is discrete with exact presentation
\[
\bar K=\langle \bar A,\bar B,\bar C\mid \bar A^2=\bar B^2=\bar C^2=(\bar A\bar B\bar C)^3=1\rangle.
\]
Equivalently its presentation and orbifold signature follow directly from the polygon's three self-pairings and corner cycle. Compactness rules out parabolics. The SL2 rational lift \(K=\langle A,B,C\rangle\) thus contains no nonidentity unipotents. Its exact lifted presentation is
\[
\langle A,B,C,z\mid z^2=1,\ z\ {\rm central},\
A^2=B^2=C^2=z,\ (ABC)^3=z\rangle.
\]
Indeed the displayed presentation maps onto \(K\); its quotient by the central element \(z\) is precisely the projective orbifold presentation above. Any kernel lies in \(\langle z\rangle\), and \(z=-I\) is nontrivial, so the map is an isomorphism.

### Algebraic trace-patch certificate

In \(K\), \(g=zABC\) has order 3. Every one-dimensional representation sends \(A,B,C,z\) to elements of order dividing 4, so it sends \(g\), whose order divides 3, to identity. In particular, taking determinants shows that \(\det \sigma(g)=1\) for every finite-dimensional complex representation \(\sigma\).

There is a further exact obstruction to scalar images of \(g\). Suppose \(\sigma(g)=\lambda I\), and denote \(\sigma(A),\sigma(B),\sigma(C),\sigma(z)\) by \(a,b,c,Z\). Then \(Z\) is central and \(Z^2=I\); \(a^2=b^2=c^2=Z\), and \(abc=Z\lambda\). Consequently
\[
c=(ab)^{-1}Z\lambda,\qquad
(ab)^2=\lambda^2 Z.
\]
Conjugating \(ab\) by \(a\) gives \((ab)^{-1}\) because \(a^2=b^2=Z\). Conjugating the last displayed equation now yields \(\lambda^2 Z=\lambda^{-2}Z\), hence \(\lambda^4=1\). Since also \(\lambda^3=1\), necessarily \(\lambda=1\). This reasoning does not assume irreducibility.

Now in dimension 1 the trace is 1; in dimension 2, order dividing 3 and determinant 1 give trace \(2\) or \(-1\); in dimension 3, count the multiplicities of \(1,\omega,\omega^2\), \(\omega=e^{2\pi i/3}\). Determinant 1 gives either three identical eigenvalues or one each. The two nontrivial scalar cases were ruled out above; thus the trace is 3 or 0. These are exactly the allowed Springer trace sets on \(g\):
\[
T_1(\{g\})=\{1\},\quad T_2(\{g\})=\{2,-1\},\quad
T_3(\{g\})=\{3,0\}.
\]
For the last equality, \(\operatorname{tr}\operatorname{Sym}^2 g=(\operatorname{tr}g)^2-1=0\), and \(\operatorname{tr}(g\oplus1)=0\). This provides a genuine finite trace-patch extension from the cyclic subgroup generated by this \(g\) through dimension 3, preserving absence of unipotents. Since any trace-\(-1\) rational matrix is GL2(Q)-conjugate to this \(g\), the result also holds for any rational order-three element.

### Dimension 4 obstruction to this particular seed

Let \(P=\operatorname{diag}(1,\omega,\omega,\omega)\) and let \(c\) exchange the first two standard basis vectors, fix the third, and negate the fourth. Thus \(c^2=I\). The matrix \(Q=Pc\) is diagonalizable with eigenvalues \(\omega,-\omega,\omega^2,-\omega^2\): the leading \(2\times2\) block has eigenvalues \(\pm\sqrt{\omega}=\pm\omega^2\). Choose an involution \(a\) exchanging the eigenvectors of \(Q\) in inverse-eigenvalue pairs. Then \(aQa=Q^{-1}\); put \(b=aQ\), so \(b^2=I\) and \(abc=Qc=P\). Sending \(A,B,C,z\) to \(a,b,c,I\) respects the exact lifted presentation, since \(P^3=I\). It gives \(\sigma(g)=P\), of nonreal trace \(1+3\omega\). This is not any allowed Springer character value because all symmetric-power traces on rational matrices are rational. Thus the current seed fails the next dimension.

## Scope

Both constructions are cocompact discrete rational Fuchsian groups, which must still be enlarged non-discretely to obtain an exhaustion of any possible full counterexample. The trace restrictions here are for the chosen order-three element only. They do not provide extensions imposing restrictions on arbitrary semisimple elements or simultaneously on growing finite subsets, nor do they construct a counterexample to Springer 19.79.
