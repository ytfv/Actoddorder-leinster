# A root-moment proof of the prime-plus-one p-adic collapse

**Status:** an independent derivation of the characteristic-\(19\) centroid-simple-root reduction in degree \(20\). It does not solve degree \(20\), and it does not use Jandhyala's Lemma 2.1 or the claimed global multiplicity bound \(M\le 6\).

The argument is stated for every prime \(p\) in degree \(d=p+1\), with \(p=19\), \(d=20\) as the application.

## Theorem (prime-plus-one centroid collapse)

Let \(p\) be prime and let \(f\) be a monic Casas–Alvero polynomial of degree \(d=p+1\) over an algebraically closed field of characteristic zero. Suppose that \(f\) has \(n\ge2\) distinct roots. Let \(c\) be the weighted centroid, so
\[
c=\frac{1}{d}\sum_{i=0}^{n-1}m_i r_i,
\qquad
\sum_i m_i=d.
\]
Then the fixed multiplicity-and-witness system of \(f\) has an algebraic realization over a number field \(K\) and a place \(v\mid p\) with an affine normalization of its roots
\[
\alpha_0=0,\qquad \alpha_1=1,\qquad \alpha_2,\ldots,\alpha_{n-1}
\]
such that every \(\alpha_i\) is \(v\)-integral and
\[
\overline{\alpha_0}=0,\qquad
\overline{\alpha_i}=1\quad (1\le i<n).
\]
In particular, the centroid root in the original polynomial \(f\) is simple: the number-field realization has the same fixed multiplicity tuple, and its centroid multiplicity is therefore the original one.

For \(p=19\), this says that after centering at the order-\(19\) witness and normalizing a root of least \(19\)-adic valuation, the reduction is
\[
\bar f(X)=X(X-1)^{19}=X^{20}-X
\quad\text{in characteristic }19.
\]

## 1. Algebraic realization and valuation normalization

The order-\(p=d-1\) Hasse derivative is
\[
H^{[p]}f(X)=dX-\sum_i m_i r_i.
\]
Its unique root is \(c\). The Casas–Alvero condition makes \(c\) a root of \(f\). Translate \(c\) to zero and relabel that root as \(r_0=0\), with multiplicity \(m_0\). If \(n=2\), the centroid equation would be \(m_1r_1=0\) with \(r_1\ne0\), impossible in characteristic zero. Thus any hypothetical polynomial has \(n\ge3\), and
\[
\sum_{i=0}^{n-1}m_i r_i=0.
\]

We do not assume that the original polynomial has algebraic coefficients or algebraic roots. Fix its multiplicity tuple \((m_i)\) and, for each derivative order used below, fix one root label witnessing its Casas–Alvero condition. The centroid equation and the finitely many Hasse-witness equations are polynomial equations over \(\mathbb Q\) in the root coordinates. Pairwise distinctness is a Zariski-open condition. The resulting finite-type locally closed \(\mathbb Q\)-scheme is nonempty because the hypothetical polynomial supplies a point. A nonempty finite-type scheme over \(\mathbb Q\) has a closed point with finite residue-field extension, so we may choose a solution with coordinates in a number field \(K\). This algebraic solution need not be the original set of roots; it preserves the multiplicities and the chosen witness labels, which is all the reduction needs.

Extend a \(p\)-adic valuation \(v\) to \(K\). Among the \(n-1\) nonzero differences \(r_i-r_0=r_i\), choose one, say \(r_1\), of minimum valuation. Divide every root difference by \(r_1\). The normalized coordinates satisfy
\[
\alpha_0=0,\quad \alpha_1=1,\quad v(\alpha_i)\ge0.
\]
All Hasse-witness equations remain valid under this common scaling, since the relevant root-difference equations are homogeneous. Reduce in the residue field \(\kappa(v)\), which has characteristic \(p\).

This normalization uses only the root coordinates. It does not require the binomial coefficients of \(f\), or a priori the derivative witnesses as separate elements, to be integral.

## 2. Root-difference Hasse equations

For a root \(t=\alpha_j\), let \(\Delta_t\) be the multiset of \(d\) differences \(t-\alpha_i\), with \(m_i\) copies of each difference. The \(m_j\) copies of zero may be included. Let \(e_q(\Delta_t)\) be its \(q\)-th elementary symmetric function. From
\[
f(t+T)=\prod_i(t-\alpha_i+T)^{m_i}
\]
we obtain the exact coefficient identity
\[
H^{[d-q]}f(t)=e_q(\Delta_t).
\]
The multiplicity bound needed here is automatic: because there are \(n\) distinct roots,
\[
m_j\le d-(n-1)=d-n+1.
\]
For \(2\le q\le n-1\), the derivative order \(d-q\) is at least \(d-n+1\), hence at least every root multiplicity. The Casas–Alvero property therefore supplies a root \(t_q\) with
\[
e_q(\Delta_{t_q})=0.
\]

Define the weighted moments
\[
\mu_r=\sum_i m_i\alpha_i^r,\qquad \mu_0=d,\quad \mu_1=0.
\]
For \(t\in\kappa(v)\), the power sums of \(\Delta_t\) are
\[
P_r(t)=\sum_i m_i(t-\alpha_i)^r
      =\sum_{s=0}^r(-1)^s\binom rs t^{r-s}\mu_s.
\]

## 3. Newton descent of the moments

Assume inductively that
\[
\mu_1=\mu_2=\cdots=\mu_{q-1}=0.
\]
Then
\[
P_r(t)=dt^r\quad (r<q),\qquad
P_q(t)=dt^q+(-1)^q\mu_q.
\]
Newton's identity
\[
q e_q=\sum_{r=1}^q(-1)^{r-1}e_{q-r}P_r
\]
and the fact that the first \(q-1\) power sums are those of \(d\) copies of \(t\) give
\[
q\,e_q(\Delta_t)
  =q\binom dq t^q-\mu_q. \tag{1}
\]
This is an exact identity in the residue field.

For \(2\le q\le p-1\), Lucas' theorem (or the identity
\(q\binom{p+1}{q}=(p+1)\binom p{q-1}\)) gives
\[
\binom{p+1}{q}=0\quad\text{in characteristic }p.
\]
Apply (1) at the witness \(t_q\). Since \(e_q(\Delta_{t_q})=0\), it follows that \(\mu_q=0\). Induction yields
\[
\mu_1=\mu_2=\cdots=\mu_{\min(n-1,p-1)}=0.
\]

If \(n=p+1\), one additional moment is needed. In characteristic \(p\), Frobenius gives
\[
\mu_p=\sum_i m_i\alpha_i^p
     =\left(\sum_i m_i\alpha_i\right)^p
     =\mu_1^p=0,
\]
because each integer multiplicity \(m_i\) lies in the prime field. Thus in every case
\[
\mu_r=0\qquad (1\le r\le n-1). \tag{2}
\]

## 4. Vandermonde forces one simple zero cluster

Let \(c_1,\ldots,c_s\) be the distinct nonzero residue classes among
\(\bar\alpha_1,\ldots,\bar\alpha_{n-1}\). Then \(s\le n-1\). Let \(M_j\) be the sum of the original positive integer multiplicities of roots reducing to \(c_j\). Equation (2) gives
\[
\sum_{j=1}^s \overline{M_j}\,c_j^r=0
\qquad (1\le r\le s).
\]
The matrix \((c_j^r)_{1\le r,j\le s}\) has determinant
\[
\left(\prod_{j=1}^s c_j\right)
\left(\prod_{1\le i<j\le s}(c_j-c_i)\right)\ne0.
\]
Therefore every \(\overline{M_j}=0\), so each positive integer \(M_j\) is divisible by \(p\).

At least one nonzero residue class occurs, because \(\alpha_1=1\). The sum of all nonzero-cluster masses is thus a positive multiple of \(p\), at most \(d=p+1\). It must equal \(p\). Hence the zero-residue cluster has total mass \(1\), and the nonzero-cluster masses sum to \(p\). Since each is a positive multiple of \(p\), there is exactly one nonzero cluster. It contains \(\alpha_1=1\), so every non-centroid root reduces to \(1\).

The zero-residue cluster contains the centroid root \(\alpha_0=0\), so its mass being \(1\) proves \(m_0=1\). This proves the theorem.

## Consequences and limits

- The degree-\(20\) centroid-simple-root statement follows without Jandhyala's Lemma 2.1 and without the claimed \(M\le6\) bound.
- More strongly, all \(19\) units of non-centroid multiplicity coalesce in one residue class after the minimum-valuation normalization.
- This is a reduction theorem, not an exclusion: \(X(X-1)^p\) is itself a Casas–Alvero polynomial in characteristic \(p\). The characteristic-zero problem still requires controlling lifts of this exceptional reduction.
- The number-field specialization and valuation extension are argued here but are not yet formalized in Lean. The exact Python regression check covers the Newton identity and the binomial divisibility used in the induction; it is not a substitute for the algebraic and valuation arguments.


### The ramified cluster polynomial and the witness dichotomy

The next step can be expressed without expanding all twenty coefficients. With the notation above, define the monic degree-\(p\) cluster polynomial
\[
G(Y)=\prod_{i=1}^{n-1}(Y-\beta_i)^{m_i}.
\]
The exact change of variables is
\[
f(1+\delta Y)=\delta^p(1+\delta Y)G(Y). \tag{4}
\]
At least two distinct roots of \(G\) remain in the residue algebraic closure: \(\bar\beta_1=0\), and the minimal choice of \(\delta\) ensures that at least one \(\bar\beta_i\ne0\).

For \(q=2,\ldots,n-1\), put \(k=p+1-q\). Choose the already fixed witness for the original Hasse derivative of order \(k\).

- **Non-centroid witness.** If it is \(u=\alpha_j=1+\delta\beta_j\), the Hasse scaling identity applied to (4) gives
  \[
  0=D_X^{[k]}f(1+\delta\beta_j)
   =\delta^{p-k}\left(
     \alpha_jD_Y^{[k]}G(\beta_j)
      +\delta D_Y^{[k-1]}G(\beta_j)\right).
  \]
  Dividing by \(\delta^{p-k}\) and reducing, since \(\bar\alpha_j=1\), yields
  \[
  D_Y^{[k]}\bar G(\bar\beta_j)=0.
  \]
  Thus the corresponding Hasse derivative of the cluster polynomial has a root among its roots.

- **Centroid witness.** If the witness is \(u=0\), then
  \[
  0=D_X^{[k]}f(0)=[X^k]f.
  \]
  In the centered expansion \(f(X)=X^{p+1}+\sum_{j=1}^{p-1}a_jX^j\), this says \(a_k=0\).

Consequently, for every \(k\in\{p+2-n,\ldots,p-1\}\), there is a dichotomy:
\[
\boxed{\quad a_k=0
\quad\text{or}\quad
D^{[k]}\bar G\text{ has a root among the roots of }\bar G.\quad} \tag{5}
\]
This is a labelled statement: the root in the second alternative is the reduction of the original witness label, so witness consistency across derivative orders is retained.

There is a sharp endpoint when \(n=p+1\), i.e. all \(p+1\) characteristic-zero roots are distinct. Then (5) covers every \(k=1,\ldots,p-1\). If **all** these witnesses are non-centroid, every proper Hasse derivative of \(\bar G\) has a root. Write
\[
\bar G(Y)=Y^p+\sum_{j=0}^{p-1}b_jY^j.
\]
In characteristic \(p\), \(D^{[p-1]}\bar G=b_{p-1}\), so the existence of a root forces \(b_{p-1}=0\). Descending on \(k\), once \(b_j=0\) for \(j>k\), the derivative \(D^{[k]}\bar G\) is the constant \(b_k\), because \(\binom pk=0\); hence \(b_k=0\). It follows that
\[
\bar G(Y)=Y^p+b_0=(Y-\gamma)^p
\]
over the algebraic closure. But \(\bar G\) has at least two distinct roots, since \(\bar\beta_1=0\) and some other \(\bar\beta_i\ne0\). Contradiction.

Therefore in the all-simple-root case \(n=20\), at least one of the derivative orders \(1,\ldots,18\) must be witnessed at the centroid. Equivalently, at least one coefficient \(a_k\) with \(1\le k\le18\) vanishes. If the centroid-witness set is empty, the descending argument shows that every \(b_k\) for \(1\le k\le p-1\) vanishes. With a nonempty centroid-witness set, it only forces the coefficients above its largest order to vanish.

If the centroid-witness set is nonempty, let \(k_0\) be its largest order. Descending only proves \(b_k=0\) for \(k>k_0\); below \(k_0\), derivatives can have roots because of the surviving higher-degree terms, so one cannot set each \(b_k\) to zero merely from a non-centroid witness. For \(n<p+1\), only the upper range \(p+2-n\le k\le p-1\) is controlled, and the same descending argument proves \(b_k=0\) only above the largest centroid-witness order in that range. The dichotomy (5), rather than a false claim that \(\bar G\) is a full Casas–Alvero polynomial, is the safe reusable conclusion.

This gives the precise next computational target: enumerate the centroid/non-centroid witness pattern and combine the forced zeros \(a_k=0\) with the cluster-coefficient zeros \(b_k=0\), while retaining the actual witness labels. It may reduce the 38 support-five patterns and the remaining multiplicity profiles, but it has not yet excluded them.

### A second-order ramification obstruction

The first moment/Vandermonde argument has a further consequence. Every prime above an odd \(p\) in the number field realizing the fixed witness system must be ramified.

Write the non-centroid roots as
\[
\alpha_i=1+\delta\beta_i,\qquad i=1,\ldots,n-1,
\]
where \(\delta\) has minimum valuation among the nonzero differences
\(\alpha_i-1\) for \(i\ge2\). Such a difference exists because \(n\ge3\); the fixed root \(\alpha_1=1\) has difference zero. Then every \(\beta_i\) is integral and at least one is a unit. Put
\[
S=\sum_{i>0}m_i\beta_i,\qquad
T=\sum_{i>0}m_i\beta_i^2.
\]
Since the non-centroid multiplicities sum to \(p\), the exact centroid equation gives
\[
p+\delta S=0. \tag{3}
\]
Let \(t=v(\delta)\ge1\) and \(e=v(p)\), the ramification index for the integer-normalized discrete valuation.

The order-\((p-1)\) Hasse derivative has a common root, say \(u\). Its root-difference equation is \(e_2(\Delta_u)=0\).

* If \(u=0\), the centroid, then
  \[
  e_2(\Delta_0)=-\frac12\sum_{i>0}m_i\alpha_i^2
  =\frac12(p-\delta^2T).
  \]
  Thus \(\delta^2T=p\). Since \(T\) is integral, \(2t\le e\).

* If \(u=\alpha_j\ne0\), then \(\Delta_u\) consists of one copy of \(\alpha_j\) and the differences \(\delta(\beta_j-\beta_i)\), repeated \(m_i\) times. Using \(\sum_i m_i\alpha_i=0\),
  \[
  2e_2(\Delta_{\alpha_j})
  =p(p+2)\alpha_j^2
   -\delta^2\sum_{i>0}m_i(\beta_j-\beta_i)^2.
  \]
  Since \(p\) is odd, \(p+2\) is a unit; \(\alpha_j\) is also a unit. The vanishing of \(e_2\) therefore implies
  \[
  v(p)=2t+
  v\!\left(\sum_{i>0}m_i(\beta_j-\beta_i)^2\right)\ge2t.
  \]

In either case,
\[
e=v(p)\ge2t\ge2.
\]
For \(p=19\), **the algebraic witness system has no unramified place above \(19\)**. This is a genuine extra restriction on a hypothetical degree-20 counterexample and explains why the simple substitution \(\alpha_i=1+19x_i\) cannot be assumed: any algebraic realization must already lie in a ramified extension, and the correction scale \(\delta\) may have valuation strictly below \(v(19)\).

The argument does not yet contradict the existence of a ramified lift. It identifies the next precise target: exploit the order-\((p-1)\) equation together with the higher Hasse equations in the \(\delta\)-adic filtration.

### Ramification warning for the next lift

The conclusion \(\bar\alpha_i=1\) means only \(\alpha_i-1\in\mathfrak m_v\). It does **not** in general imply \(\alpha_i-1\in p\mathcal O_v\): if the prime above \(p\) is ramified, \(v(p)>v(\pi)\) for a uniformizer \(\pi\). Thus the tempting substitution \(\alpha_i=1+p x_i\) need not leave the \(x_i\) integral. With the correct scale \(\pi\), the centroid equation becomes \(\sum_i m_i x_i=-p/\pi\), whose residue may be zero. Consequently one cannot yet infer that the degree-\(p\) correction polynomial is Casas–Alvero and obtain a contradiction. Any higher-order lift must handle the ramification index and possible centroid witnesses explicitly.

