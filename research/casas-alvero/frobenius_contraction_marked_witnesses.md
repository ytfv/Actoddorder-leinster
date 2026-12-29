# Frobenius contraction, marked Appell witnesses, and the lift obstruction

**Status:** A root-count-independent consequence of the p-adic cluster theorem, plus two exact finite-field hostile tests. This is a necessary-condition package, **not** a proof of the characteristic-zero conjecture. It identifies why residue-field contraction alone cannot close the remaining gap.

## 1. Frobenius contraction of a zero-cover

Let \(f\in\mathbb C[X]\) be a nontrivial Casas–Alvero polynomial of degree \(n\), with distinct roots \(a_i\) of multiplicities \(m_i\), maximum multiplicity \(M\), and \(\delta=n-M\). For each \(1\le k\le\delta\), choose a root \(w_k\) such that
\[
f(w_k)=f^{[n-k]}(w_k)=0.
\]
Here \(f^{[j]}\) denotes the Hasse derivative. This is exactly the zero-cover supplied by \(Y_k=0\), using the root-factorization identity in TaylorCoeff.lean.

Fix a prime \(p\), write \(q=p^a\parallel n\), and put \(m=n/q\). Algebraize the finite root/witness incidence system over \(\overline{\mathbb Q}\), preserving the distinctness of the root labels, and embed it in \(\overline{\mathbb Q}_p\). Normalize the p-adic root diameter to one, so all roots and all witnesses are integral and at least two root labels have difference of valuation zero.

Let \(\lambda_a\) be the depth threshold from padic_cluster_depths.md:
\[
\lambda_a=\min_{\substack{1\le j<n\\p^a\nmid j}}
\frac{a-v_p(j)}{n-j}>0.
\]
Choose a rational \(t\) with \(0<t<\lambda_a\), also smaller than every positive valuation among the finitely many nonzero root differences. The depth-\(t\) clusters then coincide with residue classes of the integral roots. By the p-adic cluster theorem, every block \(B\) has total multiplicity
\[
W_B:=\sum_{a_i\in B}m_i\equiv0\pmod q.
\]
There are at least two blocks, because the normalized diameter is one.

Reduction of the root factorization therefore gives
\[
\bar f(X)=\prod_B(X-\bar a_B)^{W_B}=H(X)^q,\qquad
H(X):=\prod_B(X-\bar a_B)^{W_B/q},
\]
where \(H\in\overline{\mathbb F}_p[X]\) is monic of degree \(m\) and has at least two distinct roots. Write
\[
M_H=\max_B(W_B/q),\qquad \delta_H=m-M_H.
\]
Since the block containing a root of multiplicity \(M\) has mass at least \(M\),
\[
1\le\delta_H=\frac{n-\max_B W_B}{q}\le\frac{\delta}{q}.
\]

**Marked contraction theorem.** The polynomial \(H\) is a nontrivial Hasse–Casas–Alvero polynomial over \(\overline{\mathbb F}_p\). More precisely, for every \(1\le\ell\le\delta_H\), the residue of the original marked witness \(w_{q\ell}\) is a common root of \(H\) and \(H^{[m-\ell]}\).

Proof: \(q\ell\le\delta\), so \(w_{q\ell}\) exists. In characteristic \(p\),
\[
(H^q)(X+T)=H(X+T)^q
=\sum_j H^{[j]}(X)^qT^{qj},
\]
hence
\[
(H^q)^{[qj]}=(H^{[j]})^q,\qquad
(H^q)^{[u]}=0\quad(q\nmid u).
\]
Reduce \(f^{[n-q\ell]}(w_{q\ell})=0\), use \(n-q\ell=q(m-\ell)\), and apply this identity. The reduced witness is also a root of \(H\), since it is a root of \(\bar f=H^q\). These are the required high-order witnesses of \(H\). Derivative orders below \(M_H\) vanish automatically at a root of multiplicity \(M_H\), completing the Hasse–CA property. \(\square\)

This is stronger than an unmarked multiplicity partition: the witnesses at the q-multiple indices descend with their labels. It applies for every prime power \(q\parallel n\), not just the largest one.

## 2. A stronger residue invariant: the full marked Appell sequence

The contraction above loses all derivative equations whose complementary index \(k\) is not divisible by \(q\), since the corresponding Hasse derivatives of \(H^q\) vanish identically. There is a way to retain their root incidence before reducing.

Translate to the centroid, which is a root, and write
\[
f(X)=\sum_{j=0}^n {n\choose j}b_jX^{n-j},\qquad b_0=1,\quad b_1=0.
\]
The integrality lemma in padic_cluster_depths.md, applied at this integral root, gives \(b_j\in\mathcal O_{\overline{\mathbb Q}_p}\). For \(1\le k<n\), define
\[
P_k(X)=\sum_{j=0}^k {k\choose j}b_jX^{k-j}.
\]
A direct binomial-coefficient calculation gives the exact identity
\[
f^{[n-k]}(X)={n\choose k}P_k(X).
\]
Thus \(P_k\) is monic, \(P_k'=kP_{k-1}\), and every chosen zero-cover witness satisfies
\[
P_k(w_k)=0\qquad(1\le k\le\delta)
\]
in characteristic zero. Since all coefficients are integral, reduction gives a monic Appell sequence \(\bar P_k\) and the stronger all-index condition
\[
\bar P_k(\bar w_k)=0,\qquad
\bar w_k\in\operatorname{Roots}(H),\qquad 1\le k\le\delta.
\]
This includes indices not divisible by \(q\). It is not enough to retain only the Hasse–CA conditions of \(H\).

There is also the valuation statement, for every integral root label \(a_i\),
\[
[t^k]G_i(t)=f^{[n-k]}(a_i)
={n\choose k}P_k(a_i),\qquad
v_p\!\left([t^k]G_i(t)\right)\ge a-v_p(k),
\]
where the last inequality is the binomial valuation bound from padic_cluster_depths.md. The division by \({n\choose k}\) is legitimate in characteristic zero before reduction; this is why the monic \(P_k\) retain information when that binomial coefficient becomes zero modulo \(p\).

## 3. Exact hostile example: contracted Hasse–CA does not imply a contradiction

Over \(\mathbb F_7\), let
\[
H(X)=X^6-X^4=X^4(X^2-1).
\]
Its roots are \(0,1,-1\), with multiplicities \(4,1,1\). Its Hasse derivatives, reduced modulo 7, are
\[
\begin{aligned}
H^{[1]}&=6X^5+3X^3,\\
H^{[2]}&=X^4+X^2,\\
H^{[3]}&=6X^3+3X,\\
H^{[4]}&=X^2-1,\\
H^{[5]}&=6X.
\end{aligned}
\]
The first, second, third and fifth are witnessed at \(0\); the fourth is witnessed at \(1\) (or \(-1\)). Hence \(H\) is a nontrivial degree-six Hasse–CA polynomial in characteristic seven, even though \(7>6\).

It also has zero-cover \(Y_1=Y_2=0\) in characteristic seven. Indeed,
\[
G_0(t)=(1-t)(1+t)=1-t^2,
\]
while
\[
[t^2]G_1(t)=[t^2](1+t)^4(1+2t)=14=0,
\]
and
\[
[t^2]G_{-1}(t)=[t^2](1-t)^4(1-2t)=14=0
\]
in \(\mathbb F_7\). Thus \(Y_1=0\) from the factor at \(0\), and \(Y_2=0\) from the factors at \(1\) and \(-1\).

This is an exact counterexample to the tempting next step “the contracted characteristic-p CA polynomial must be trivial when \(p>m\).” It is not a characteristic-zero Casas–Alvero counterexample.

It also explains the failure of a naive modular use of the pairwise Pascal-minor inequality. Assign the \(H^{[5]}\)-witness to \(0\) and the \(H^{[4]}\)-witness to \(1\). For these labels, \(m_0=4,m_1=1,\kappa_0=\kappa_1=1\), so the characteristic-zero inequality would read \(7\le6\). Its actual \(2\times2\) Pascal minor is
\[
\begin{pmatrix}
{4\choose0}&{6\choose0}\\
{4\choose4}&{6\choose4}
\end{pmatrix}
=
\begin{pmatrix}1&1\\1&15\end{pmatrix},
\qquad \det=14\equiv0\pmod7.
\]
Therefore the positive characteristic-zero minor cannot simply be reused after reduction.

## 4. The full Appell residue condition also survives this hostile test

Take \(q=7\), \(n=42\), and \(\delta=14\). The residue multiplicity profile \(28,7,7\) contracts to \(H=X^6-X^4\), since
\[
H(X)^7=X^{42}-X^{28}\quad\text{in }\mathbb F_7[X].
\]
Set residue Appell coefficients \(b_0=1\), \(b_{14}=-1\), and \(b_j=0\) for \(1\le j\le13\). Then the entire required sequence through index \(\delta=14\) is
\[
\bar P_k(X)=X^k\quad(1\le k\le13),\qquad
\bar P_{14}(X)=X^{14}-1.
\]
All these polynomials have a root among \(0,1,-1\): choose \(\bar w_k=0\) for \(k\le13\) and \(\bar w_{14}=1\). Moreover \(\bar P_7=X^7\) and \(\bar P_{14}=X^{14}-1=(X^2-1)^7\) agree with the two marked contracted Hasse conditions.

So even the all-index monic Appell root-cover over the residue field, together with the contracted \(H\), is not by itself contradictory. The example is a residue-level model, not a characteristic-zero lift satisfying all CA equations.

The simplest characteristic-zero polynomial with these same normalized coefficients is
\[
f_0(X)=X^{42}-C X^{28},\qquad C={42\choose14}=52\,860\,229\,080.
\]
It reduces to \(H^7\), and for \(1\le k\le13\) the high Hasse derivative \(f_0^{[42-k]}\) vanishes at \(0\). But
\[
f_0^{[28]}(X)=C(X^{14}-1).
\]
The nonzero roots of \(f_0\) satisfy \(X^{14}=C\), while the roots of this derivative satisfy \(X^{14}=1\); \(C\ne1\). Also \(C\equiv15\pmod{49}\), so \(v_7(C-1)=1\). Thus the final \(k=14\) condition fails exactly one p-adic digit beyond the residue model. This is a concrete illustration of the remaining lift problem, not a proof that every possible lift fails.

## 5. What this does and does not achieve

The zero-cover now yields two simultaneous necessary structures at every prime power \(q=p^a\parallel n\):

1. a nontrivial degree-\(n/q\) Hasse–CA polynomial \(H\) in characteristic \(p\), with the q-multiple witnesses marked;
2. an integral normalized Appell sequence \(P_1,\ldots,P_\delta\) whose reductions all have marked roots among the roots of \(H\).

The examples above show that neither the contracted CA condition alone nor the first residue-level Appell root-cover can force a contradiction. In particular, importing the characteristic-zero Pascal inequalities unchanged modulo \(p\) is invalid.

**Redesigned target:** retain the first nonzero p-adic correction to the normalized Appell sequence and to the split roots inside each Frobenius block. The \(f_0\) example shows exactly where the first missed condition sits: the residue equations permit \(P_{14}=X^{14}-1\), but the characteristic-zero lift has a discrepancy \(C-1\) of valuation one. A successful argument must show that all possible correction terms, with their actual root/witness labels, cannot cancel these discrepancies simultaneously. The current repository results do not yet provide that inequality.

The companion script test_frobenius_contraction_marked_witnesses.py independently checks the finite-field derivatives, zero-cover coefficients, Pascal determinant, Appell sequence, and the exact near-miss \(f_0\). No Lean formalization or unrestricted proof is claimed.
