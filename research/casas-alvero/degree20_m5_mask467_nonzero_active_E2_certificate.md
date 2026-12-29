# Degree 20, M=5, r=6, mask 467: exact nonzero-active exclusion

**Status: partial mask exclusion.** This proves that one of the two p=19 phase branches for the centroid-special mask \(J=467\) is impossible. It does not claim to eliminate the whole mask.

## 1. Mask and phase data

The mask convention is the repository convention: bit \(i-5\) records whether the \(i\)-th derivative witness is the p=19 centroid root \(1\). Thus
\[
J=\{5,6,9,11,12,13\},\qquad
F=\{7,8,10,14,15,16,17,18\}.
\]

The exact p=19 centroid-special calculation in degree20_m5_r6_centroid_special_checkpoint.md gives, in the nonzero-active branch, the normalized leading polynomial
\[
H_0(Z)=Z+13-14Z^{14}\in\mathbf F_{19}[Z]
\]
and the active linear form
\[
2\alpha_8+4\alpha_{10}+13\alpha_{18}=0.
\]
Its factorization is
\[
H_0=5(Z-1)(Z^3-Z^2+8Z+7)
 (Z^5+2Z^3+7Z^2-Z-2)
 (Z^5+2Z^4-7Z^3+Z+1).
\]
The cubic and first quintic are irreducible; the second quintic also splits in the same \(\mathbf F_{19^5}\) used by the checkpoint. All 14 roots are simple: \(\gcd(H_0,H_0')=1\). The verifier checks the 14 root vectors in the degree-15 field and checks every one of the \(14^3\) active triples. The displayed linear form vanishes only on the diagonal \(\alpha_8=\alpha_{10}=\alpha_{18}\). After normalizing the first nonzero active phase to \(1\), this gives
\[
\alpha_8=\alpha_{10}=\alpha_{18}=1,\qquad c_0=13.
\]

Because \(1\) is a simple root of \(H_0\), Hensel uniqueness shows that the three actual characteristic-zero witnesses are the same root, not merely roots congruent modulo 19. Choose the outer scale \(q=y_8\); then
\[
y_8=y_{10}=y_{18}=q
\]
exactly. In this branch, \(H_0(0)=13\ne0\), so a zero phase for any other free witness is the actual root \(0\), not an untracked deeper root.

Write the remaining phases as
\[
x=\alpha_7,\quad u=\alpha_{14},\quad
v=\alpha_{15},\quad w=\alpha_{16},\quad t=\alpha_{17}.
\]
Each belongs to the finite set \(\{0\}\cup H_0^{-1}(0)\), equivalently is a root of
\[
K(Z)=Z\,H_0(Z).
\]

## 2. Exact second-order lift

The normalized residual has first correction
\[
H_1(Z)=\gamma(1-Z^{14})+14Z^{14}(Z-1),
\]
because the \(Z^2-Z^{14}\) coefficient \(\lambda\) is zero (\(b_7^{[0]}=0\)). For a nonzero phase \(\alpha\in H_0^{-1}(0)\), its first Hensel correction is
\[
a(\alpha)=-\frac{H_1(\alpha)}{H_0'(\alpha)}.
\]
For the zero phase the witness is exactly \(0\), so its correction is \(0\). The script constructs the unique polynomial interpolation of these values on \(\{0\}\cup H_0^{-1}(0)\) by inverting \(Z H_0'(Z)\) modulo \(H_0\). This avoids treating the zero phase as a root of \(H_0\).

Expanding the coefficient descent
\[
b_i=-\sum_{j>i}\binom{20-i}{j-i}b_jy_i^{j-i}
\]
through \(q^2\), and using
\[
A_i=\binom{20}{i}/19,
\]
the coefficient of \(q\) in the normalized constant term determines
\[
\gamma=7+14x+12x^2+10t+14t^2
\quad\text{in }\mathbf F_{19}.
\]
The next coefficient of the necessary equation \(E=-1+\sum_{i=5}^{18}A_ib_i=0\) is, modulo the phase ideal
\[
(K(x),K(u),K(v),K(w),K(t)),
\]
exactly
\[
E_2=8+5x+7x^2+2t+18t^2.
\]
In particular, the variables \(u,v,w\) cancel. The verifier derives both the \(\gamma\) relation and this \(E_2\) identity directly from the coefficient recurrence.

## 3. Resultant certificate

If \(E_2=0\), then
\[
R(x,t)=7x^2+5x+18t^2+2t+8=0,
\qquad K(x)=K(t)=0.
\]
Eliminate \(t\):
\[
Q(x)=\operatorname{Res}_t(K(t),R(x,t)).
\]
In descending coefficient order, the exact coefficient vector of \(Q\) over \(\mathbf F_{19}\) is
\[
(6,10,9,18,2,10,1,8,1,1,10,0,10,10,13,0,
16,18,7,1,16,13,0,12,11,18,9,2,11,14,16).
\]
A Euclidean gcd calculation gives
\[
\gcd(K(x),Q(x))=1\quad\text{in }\mathbf F_{19}[x].
\]
This is an algebraic contradiction to the existence of such \(x,t\) in the algebraic closure: any common solution would make \(x\) a common root of \(K\) and \(Q\), contradicting the gcd. Consequently **the nonzero-active branch of mask 467 is excluded exactly**.

The verifier is degree20_m5_mask467_nonzero_active_E2_certificate.py; run it from this directory with Python 3 and SymPy. It checks the root-field phase census, the recurrence-derived \(\gamma\) and \(E_2\), the complete resultant coefficient vector, and the gcd.

## 4. Exact remaining gap

The other branch has
\[
\alpha_8=\alpha_{10}=\alpha_{18}=0,\qquad c_0=0,
\]
so its leading polynomial is instead
\[
H_0^{\mathrm{deep}}(Z)=Z(1-Z^{13}).
\]
Here a zero phase can mean either the exact root \(0\) or the same deeper nonzero root. One must retain the eight possibilities for which subset of \(\{8,10,18\}\) uses that deeper root, and carry those witness identities consistently through p=17, p=5, p=2 and the next p=19 lifts. The simple-root argument for \(H_0=Z+13-14Z^{14}\) does not address this branch. Thus mask 467 is not fully eliminated by this commit.

The four other p=19 centroid-special r=6 masks 1043, 1555, 10375, 10907 are also outside this certificate. No statement here settles all of M=5 or degree 20.
