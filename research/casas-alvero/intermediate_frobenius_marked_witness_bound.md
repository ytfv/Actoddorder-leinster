# Intermediate Frobenius sparsity for every marked derivative index

**Status:** exact p-adic necessary condition, independent of the number of distinct characteristic-zero roots. It extends the marked residue-block bound from indices divisible by the full prime power \(q=p^a\parallel n\) to every index \(k\le\delta\). It does not yet yield an unconditional contradiction.

## 1. Setup and integral normalized coefficients

Let \(f\) be a hypothetical monic characteristic-zero Casas--Alvero polynomial of degree \(n\), maximum root multiplicity \(M\), and deficiency \(\delta=n-M\). Fix a prime \(p\mid n\), write \(q=p^a\parallel n\), and algebraize the finite root/witness incidence pattern over a number field before embedding it in a finite extension of \(\mathbb Q_p\).

Translate a maximum-multiplicity root to \(0\), then scale so every root is integral and some nonzero root is a unit. Choose one actual root witness \(w_j\) for each high complementary index \(1\le j\le\delta\). All \(w_j\) are integral because they are roots of \(f\).

Write
\[
f(X)=\sum_{j=0}^{\delta}\binom nj b_jX^{n-j},\qquad b_0=1.
\]
The exact Hasse-derivative identity is
\[
H_{n-k}f(X)=\binom nk F_k(X),\qquad
F_k(X):=\sum_{j=0}^{k}\binom kj b_jX^{k-j}.
\tag{1}
\]
The selected witness satisfies \(F_k(w_k)=0\). The resulting triangular recurrence is
\[
b_k=-\sum_{j=0}^{k-1}\binom kj b_jw_k^{k-j}.
\tag{2}
\]
Induction gives \(b_j\in\mathcal O\) for every \(j\le\delta\). This is the binomial-normalized recurrence already used in the branch; no division by \(\binom nk\) in the valuation ring is required, since (1) is an exact characteristic-zero identity and \(F_k\) itself has integral coefficients.

## 2. Frobenius factorization at an arbitrary index

Fix \(1\le k\le\delta\), and write
\[
k=p^e u,\qquad e=v_p(k),\quad p\nmid u.
\]
For \(j\) not divisible by \(p^e\), Lucas's theorem gives
\[
p\mid\binom{k}{j}.
\]
Reducing \(F_k\) modulo the maximal ideal therefore removes every term except those with \(j=p^er\):
\[
\overline{F_k}(X)
=\sum_{r=0}^{u}
 \overline{\binom{k}{p^er}b_{p^er}}\,
 X^{p^e(u-r)}
=G_{p,k}(X^{p^e}),
\tag{3}
\]
where
\[
G_{p,k}(Z):=
\sum_{r=0}^{u}
 \overline{\binom{k}{p^er}b_{p^er}}\,
 Z^{u-r}\in\kappa[Z].
\]
The polynomial \(G_{p,k}\) is monic of degree exactly \(u\), since its leading coefficient is \(\binom{k}{0}b_0=1\). No formula for the other surviving binomial coefficients is needed.

The residue field \(\kappa\) is a field, so \(x\mapsto x^{p^e}\) is injective. Hence \(\overline{F_k}\) has at most \(u\) distinct roots in \(\kappa\), and the selected witness \(w_k\) reduces to one of at most
\[
\boxed{\rho_p(k)=k/p^{v_p(k)}}
\]
possible residue values.

By the branch's p-adic cluster theorem, every ordinary residue block has total root multiplicity divisible by \(q=p^a\): choose a sufficiently small positive cluster depth below every positive root-separation valuation and below the established \(q\)-cluster threshold. Thus:

**Intermediate marked-block theorem.** For every \(1\le k\le\delta\), the actual selected witness label for \(H_{n-k}f\) lies, at the chosen place above \(p\), in one of at most \(\rho_p(k)\) ordinary residue blocks, and every such block has total multiplicity divisible by \(p^a\).

In particular, if \(k\) is a power of \(p\), its selected witness lies in a unique \(p^a\)-divisible residue block. More generally, indices with a large \(p\)-adic valuation have a small candidate-block set, even when they are not multiples of \(q\).

## 3. Same-label constraints across primes

Let \(p^a\parallel n\) and \(s^b\parallel n\) for distinct primes \(p,s\). The characteristic-zero witness choice is made once, so for each fixed index \(k\le\delta\) it is the **same root label** \(i_k\) at every place. The preceding theorem imposes both conditions:
\[
i_k\in\bigcup_{B\in\mathcal B_p(k)}B,\quad
|\mathcal B_p(k)|\le \frac{k}{p^{v_p(k)}},
\]
and
\[
i_k\in\bigcup_{C\in\mathcal B_s(k)}C,\quad
|\mathcal B_s(k)|\le \frac{k}{s^{v_s(k)}}.
\]
The blocks are from different non-Archimedean partitions; no canonical identification of the two partitions is asserted. The constraint is on the same marked root label, not on a freely reselected witness.

A particularly relevant common index, when it is within the deficiency range, is
\[
k=p^{a-1}s^{b-1}\le\delta.
\]
At the \(p\)-adic place, this witness is in at most \(s^{b-1}\) \(p^a\)-mass blocks; at the \(s\)-adic place, it is in at most \(p^{a-1}\) \(s^b\)-mass blocks. This supplies a cross-prime marked incidence below \(n\), even when \(p^a s^b=n\) and the older full-prime-power indices have no common index below \(\delta<n\).

This is an additional restriction, not yet an incompatibility: different local partitions can have nonempty intersections, and their block masses alone do not control which exact characteristic-zero label lies in that intersection.

## 4. Sharpness and remaining obstacle

The bound \(\rho_p(k)\) cannot be improved from the degree argument alone. For \(u\) prime to \(p\), a polynomial \(Z^u-c\) with \(c\ne0\) has \(u\) distinct roots over the algebraic closure, and its Frobenius pullback \(X^{p^eu}-c\) has exactly those \(u\) distinct roots. Thus one needs more than the fact that the reduced normalized derivative is a polynomial in \(X^{p^e}\).

The next target is to couple (3) for several indices \(k\) through the shared coefficients \(b_j\), the exact recurrence (2), and the different prime-adic cluster partitions. Merely counting candidate blocks at one index cannot prove a contradiction. This note does not claim a new degree bound, exclusion of growing root counts, or a resolution of the unrestricted conjecture.

## 5. Formalization status

The coefficient recurrence and its integrality mechanism are present in the existing normalized Hasse-coefficient formalization. The new polynomial factorization (3) is a direct Lucas consequence but has not yet been added as a Lean theorem here. No formal verification is claimed for the cross-prime compatibility step.
