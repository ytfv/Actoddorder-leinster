# Hypothesis L: diagonal deformation audit and the first obstruction

**Date:** 2026-12-29  
**Status:** rigorous reduction and local obstruction criterion; not a proof or counterexample to Hypothesis L.

This note extends `ghosh_hypothesis_L_exact_equivalence_audit.md`. It isolates the exact difference between the hypothesis at the all-ones coefficient vector and the required exclusion near the special grid.

## 1. Notation

Fix (n\geq4), a word (mathbf j=(j_1,\ldots,j_{n-1})), and an unused label (u). Impose (z_{j_1}=z_u=0), and write (q=n-2) for the number of remaining coordinates. For (2\leq i\leq n-1), put
\[
d_i=n-i,\qquad
E_i=e_{d_i}((z_k-z_{j_i})_{k=1}^n),\qquad
F_i=e_{d_i+1}((z_k-z_{j_i})_{k=1}^n),
\]
\[
H_i=F_i-z_{j_i}E_i.
\]
Thus (E_i,H_i) are homogeneous of degrees (d_i,d_i+1), respectively, and
\[
Q_{i,\mathbf c}=E_i+c_iH_i,
\qquad Q_{i,\mathbf 1}=E_i+H_i.
\]

## 2. The uniform estimate is exactly the homogeneous obstruction

The audit in `ghosh_hypothesis_L_exact_equivalence_audit.md` proves the following, and the argument is worth recording as the starting point.

**Proposition 2.1.** The following are equivalent:

1. (V(E_2,\ldots,E_{n-1})=\{0\}\subset\mathbb C^q).
2. There are (A,B,\varepsilon>0) such that
   \[
   \|Q_{\mathbf c}(y)\|\geq A\|y\|^B
   \quad (\|y\|<\varepsilon,\ \operatorname{dist}(\mathbf c,\mathscr G_n)<\varepsilon).
   \]
3. In some such neighbourhood, (Q_{\mathbf c}(y)=0) implies (y=0).

When these conditions hold, (B=q=n-2) is possible. More strongly, for each compact (K\subset\mathbb C^q), there are (A_K,R_K>0) such that
\[
\|Q_{\mathbf c}(y)\|\geq A_K\|y\|^q
\quad (\mathbf c\in K,\ \|y\|<R_K).
\]

For (1) implies the estimate, set
\[
m_0=\min_{\|w\|=1}\|(E_i(w))_i\|>0,\qquad
M_K=\max_{\substack{\mathbf c\in K\\\|w\|=1}}\|(c_iH_i(w))_i\|.
\]
Writing (y=rw), homogeneity gives
\[
Q_{i,\mathbf c}(rw)=r^{d_i}(E_i(w)+r c_iH_i(w)).
\]
Since (d_i\leq q), for (r\leq1) and (rM_K\leq m_0/2),
\[
\|Q_{\mathbf c}(rw)\|
\geq r^q(m_0-rM_K)
\geq (m_0/2)r^q.
\]
The reverse implication from (3) to (1) is the explicit Möbius arc in Ghosh's Lemma 5.1 / Theorem 5.2, also expanded in the repository audit.

Thus the only substantive implication needed for Hypothesis L is
\[
\boxed{\quad
V(Q_{\mathbf 1})=\{0\}\text{ near }0
\quad\Longrightarrow\quad
V(E_2,\ldots,E_{n-1})=\{0\}.
\quad}
\tag{2.2}
\]
Generic Łojasiewicz theory cannot supply (2.2): it concerns one parameter value, whereas the conclusion rules out every projective base point of the leading system.

## 3. The leading obstruction is literally a Casas--Alvero configuration

Let
\[
P(X)=\prod_{k=1}^n(X-z_k).
\]
For every (i\),
\[
P^{[i]}(z_{j_i})=(-1)^{d_i}E_i.
\]
Because (z_{j_1}=z_u=0), the polynomial (P) has a root of multiplicity at least two at zero, so (P^{[1]}(0)=0). Therefore a nonzero common zero of all (E_i) gives a nonmonomial degree-(n) Casas--Alvero polynomial: derivative order (1) has the root (0), and derivative order (i) has the root (z_{j_i}).

Conversely, from a nonmonomial degree-(n) Casas--Alvero polynomial, choose a root (a) common to (P) and (P^{[1]}), hence of multiplicity at least two. Use one occurrence of (a) for (j_1), a second occurrence for the unused label (u), and for each (i\geq2) choose a representative occurrence of a root of (P^{[i]}). Repeated witness choices may use the same representative, so (u) can be kept unused. Translating (a) to zero gives a nonzero common zero of the corresponding (E_i).

Consequently, the assertion that every such homogeneous system has only the origin is equivalent to the Casas--Alvero conjecture in that degree. This is why simply assuming the leading forms have no nonzero common zero would assume away the central problem.

## 4. What the all-ones isolatedness premise actually controls

The key distinction can be made exact. Suppose (y(s)\neq0) is an analytic arc with (y(s)\to0) and (Q_{\mathbf1}(y(s))=0). Choose a coordinate (k) of minimal vanishing order and set
\[
\rho(s)=y_k(s),\qquad \eta(s)=y(s)/\rho(s).
\]
Then (eta(s)) is analytic, (eta_k(s)=1), and
\[
0=Q_{i,\mathbf1}(y(s))
=\rho(s)^{d_i}
\bigl(E_i(\eta(s))+\rho(s)H_i(\eta(s))\bigr).
\]
Thus a nonzero arc of (Q_{\mathbf1})-zeros is exactly a branch of the *single diagonal deformation*
\[
E_i(\eta)+\rho H_i(\eta)=0
\quad(2\leq i\leq n-1),\qquad \rho\to0,
\tag{4.1}
\]
in a projective coordinate chart (eta_k=1).

By contrast, if (p\neq0) is any common zero of the (E_i), the Möbius construction gives a branch for the *independently adjustable* coefficients (c_i(\rho)), with
\[
c_i(0)=\frac{d_i+1}{r_i}
=\frac{n+1-i}{r_i}
\in\left\{\frac{n+1-i}{r}:1\leq r\leq i-1\right\}.
\]
The resulting limit is a point of (mathscr G_n), but it is generally not (mathbf1). The all-ones isolatedness premise rules out branches of (4.1); it does not, without an additional theorem, rule out the grid branches with independently varying (c_i).

This is the exact deformation-theoretic gap. A special-fibre point (E(p)=0) can be obstructed for one chosen deformation direction and unobstructed for other directions. The grid construction supplies the latter directions explicitly.

## 5. First-order obstruction at a reduced projective base point

There is a useful local test for (4.1).

Fix a nonzero common zero (p) of the (E_i), normalize (p_k=1), and work in the projective chart (z_k=1). Write (widehat E_i,widehat H_i) for the restrictions to this chart, and let
\[
J_p=\left(\frac{\partial\widehat E_i}{\partial z_\ell}(p)\right)_
{\substack{2\leq i\leq n-1\\\ell\neq k,\ j_1,u}}.
\]
The matrix (J_p) has (q) rows and (q-1) columns.

Assume (p) is a reduced isolated point of the projective scheme (V(E_2,\ldots,E_{n-1})). Equivalently, (\operatorname{rank}J_p=q-1). Let (0\neq\lambda\in\mathbb C^q) span its one-dimensional left kernel:
\[
\lambda^{\mathsf T}J_p=0.
\]

**Lemma 5.1 (necessary first-order lifting condition).** If a nonzero analytic arc of zeros of (Q_{\mathbf1}) has limiting projective direction (p), then
\[
\boxed{\lambda^{\mathsf T}H(p)=0.}
\tag{5.1}
\]

*Proof.* Such an arc yields (4.1), with (eta(s)\to p) and (ho(s)\to0). Since the chart zero is reduced, (J_p) is injective as a map from the (q-1)-dimensional chart tangent space. If (eta(s)-p) had order strictly smaller than (ho(s)), its first nonzero coefficient would lie in (ker J_p), impossible. Hence
\[
\eta(s)=p+\rho(s)v+o(\rho(s))
\]
for some chart tangent vector (v). Taking the coefficient of (ho(s)) in (4.1) gives
\[
J_pv+H(p)=0.
\]
Applying (lambda^{\mathsf T}) proves (5.1). \(\square\)

This supplies a concrete obstruction invariant for the diagonal deformation. In particular, at a reduced projective base point with (\lambda^{\mathsf T}H(p)\neq0), the homogeneous point does **not** lift to a (Q_{\mathbf1})-arc. Such a point is fully compatible with the local isolatedness premise; the grid arcs do not contradict it.

## 6. The Möbius symmetry gives a weighted relation, not the needed one

The same Möbius transformation used in Lemma 5.1 of the paper,
\[
\varphi_t(x)=\frac{(1-t)x}{1-tx},
\]
fixes (0) and (1). It therefore preserves the two omitted zero coordinates and the projective chart (z_k=1). Its tangent vector at (p) is
\[
v_{\mathrm{mob},\ell}=p_\ell(p_\ell-1).
\]

Apply the exact elementary-symmetric translation identity (Ghosh, Lemma 5.1) to (E_i(\varphi_t(p))). Since (E_i(p)=0), the coefficient of (t) is
\[
\left.\frac{d}{dt}E_i(\varphi_t(p))\right|_{t=0}
=-(d_i+1)F_i(p)
=-(d_i+1)H_i(p).
\]
Consequently,
\[
J_pv_{\mathrm{mob}}
=-D H(p),\qquad
D=\operatorname{diag}(d_i+1)_{i=2}^{n-1}.
\tag{6.1}
\]
Applying the left-kernel vector gives the automatic identity
\[
\boxed{\lambda^{\mathsf T}D H(p)=0.}
\tag{6.2}
\]

But (6.2) is not (5.1): the diagonal entries of (D) are (n-1,n-2,\ldots,2), not a common scalar. For example, with two rows, the linear relation (3h_1-2h_2=0) does not imply (h_1-h_2=0). Thus the Möbius symmetry explains the weighted factor (d_i+1) in the grid, but it does not establish the compatibility required by the all-ones deformation.

The exact grid formula sharpens this observation. If
\[
A_{i,r}=e_{d_i+r}((p_k-p_{j_i})_k)
\]
and (r_i) is the first (r\geq1) with (A_{i,r}\neq0), then
\[
c_i(0)=\frac{d_i+1}{r_i}.
\]
When (r_i=1), (H_i(p)=A_{i,1}\neq0), and the Möbius tangent cancels (E_i') only with coefficient (d_i+1), not with coefficient (1). When (r_i\geq2), (H_i(p)=0) and the first obstruction occurs at a higher order. This is precisely why the finite grid, rather than a generic coefficient set, appears.

## 7. What has and has not been proved

The following facts are now rigorous:

- Uniform Hypothesis L is equivalent to the absence of nonzero common zeros of the leading forms (E_i), and the optimal elementary exponent from this reduction is (q=n-2).
- Such a nonzero leading zero is a genuine degree-(n) Casas--Alvero configuration with a chosen double root.
- The premise (Q_{\mathbf1}) isolated controls only the diagonal deformation (E+\rho H).
- At a reduced projective leading zero, the first-order obstruction to that diagonal lift is (\lambda^{\mathsf T}H(p)); Möbius symmetry supplies only the weighted relation (\lambda^{\mathsf T}D H(p)=0).

What remains unproved is exactly what the user asked for:
\[
Q_{\mathbf1}\text{ isolated at }0
\quad\Longrightarrow\quad
V(E_2,\ldots,E_{n-1})=\{0\}.
\]
The argument above neither proves that implication nor constructs a counterexample: producing a nonzero (p) would already produce a characteristic-zero Casas--Alvero counterexample, and to disprove Hypothesis L one would additionally have to verify the all-ones isolatedness premise. The singular-projective-point case also requires higher-order deformation obstructions and is not settled by Lemma 5.1.

No generic-open-set argument, finite-degree computation, or conditional statement is used as an all-degree proof.
