# Ghosh Hypothesis L: exact homogeneous obstruction audit

Date: 2026-12-29

## Scope

This note audits the family in Ghosh, *A conditional proof of the Casas-Alvero conjecture*, arXiv:2501.09272v3, §5.1, Theorem 5.2, in the notation used in the current research question. It is not a proof of Hypothesis L and does not claim a counterexample.

Fix n >= 4, a word j=(j_1,...,j_{n-1}), and an unused label u. Set z_{j_1}=z_u=0 and let y denote the remaining q=n-2 coordinates. For i=2,...,n-1 put d_i=n-i and
[
 E_i(y)=e_{d_i}((z_k-z_{j_i})_{k=1}^n),qquad
 F_i(y)=e_{d_i+1}((z_k-z_{j_i})_{k=1}^n).
]
Then E_i and F_i are homogeneous of degrees d_i and d_i+1. Define H_i=F_i-z_{j_i}E_i. The family in the question is
[
 Q_{i,c}=E_i+c_iH_i.
]

## Exact equivalence

The following are equivalent:

1. The homogeneous forms E_2,...,E_{n-1} have no common zero in C^q other than 0.
2. There are A,B,epsilon>0 such that ||Q_c(y)|| >= A||y||^B for ||y||<epsilon and dist(c,G_n)<epsilon.
3. In some such neighborhood, Q_c(y)=0 implies y=0.

Moreover, in (2) one can take B=q. In fact the estimate holds uniformly for c in any fixed compact subset of C^q, with the radius allowed to depend on that compact set.

### (1) implies (2), with B=q

Let S^{2q-1} be the unit sphere and set
[
 m_0=min_{||w||=1}||(E_i(w))_{i=2}^{n-1}||>0.
]
For a compact K subset C^q put
[
 M_K=max_{cin K,,||w||=1}||(c_iH_i(w))_{i=2}^{n-1}||.
]
For y=r w, 0<r<1, homogeneity gives
[
 Q_{i,c}(rw)=r^{d_i}(E_i(w)+r c_iH_i(w)).
]
Since d_i<=q, r^{d_i}>=r^q. Choose R_K<=1 with R_K M_K<=m_0/2. Then
[
 ||Q_c(rw)||ge r^q(m_0-rM_K)ge (m_0/2)r^q.
]
A compact neighborhood of the finite grid G_n gives the required uniform estimate.

### (3) implies (1): exact nonzero arc from a homogeneous zero

Suppose instead that p != 0 and E_i(p)=0 for every i. The omitted coordinates remain zero. By homogeneity rescale p so that one remaining coordinate p_{k_0}=1.

Write zeta_k=z_k(p), alpha_i=zeta_{j_i}, and
[
 phi_t(x)=rac{(1-t)x}{1-tx},qquad
 eta_k(t)=phi_t(zeta_k),qquad y(t)=teta(t).
]
The omitted coordinates stay zero, while eta_{k_0}(t)=1. Thus y(t) is nonzero for t != 0 and tends to zero.

For each i and 0<=r<=i define
[
 A_{i,r}=e_{d_i+r}((zeta_k-alpha_i)_{k=1}^n).
]
We have A_{i,0}=E_i(p)=0 and A_{i,i}=0, the latter because the entry indexed by j_i is zero.

If some A_{i,r} is nonzero, let s_i be the least r in {1,...,i-1} with A_{i,r} != 0. Set
[
 H_i(t)=sum_{r=s_i}^{i-1}(-t)^{r-s_i}
 {d_i+rchoose d_i}(1-talpha_i)^{i-r}A_{i,r},
]
[
 J_i(t)=sum_{r=s_i}^{i-1}(-t)^{r-s_i}
 {d_i+rchoose d_i+1}(1-talpha_i)^{i-r}A_{i,r}.
]
The elementary-symmetric Möbius identity (Ghosh, Lemma 5.1) gives
[
 E_i(eta(t))=(-t)^{s_i}
 rac{(1-t)^{d_i}}{(1-talpha_i)^{d_i}D_p(t)}H_i(t),
]
[
 H_i(eta(t))=(-t)^{s_i-1}
 rac{(1-t)^{d_i+1}}{(1-talpha_i)^{d_i+1}D_p(t)}
 (J_i(t)+alpha_i tH_i(t)),
]
where D_p(t)=prod_k(1-t zeta_k), and the H_i on the left denotes the previously defined homogeneous polynomial (not the auxiliary one-variable polynomial H_i(t); the displayed distinction is by argument).

Both auxiliary polynomials have nonzero constant terms. Consequently the holomorphic coefficient
[
 c_i(t)=rac{1-talpha_i}{1-t}
 rac{H_i(t)}{J_i(t)+alpha_i tH_i(t)}
]
is defined near zero and
[
 c_i(0)=rac{{d_i+s_ichoose d_i}}{{d_i+s_ichoose d_i+1}}
       =rac{d_i+1}{s_i}in
 left{rac{n+1-i}{r}:1le rle i-1ight}.
]
Substitution in the two identities gives
[
 E_i(eta(t))+t c_i(t)H_i(eta(t))=0.
]

If every A_{i,r} is zero, the same Möbius identity gives E_i(eta(t))=H_i(eta(t))=0 identically; in this case choose c_i(t)=d_i+1, the grid value corresponding to r=1.

Doing this independently for every i yields a holomorphic vector c(t) with c(0) in G_n and
[
 Q_{i,c(t)}(y(t))=t^{d_i}
 [E_i(eta(t))+t c_i(t)H_i(eta(t))]=0
]
for every i. Since eta_{k_0}(t)=1, the k_0-coordinate of y(t) is t, so this is a nonzero analytic arc of common zeros approaching (y,c)=(0,c(0)).

Therefore (3) rules out every nonzero common zero of the E_i. This proves the equivalence.

## What this does and does not settle

The premise that Q_{1} (meaning c_i=1 for all i) has an isolated zero is not used in the equivalence above. It is an additional hypothesis in Hypothesis L. The arc constructed from a nonzero homogeneous zero generally approaches a grid point c(0), not the all-ones vector. Thus isolatedness at c=1 does not, by itself, contradict this arc.

Accordingly, proving Hypothesis L under its stated premise is exactly the task of proving that, for every relevant (n,j,u), isolatedness of Q_{1} forces
[
 V(E_2,ldots,E_{n-1})={0}.
]
That implication is the unresolved mathematical step. It must not be inferred from generic regularity, a finite computation, or the ordinary Łojasiewicz inequality at c=1.

The equivalence above is already present as Theorem 5.2 of arXiv:2501.09272v3. This repository note records the proof in the present notation as an audit checkpoint, not as a new theorem or a solution of Casas-Alvero.
