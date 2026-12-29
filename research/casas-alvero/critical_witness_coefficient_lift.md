# Critical-witness coefficient lift: a strengthened p-adic deficiency bound

**Status (29 December 2026).** Exact characteristic-zero lift obstruction, uniform in the number of distinct roots. It strengthens the prime-power lower bound on the deficiency, but it is not an upper bound for \(\delta\) and does not solve the unrestricted Casas–Alvero conjecture. The proof uses the Frobenius quotient and p-adic cluster statements already recorded in this directory; those dependencies are written proofs, not yet assembled into one Lean theorem.

Let \(f\) be a hypothetical nontrivial monic Casas–Alvero polynomial of degree \(n\), with maximum root multiplicity \(M\) and deficiency \(\delta=n-M\). Fix a prime power
\[
q=p^a\parallel n,\qquad N=n/q.
\]
A nontrivial candidate has \(N\ge2\): if \(n=q\), the established p-adic lower bound \(q\le\delta\) contradicts \(\delta<n\). Put
\[
s=v_p(N-1).
\]
Then the following bound holds:
\[
\boxed{\displaystyle
\delta\ge q+p^{\max(0,a-s)}.}
\tag{1}
\]
In particular, every full prime-power divisor \(q=p^{v_p(n)}\) satisfies the *strict* inequality \(\delta>q\). The refinement is strongest when \(v_p(N-1)\) is small.

## 1. Reduction to the exceptional two-cluster case

If \(\delta\ge2q\), (1) is immediate because \(p^{\max(0,a-s)}\le p^a=q\).

Suppose instead that
\[
q\le\delta<2q.
\tag{2}
\]
The lower inequality is the existing p-adic prime-power bound. Apply [frobenius_cluster_witness_descent.md](frobenius_cluster_witness_descent.md). Its characteristic-\(p\) quotient has degree \(N\), is nontrivial Hasse–Casas–Alvero, and has deficiency \(\delta_p\) with \(q\delta_p\le\delta\). Thus \(\delta_p=1\). A degree-\(N\) Hasse–CA polynomial of deficiency one has two roots with multiplicities \(N-1,1\); its order-\((N-1)\) Hasse derivative has its unique root at the centroid. Since \(p\nmid N\), that centroid can be a root only when
\[
N\equiv1\pmod p.
\]
Consequently \(s\ge1\).

The p-adic normalization in the quotient theorem therefore has exactly two residue classes, of original total multiplicities \(q(N-1)\) and \(q\). Normalize the first class to residue \(0\) and the second to residue \(1\). The reduced polynomial is
\[
\bar f(X)=X^{q(N-1)}(X-1)^q.
\tag{3}
\]
The quotient centroid is the light root, so **every** original witness for the derivative of order \(n-q\), in particular a chosen witness \(w=w_q\), reduces to \(1\). Hence \(w\) is a p-adic unit.

This is the only place where the two-cluster hypothesis is used. The remainder is an exact lift calculation.

## 2. The exact critical-witness identity

Translate the maximum-multiplicity root to \(0\), as in (3), and write the binomial-normalized expansion
\[
f(X)=X^{n-\delta}Q(X),\qquad
Q(X)=\sum_{i=0}^{\delta}\binom ni b_iX^{\delta-i},\qquad b_0=1.
\tag{4}
\]
All \(b_i\) are p-adic integers. Indeed, for each \(1\le i\le\delta\), choose a root witness \(w_i\) for the Hasse derivative of order \(n-i\). Its normalized equation is
\[
b_i=-\sum_{j=0}^{i-1}\binom ij b_jw_i^{i-j}.
\tag{5}
\]
All witnesses are roots and hence integral in the chosen normalization; (5) gives integrality inductively. The factor \(X^{n-\delta}\) gives the coefficient cutoff in (4).

At the critical index \(q\), the witness \(w=w_q\) is a common root of \(f\) and its Hasse derivative of order \(n-q\). Since \(w\) is a unit, the polynomial equation gives
\[
0=Q(w)=\sum_{i=0}^{\delta}\binom ni b_iw^{\delta-i}.
\tag{6}
\]
The Hasse-derivative equation, using
\[
\binom ni\binom{n-i}{n-q}
=\binom nq\binom qi,
\]
gives
\[
0=\sum_{i=0}^{q}\binom qi b_iw^{q-i}.
\tag{7}
\]
Multiply (7) by \(\binom nq w^{\delta-q}\) and subtract it from (6). The terms with index \(i=q\) cancel. For \(1\le i<q\), use
\[
\binom nq\binom qi=\binom ni\binom{n-i}{q-i}.
\]
The resulting identity is
\[
\boxed{
\left(\binom nq-1\right)w^\delta
=
\sum_{i=1}^{q-1}\binom ni
\left(1-\binom{n-i}{q-i}\right)b_iw^{\delta-i}
+
\sum_{i=q+1}^{\delta}\binom ni b_iw^{\delta-i}.
}
\tag{8}
\]
Every exponent in (8) is nonnegative, and every power of \(w\) has valuation zero. No truncation or approximation is used.

## 3. The valuation gap

We use three elementary binomial estimates.

**Lemma 1.**
\[
v_p\left(\binom{qN}{q}-1\right)=s.
\tag{9}
\]
Indeed,
\[
\binom{qN}{q}
=N\prod_{h=1}^{q-1}\left(1+\frac{q(N-1)}h\right).
\]
For every \(1\le h<q=p^a\), one has \(v_p(h)\le a-1\), so every correction factor differs from \(1\) by an element of valuation at least \(s+1\). The product is therefore \(1+\varepsilon\) with \(v_p(\varepsilon)\ge s+1\). Since \(p\nmid N\),
\[
\binom{qN}{q}-1=(N-1)+N\varepsilon
\]
has valuation exactly \(s\).

**Lemma 2.** For \(1\le i<q\),
\[
v_p\left(1-\binom{n-i}{q-i}\right)\ge s+1.
\tag{10}
\]
Use
\[
\binom{q(N-1)+(q-i)}{q-i}
=\prod_{h=1}^{q-i}\left(1+\frac{q(N-1)}h\right);
\]
again every denominator \(h\) is smaller than \(q\).

**Lemma 3.** For \(1\le r<q\),
\[
v_p\binom n{q+r}\ge a-v_p(r).
\tag{11}
\]
This follows from
\[
\binom nj=\frac nj\binom{n-1}{j-1}
\]
and \(v_p(q+r)=v_p(r)\) for \(0<r<q\).

Now suppose first that \(1\le s<a\), and assume for contradiction that
\[
\delta-q<p^{a-s}.
\tag{12}
\]
Every summand in the first sum on the right of (8) has valuation at least
\[
(a-v_p(i))+(s+1)\ge s+2,
\]
because \(v_p(i)\le a-1\) for \(i<q\). In the second sum write \(i=q+r\). By (12), \(r<p^{a-s}\), so \(v_p(r)\le a-s-1\); Lemma 3 shows that every such summand has valuation at least \(s+1\). Since the \(b_i\) are integral and \(w\) is a unit, the entire right side of (8) has valuation at least \(s+1\).

But Lemma 1 says that the left side of (8) has valuation exactly \(s\), a contradiction. Hence
\[
\delta-q\ge p^{a-s}\qquad(1\le s<a).
\]

If \(s\ge a\), assume instead \(\delta=q\). The second sum in (8) is empty, while every term in the first sum has valuation at least \(s+2\), contradicting Lemma 1. Thus \(\delta\ge q+1\).

Together with the already-settled case \(s=0\) (where the quotient theorem gives \(\delta\ge2q\)), this proves (1).

## 4. Consequences and scope

For the important family \(n=3\cdot2^a\), take \(p=2\), \(q=2^a\), \(N=3\), and \(s=v_2(2)=1\). Every hypothetical nontrivial CA polynomial in this degree must satisfy
\[
\boxed{\delta\ge 2^a+2^{a-1}=3\cdot2^{a-1}.}
\]
For example, the bound is \(\delta\ge12\) in degree \(24\), rather than merely \(\delta\ge8\).

Other examples:
\[
\begin{array}{c|c|c|c}
n & (p,q,N) & s=v_p(N-1) & \text{forced }\delta\\
\hline
12&(2,4,3)&1&\delta\ge6\\
36&(3,9,4)&1&\delta\ge12\\
30&(5,5,6)&1&\delta\ge6\\
105&(7,7,15)&1&\delta\ge8
\end{array}
\]
The inequality holds separately for every exact prime-power factor \(p^{v_p(n)}\) of \(n\), so the strongest such lower bound may be taken over all primes dividing \(n\).

The new ingredient is (8): it compares the *same marked witness* in its root equation and its critical Hasse-derivative equation. It is not a binary-only descent-number argument, and it is independent of the number \(r\) of distinct roots.

**What it does not do.** It is still a lower bound on \(\delta\), whereas the tensor-observability mechanism gives an upper bound depending on the number of interior root labels. The latter grows rapidly with that number, and no uniform upper bound in unbounded \(r\) follows. The result therefore narrows the hypothetical profiles and closes the \(\delta=q\) boundary, but it does not prove that some \(Y_k\ne0\), does not derive \(\delta<q_{\max}\), and does not solve the unrestricted conjecture. The two-cluster quotient dependency and this coefficient-lift theorem have not yet been assembled in Lean; no CI or formal verification is claimed.
