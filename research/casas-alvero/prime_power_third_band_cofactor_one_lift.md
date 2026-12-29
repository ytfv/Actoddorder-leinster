# Third-band prime-power exclusion when the cofactor is \(1\bmod p\)

**Status (29 December 2026).** Exact all-degree characteristic-zero lift obstruction, uniform in the number of distinct roots. It closes the \(N\equiv1\pmod p\) branch of the interval \(2q\le\delta<3q\) for odd \(p\). It is a stronger necessary deficiency bound, not a proof of the unrestricted Casas–Alvero conjecture.

Let \(f\) be a hypothetical nontrivial monic Casas–Alvero polynomial of degree \(n\), with maximum root multiplicity \(M=n-\delta\). Fix an exact prime-power divisor
\[
q=p^a\parallel n,\qquad N=n/q,
\]
where \(p\) is odd, and assume
\[
N\equiv1\pmod p.
\]
The case \(N=1\) is already impossible by the prime-power lower bound \(\delta\ge q=n\), so a hypothetical counterexample has \(N>1\) and hence \(N\ge p+1\). Then
\[
\boxed{\delta\ge3q.}\tag{1}
\]
The proof combines the prime-power Frobenius quotient, the deficiency-two quotient classification, and the exact root/derivative equations at the same two marked witnesses \(w_q,w_{2q}\). The already recorded critical-witness coefficient-lift theorem, critical_witness_coefficient_lift.md, gives \(\delta\ge2q\) for every exact prime-power divisor, so only the interval \(2q\le\delta<3q\) remains to be excluded here.

## 1. The quotient forces the two-residue-root model

Suppose, for a contradiction, that
\[
2q\le\delta<3q.\tag{2}
\]
The prime-power quotient theorem in frobenius_cluster_witness_descent.md supplies a nonmonomial Hasse–Casas–Alvero polynomial \(F\in\overline{\mathbb F}_p[X]\) of degree \(N\), with
\[
X^{N-L}\mid F,\qquad 1\le\delta(F)\le L,
\qquad L=\lfloor\delta/q\rfloor\le2.
\]
Thus \(\delta(F)\) is either one or two.

The deficiency-two classification in prime_power_quotient_deficiency_two.md rules out \(\delta(F)=2\) when \(N\equiv1\pmod p\): in odd characteristic its necessary residue set is
\[
\{2,-1\}\cup\{x:x^2-2x-1=0\},
\]
which does not contain \(1\). Consequently \(\delta(F)=1\).

The quotient has a root of multiplicity at least \(N-2\) at zero. Since its maximum multiplicity is \(N-1\), and \(N\ge p+1\ge4\), that maximum must occur at zero. Therefore, for some \(\beta\ne0\),
\[
F(X)=X^{N-1}(X-\beta).\tag{3}
\]
The marked Frobenius descent says that the residue of the original witness \(w_q\) is a common root of \(F\) and \(F^{[N-1]}\). But
\[
F^{[N-1]}(X)=NX-\beta,
\]
whose unique root is \(\beta/N\equiv\beta\pmod p\). Thus \(w_q\) reduces to \(\beta\), and in particular is a \(p\)-adic unit.

Translate a maximum-multiplicity root to zero, and rescale by the actual unit \(w_q\), so that \(w_q=1\). This keeps all roots integral and makes the two root residues exactly \(0,1\). The reduction of \(f\) is
\[
\bar f(X)=X^{n-q}(X-1)^q.\tag{4}
\]
The rescaling is by the actual witness, not merely its residue; hence \(f(1)=0\) and \(f^{[n-q]}(1)=0\) hold exactly in characteristic zero.

## 2. Binomial-normalized coefficients and the two exact equations

Write
\[
f(X)=\sum_{i=0}^{\delta}\binom ni b_iX^{n-i}
=X^{n-\delta}\sum_{i=0}^{\delta}\binom ni b_iX^{\delta-i},
\qquad b_0=1.\tag{5}
\]
All \(b_i\) are \(p\)-adic integers. Indeed, for each \(1\le i\le\delta\), choose a common root \(w_i\) of \(f\) and \(f^{[n-i]}\). The exact normalized Hasse equation is
\[
\sum_{j=0}^{i}\binom ij b_jw_i^{\,i-j}=0,
\]
so
\[
b_i=-\sum_{j=0}^{i-1}\binom ij b_jw_i^{\,i-j}.\tag{6}
\]
All witnesses are roots of \(f\), hence integral in the normalization. Induction gives the claimed integrality.

At \(w_q=1\), equation (6) and Lucas' theorem give
\[
\boxed{\bar b_q=-1,}\tag{7}
\]
because \(\binom qi\equiv0\pmod p\) for \(0<i<q\).

The two exact equations at the same point \(1\) are
\[
\sum_{i=0}^{\delta}\binom ni b_i=0
\quad\text{and}\quad
\sum_{i=0}^{q}\binom qi b_i=0.
\]
The first is \(f(1)=0\); the second is \(f^{[n-q]}(1)=0\), after division by the nonzero scalar \(\binom nq\). Subtracting \(\binom nq\) times the second from the first gives
\[
\boxed{
\binom nq-1=
\sum_{i=1}^{q-1}\binom ni
 \left(1-\binom{n-i}{q-i}\right)b_i
+\sum_{i=q+1}^{\delta}\binom ni b_i.
}\tag{8}
\]
The \(i=q\) term cancels exactly.

## 3. The \(p\)-adic coefficient budget below \(3q\)

Put
\[
e=v_p(N-1)\ge1,\qquad U=N-1,\qquad u=U/p^e\in\mathbb Z_p^\times.
\]
We record the binomial estimates needed in (8).

First,
\[
\binom{qN}{q}
=N\prod_{h=1}^{q-1}\left(1+\frac{q(N-1)}h\right)
\equiv N\pmod{p^{e+1}},
\tag{9}
\]
because \(v_p(qU/h)=a+e-v_p(h)\ge e+1\) for \(h<q\). Hence
\[
v_p\left(\binom nq-1\right)=e,\qquad
p^{-e}\left(\binom nq-1\right)\equiv u\pmod p.
\tag{10}
\]

Also, since \(q\) is odd,
\[
\binom{qU}{q}
=U\prod_{h=1}^{q-1}\left(-1+\frac{qU}{h}\right)
\equiv U\pmod{p^{e+1}},
\tag{11}
\]
where \(q-1\) is even and every correction \(qU/h\) has valuation at least \(e+1\).

Using
\[
\binom nq\binom{n-q}{q}
=\binom n{2q}\binom{2q}{q},
\qquad
\binom{2q}{q}\equiv2\pmod p
\tag{12}
\]
(Lucas, with \(p\) odd), equations (9) and (11) imply
\[
v_p\binom n{2q}=e,\qquad
p^{-e}\binom n{2q}\equiv \frac{u}{2}\pmod p.
\tag{13}
\]
In particular,
\[
\boxed{\frac{\binom nq-1}{\binom n{2q}}\equiv2\pmod p.}\tag{14}
\]

Every other coefficient in the two sums of (8) has valuation at least \(e+1\), apart from the \(i=2q\) term:

- If \(1\le i<q\), then
  \[
  \binom{n-i}{q-i}
  =\binom{qU+(q-i)}{q-i}
  =\prod_{h=1}^{q-i}\left(1+\frac{qU}{h}\right)
  \equiv1\pmod{p^{e+1}}.
  \]
  Thus the corresponding multiplier in (8) is divisible by \(p^{e+1}\).

- If \(i=q+s\), \(1\le s<q\), then
  \[
  \binom n{q+s}\binom{q+s}{q}
  =\binom nq\binom{qU}{s}.
  \]
  Both \(\binom nq\) and \(\binom{q+s}{q}\) are \(p\)-adic units by Lucas, while
  \[
  v_p\binom{qU}{s}\ge v_p(qU)-v_p(s)
  =a+e-v_p(s)\ge e+1.
  \]
  So \(v_p\binom n{q+s}\ge e+1\).

- If \(i=2q+s\), \(1\le s<q\), then
  \[
  \binom n{2q+s}\binom{2q+s}{2q}
  =\binom n{2q}\binom{q(N-2)}s.
  \]
  Here \(\binom{2q+s}{2q}\) is a \(p\)-adic unit by Lucas, and \(N-2\) is a \(p\)-adic unit because \(N\equiv1\pmod p\). Therefore
  \[
  v_p\binom{q(N-2)}s\ge a-v_p(s)\ge1,
  \]
  and (13) gives \(v_p\binom n{2q+s}\ge e+1\).

Because \(\delta<3q\), these cases cover every index in (8) other than \(i=2q\). Since the \(b_i\) are integral, reducing (8) modulo \(p^{e+1}\) yields
\[
\binom n{2q}b_{2q}\equiv\binom nq-1\pmod{p^{e+1}}.
\]
By (14),
\[
\boxed{\bar b_{2q}=2\in\mathbb F_p.}\tag{15}
\]

## 4. The second marked witness forces the incompatible value

Since \(2q\le\delta\), choose the original marked witness \(w_{2q}\), a common root of \(f\) and \(f^{[n-2q]}\). Its residue is a root of (4), hence
\[
\bar w_{2q}\in\{0,1\}.
\tag{16}
\]
The exact recurrence (6) at \(i=2q\) is
\[
b_{2q}=-\sum_{j=0}^{2q-1}\binom{2q}{j}b_jw_{2q}^{\,2q-j}.
\]
Since \(p\) is odd, Lucas' theorem says that among \(0\le j<2q\), the only nonzero coefficients \(\binom{2q}{j}\pmod p\) occur at \(j=0,q\), with
\[
\binom{2q}{q}\equiv2\pmod p.
\]
Using (7), reduction gives
\[
\bar b_{2q}
=-\bar w_{2q}^{\,2q}
+2\bar w_{2q}^{\,q}.
\]
For either possible residue in (16), the right side is respectively \(0\) or \(1\). Therefore
\[
\boxed{\bar b_{2q}\in\{0,1\},}
\tag{17}
\]
contradicting (15), since \(p\) is odd.

This proves (1).

## 5. Combined prime-power restriction and scope

Combine (1) with the deficiency-two quotient classification. For odd \(p\), define
\[
E_p=\{1,2,-1\}\cup\{x\in\mathbb F_p:x^2-2x-1=0\}.
\]
The existing quotient result already gives \(\delta\ge3q\) when \(N\bmod p\notin E_p\). The present lift argument gives the missing \(N\equiv1\pmod p\) case. Thus a hypothetical counterexample with
\[
2q\le\delta<3q
\]
can occur only if
\[
\boxed{N\bmod p\in
\{2,-1\}\cup\{x:x^2-2x-1=0\}.}
\]
This is a restriction on the cofactor of **every** odd-prime exact power \(q=p^{v_p(n)}\) of \(n\), not a bound involving the number of distinct roots.

The proof uses the exact equations at the same marked witnesses and the full precision of the \(p\)-adic coefficients. It does not assume that the order-\(2q\) witness lies in the light cluster: the contradiction comes from the fact that its residue can only be \(0\) or \(1\), while the lift equation forces the coefficient residue \(2\).

**Remaining gap.** The exceptional residues \(2,-1\), and the roots of \(x^2-2x-1\) are not eliminated here. In those cases the prime-to-\(p\) quotient can genuinely have deficiency two, and its residue roots can split into two light classes or coalesce. The exact \(q+2\) marker-shadow example in prime_power_deficiency_q_plus_two_marker_shadow.md warns against assigning a valuation separately to each extra root. The next step must control the elementary symmetric functions of the full light-cluster multiset using the simultaneous marked equations, not a rootwise valuation guess.

No upper bound \(\delta<q_{\max}\), no assertion that some \(Y_k\ne0\) for all configurations, and no unrestricted Casas–Alvero proof is claimed. The quotient/classification inputs are written in the repository but this synthesis has not yet been Lean-formalized.
