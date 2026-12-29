# Exact \(q+2\) marker shadow: why the rootwise valuation step fails

**Status:** Exact algebraic/p-adic model, not a Casas--Alvero counterexample. It disproves a tempting extension of the \(q+1\) lift argument: when the large cluster has two extra root occurrences, the equation \(g_{q,\beta}=0\) need not force each extra root to have valuation \(v_p(m-1)\).

## Construction

Take
\[
f(X)=X^{23}(X^2+5X-60)(X-1)^5\in\mathbb Q[X].
\]
Its distinct roots and multiplicities are
\[
\alpha=0\ (23),\qquad
\gamma_\pm=\frac{-5\pm\sqrt{265}}2\ (1\text{ each}),\qquad
\beta=1\ (5).
\]
The degree is \(n=30\), the maximum multiplicity is \(M=23\), and
\[
\delta=7=q+2,\qquad q=5=5^1\parallel30,\qquad
m=n/q=6,\quad u=m-1=5,\quad b=v_5(u)=1.
\]
The weighted root sum is
\[
23\alpha+\gamma_++\gamma_-+5\beta=0-5+5=0.
\]
Thus \(\alpha=0\) is the centroid root and \(g_{1,\alpha}=0\), so \(Y_1=0\).

## The exact order-\(q\) marker

At the root \(\beta=1\),
\[
\begin{aligned}
G_\beta(T)
&=(1+T)^{23}(1+(1-\gamma_+)T)(1+(1-\gamma_-)T)\\
&=(1+T)^{23}(1+7T-54T^2)\\
&=(1+T)^{25}+5T(1+T)^{24}-60T^2(1+T)^{23}.
\end{aligned}
\]
Consequently
\[
\begin{aligned}
g_{5,\beta}
&=\binom{23}{5}+7\binom{23}{4}-54\binom{23}{3}\\
&=33649+7\cdot8855-54\cdot1771\\
&=0.
\end{aligned}
\]
Hence \(Y_5=0\) as well.

## The p-adic cluster data

Work over an algebraic closure of \(\mathbb Q_5\), with \(v_5(5)=1\). Since
\[
v_5(265)=1,
\]
we have
\[
v_5(\sqrt{265})=\frac12,\qquad
v_5(\gamma_+)=v_5(\gamma_-)=v_5(\gamma_+-\gamma_-)=\frac12.
\]
Every cross difference between \(\{0,\gamma_+,\gamma_-\}\) and \(\{1\}\) is a unit. The root diameter is therefore \(1\).

For \(n=30,p=5\), the cluster threshold in padic_cluster_depths.md is
\[
\lambda_1=
\min_{\substack{1\le j<30\\5\nmid j}}
\frac{1-v_5(j)}{30-j}
=\frac1{29}.
\]
Thus the two clusters at this depth are
\[
A=\{0,\gamma_+,\gamma_-\},\quad \text{mass }25;
\qquad
B=\{1\},\quad \text{mass }5.
\]
Both masses are divisible by \(q=5\), exactly as required by the two-block cluster theorem. The two extra occurrences in \(A\) have valuation \(1/2\), strictly smaller than \(b=1\).

In terms of the elementary symmetric functions of the two extra roots,
\[
e_1=\gamma_++\gamma_-=-5,\qquad
e_2=\gamma_+\gamma_-=-60,
\]
we have
\[
v_5(e_1)=v_5(e_2)=1,
\]
although each individual root has valuation \(1/2\). The order-five marker is cancelled by contributions from both \(e_1\) and \(e_2\):
\[
\binom{25}{5}+5\binom{24}{4}-60\binom{23}{3}=0.
\]
This is the precise cancellation absent when there is only one extra root occurrence.

## This is not a CA counterexample

The failure is only of the proposed rootwise valuation inference. In fact \(Y_2\ne0\). Direct coefficient calculations give
\[
g_{2,\alpha}=-75,\qquad g_{2,\beta}=360,
\]
and, for \(x\in\{\gamma_+,\gamma_-\}\), using \(x^2+5x-60=0\),
\[
g_{2,x}=-75(29x-347)\ne0.
\]
The last inequality holds because \(x\) is irrational, whereas \(347/29\) is rational. Therefore every factor in
\[
Y_2=g_{2,\alpha}g_{2,\beta}g_{2,\gamma_+}g_{2,\gamma_-}
\]
is nonzero. In particular, the full zero-cover condition \(Y_1=\cdots=Y_7=0\) fails.

## What this forces the general attack to retain

For \(\delta=q+1\), the large cluster has one extra root occurrence. The single equation \(g_{q,\beta}=0\) then pins that root to valuation \(b\), and the next coefficient has a unique lowest-valuation term at every root label.

For \(\delta=q+2\), that conclusion is false even with:
- the exact two-block p-adic masses \(qu=25\) and \(q=5\);
- the centroid root condition \(Y_1=0\);
- an actual marked order-\(q\) zero \(g_{q,\beta}=0\);
- algebraic roots and an exact root-diameter normalization.

A valid extension must control the *elementary symmetric coefficients of the whole extra-root multiset*, not infer a valuation for each extra root separately. It must then use the additional marked equations \(Y_{q+1},\ldots,Y_{q+s}\), while allowing their witnesses to move among distinct labels in the two clusters. The example is an exact countermodel to the rootwise inference, not to the Casas--Alvero conjecture.


## Exact expansion for a general excess mass \(s<q\)

The cancellation mechanism has an exact form. In the general two-block case, list the \(s\) extra root occurrences in \(A\setminus\{\alpha\}\) as a multiset
\[
\Gamma=(\gamma_1,\ldots,\gamma_s),
\]
so repeated entries encode multiplicity. Put \(e_j=e_j(\Gamma)\), with \(e_0=1\), and retain
\[
H_\beta(T)=\sum_{t=0}^{q-m_\beta}h_tT^t.
\]
Since \(M=qu-s\) and
\[
\prod_{\ell=1}^s(1+(\beta-\gamma_\ell)T)
=\sum_{j=0}^s(-1)^j e_jT^j(1+\beta T)^{s-j},
\]
we obtain the exact identity
\[
G_\beta(T)
=H_\beta(T)\sum_{j=0}^s(-1)^j e_jT^j(1+\beta T)^{qu-j}.
\tag{1}
\]
Consequently, with binomial coefficients outside their usual range interpreted as zero,
\[
g_{k,\beta}
=\sum_{t=0}^{q-m_\beta}h_t
 \sum_{j=0}^s(-1)^j e_j
 \binom{qu-j}{k-t-j}\beta^{k-t-j}.
\tag{2}
\]

For the marked order \(k=q\), the \(t=0,j=0\) term has valuation \(b=v_p(u)\). For \(1\le j\le s<q\), Lucas's theorem gives
\[
\binom{qu-j}{q-j}\equiv1\pmod p,
\]
because the lowest \(a\) base-\(p\) digits of \(qu-j\) are exactly those of \(q-j\). Thus the \(t=0,j\ge1\) terms are unit multiples of the elementary symmetric coefficients \(e_j\); the \(t\ge1\) terms are the within-\(B\) corrections, with \(v(h_t)>0\).

For \(s=1\), there is only one extra-root coefficient \(e_1=\gamma\), which is why the order-\(q\) marker pins its valuation exactly. For \(s=2\), the marker can involve both \(e_1\) and \(e_2\) at the same valuation, as the displayed degree-30 example shows. Formula (2) is the appropriate starting point for a higher-order argument: it preserves the whole excess-root polynomial and the within-block corrections, rather than replacing them by individual root valuations.


## A first symmetric-moment dichotomy

The exact expansion gives a useful conditional strengthening for every \(s<q\), not just \(s=2\). Let
\[
x=\min_{1\le \ell\le s}v(\gamma_\ell),
\qquad b=v_p(u)>0,
\]
and assume \(g_{q,\beta}=0\) at a root \(\beta\in B\), as above. If
\[
x>\frac b2,
\]
then
\[
\boxed{v(e_1)=b,\qquad
\overline{e_1/p^b}=\overline{u/p^b}\,\bar\beta.}
\tag{3}
\]
Here \(e_1=\sum_\ell\gamma_\ell\) is the first elementary symmetric coefficient of the excess-root multiset.

**Proof.** For \(j\ge2\), every summand in \(e_j\) is a product of \(j\) excess roots, so
\[
v(e_j)\ge jx>b.
\tag{4}
\]
In (2) at \(k=q\), the \(t=0,j=0\) term has valuation exactly \(b\). The \(t=0,j=1\) term is a unit times \(e_1\), because
\(\binom{qu-1}{q-1}\equiv1\pmod p\). Every \(t=0,j\ge2\) term has valuation \(>b\) by (4).

For \(t\ge1,j=0\), the binomial coefficient is \(\binom{qu}{q-t}\), whose valuation is at least \(b+1\), since \(1\le q-t<q\); also \(v(h_t)>0\). For \(t\ge1,j=1\), the term has valuation strictly greater than \(v(e_1)\), because \(h_t\) has positive valuation and the remaining factors are integral. For \(t\ge1,j\ge2\), (4) again makes the term's valuation \(>b\).

If \(v(e_1)<b\), the \(t=0,j=1\) term is therefore the unique term of least valuation in \(g_{q,\beta}\). If \(v(e_1)>b\), the \(t=0,j=0\) term is uniquely least. Both contradict \(g_{q,\beta}=0\); hence \(v(e_1)=b\). Dividing (2) by \(p^b\) and reducing modulo the maximal ideal now leaves just the \(t=0,j=0,1\) terms. The exact binomial residues
\[
\overline{\binom{qu}{q}/p^b}=\overline{u/p^b},
\qquad
\overline{\binom{qu-1}{q-1}}=1
\]
give the second assertion of (3). \(\square\)

Thus the excess-root problem has a genuine dichotomy:
\[
\boxed{\min_\ell v(\gamma_\ell)\le b/2
\quad\text{or}\quad
v(e_1)=b\text{ with the prescribed first-lift residue}.}
\]
The degree-30 shadow above lies exactly on the first branch: \(x=b/2\), and \(e_1,e_2\) both have valuation \(b\). The lemma does not control the low-depth branch, nor does the first symmetric moment alone imply a contradiction. To continue, one needs higher equations that control the successive \(e_j\) when several excess roots lie at depth at most \(b/2\).
