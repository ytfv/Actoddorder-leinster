# The difference test and the missing unipotent in Kourovka 19.79

Research note, 30 December 2026. The construction below is an argument on paper. The [Lean file](../Springer/Rigidity.lean) checks the matrix identities in Section 3 and the finite transfer statements of Sections 4–5. Sections 6–9 give local approximation and higher-dimensional transfer results on paper. The construction is a counterexample to an intermediate implication only. It does not settle Springer's question.

Write $S=\mathrm{SL}_2(\mathbb Q)$, $\chi(X)=\operatorname{tr}X$ and
$$
D_X(Y)=\chi(XY)-\chi(Y)=\operatorname{tr}((X-I)Y).
$$
The [finite pair criterion](springer-1979-finite-pair.md) asks for one pair in the two-dimensional image satisfying $\chi(X)=2$ and $D_X(Y)=1$. It is tempting to get there by strengthening additive generation of the difference sets to actual attainment of the desired rational values.

## 1. Even simultaneous attainment need not supply the first equation

**Theorem.** Fix any place $v$ of $\mathbb Q$, real or finite. There is a subgroup $H\le S$ with the following properties.

* For every $X\in H\setminus\{I\}$ and every $b\in\mathbb Q$, infinitely many $Y\in H$ satisfy $D_X(Y)=b$.
* The diagonal projection of $H$ is dense in the product of $\mathrm{SL}_2(\mathbb Q_w)$ over any finite collection of places $w\ne v$.
* No nonidentity element of $H$ has trace $2$ or $-2$. The projection to the exceptional factor at $v$ is discrete.
* The group is free of countably infinite rank. Its natural complex representation is irreducible. It has many nontrivial characters and finite quotients.

In particular, choosing a finite $v$ gives real density. Choosing the real $v$ gives simultaneous density in every finite collection of finite completions. For either choice the same group realizes all the rational differences, including arbitrarily large denominators at the exceptional place when $v$ is finite. Its traces are unbounded at every finite place, since bounded traces there would bound the difference sets.

## 2. The projective construction

Put $k=\mathbb Q_v$ and $P=\mathbb P^1(k)$. At each finite stage we use finitely many generators and their inverses, written as letters $s$. Assign each letter a closed domain $B_s$ in $P$, a nondegenerate proper closed arc for the real circle and a projective ball for a finite place. The balls are both closed and open. Require the domains to be pairwise disjoint, leave a nonempty open gap $D=P\setminus\bigcup_s B_s$, and satisfy
$$
s(P\setminus\operatorname{int}B_{s^{-1}})=B_s.
$$
Start with no letters. Fix two distinct points $o_1,o_2$ of $P$ and any compatible metric. Keep both points in the gap and make every domain have diameter less than one third of their distance. This is possible at every addition as shown below.

For the moment let $K$ be a finite-stage group. A nonempty reduced word sends $D$ into its first letter's domain. This proves freeness and shows that the translates of $D$ are disjoint. The entire union is discrete at $v$. Every nonempty reduced word sends $o_1,o_2$ into one domain of diameter smaller than a third of their original distance, which precludes a neighborhood of the identity. A nonempty cyclically reduced word sends a point of $D$ under positive and negative powers into two disjoint closed domains. A scalar cannot do that. Over the reals a nonscalar determinant-one matrix of trace $\pm2$ has positive and negative projective iterates converging to the same fixed point, except at that point, where they are constant. At a finite place $p$, the $2p^j$-th powers of such a matrix tend to the identity by the formula for powers of a square-zero perturbation. Conjugating a word to a cyclically reduced one proves the trace assertion.

**Density of the translates of the gap.** The open set $\Omega=\bigcup_{g\in K}gD$ is dense in $P$. Here are details to include the case of a real circle. A point outside $\Omega$ and outside the countable orbit of the domain boundaries can be decoded by applying the inverse of the letter whose domain contains it, and repeating. It lies in nested cylinders
$$
B_{s_1}\supset s_1B_{s_2}\supset s_1s_2 B_{s_3}\supset\cdots,
\qquad s_{j+1}\ne s_j^{-1}.
$$
For any allowed pair $s,t$, the set $sB_t$ is a proper subset of the interior of $B_s$, since the domains are disjoint and the gap is nonempty.

At a finite place these cylinders shrink to a point. In coordinates taking the first ball to $\mathbb Z_p$, each subsequent projective ball inside it is an ordinary $p$-adic ball. Indeed a fractional linear map with pole outside a ball scales all distances on that ball by the same constant, by the difference formula for fractional linear maps, and its inverse gives surjectivity onto the resulting ball. A strict inclusion reduces the diameter by at least a factor of $p$.

Over the reals give each open arc its projective interval metric. On $(a,b)$ this is the path metric with density $1/(x-a)+1/(b-x)$ in a bounded affine coordinate. It is invariant under projective coordinate changes by the cross-ratio formula. The inclusion of a compactly contained subinterval $(c,d)$ into $(a,b)$ is a strict contraction in these metrics. The ratio of the larger interval's density to the smaller one's is pointwise less than one and tends to zero at $c,d$. Since there are finitely many allowed pairs, there is a common contraction factor less than one. The subarcs $sB_t$ have bounded diameter in the interiors of $B_s$. Iterating proves shrinking of the cylinders also in this case.

Each cylinder meets $\Omega$, since it contains the matching word translate of $D$. Any putative open set disjoint from $\Omega$ contains a point avoiding the countably many boundary points and hence contains a sufficiently small cylinder, a contradiction.

**Adding a letter.** Suppose projective actions of rational matrices $g_j$ of determinant one converge uniformly off neighborhoods of $r$ to a constant $l$, with $r,l$ distinct and in $D$, both avoiding $o_1,o_2$. Choose a small closed domain $B_-$ around $r$ inside $D$ avoiding $l$. For large $j$, the paired domain $B_+=g_j(P\setminus\operatorname{int}B_-)$ lies in an arbitrarily small neighborhood of $l$ inside $D$. These give the new inverse and forward domains. They satisfy both pairing identities and can be made small enough to maintain the two-point and diameter conditions. The required convergence holds whenever scalar rescalings of the matrices converge to a rank-one matrix with image $l$ and kernel $r$, by compactness off a neighborhood of the kernel.

## 3. Hitting a prescribed difference

Fix $X\ne I$ in the current group $K$ and $b\in\mathbb Q$. Write $A=X-I$ and $d=\det A=2-\chi(X)\ne0$. The projective action of $A$ is different from that of every element of $K$. Indeed Cayley–Hamilton gives
$$
A^2=-dX.
$$
If $A=cZ$ for some $Z\in K$ and $c\in k^\times$, then $c^2=d$ and $Z^2=-X$, which would put $-I$ in $K$.

By density of $\Omega$ there is a nonempty open set of lines $L$ for which $L,AL\in\Omega$. On a smaller nonempty open set choose fixed $k_1,k_2\in K$ so that $k_1L$ and $k_2AL$ both lie in $D$. They can be made distinct, since coincidence holds at at most two points by the preceding paragraph. Exclude the finitely many further choices for which either image equals $o_1$ or $o_2$. The line $L$ can then be chosen rational.

Choose a rational invertible matrix $P_0$ with first column on the line $AL$. For $t\in\mathbb Q^\times$ set
$$
Y_t=A^{-1}P_0
\begin{pmatrix}b&t\\ -d/t&0\end{pmatrix}P_0^{-1}.
$$
This gives $\det Y_t=1$ and $\operatorname{tr}(AY_t)=b$. As $|t|_v\to\infty$, the matrices $t^{-1}Y_t$ tend to $A^{-1}P_0 E_{12} P_0^{-1}$, whose image is $L$ and whose kernel is $AL$. Thus $k_1Y_t k_2^{-1}$ can be added as a new free generator by the previous paragraph. The enlarged group contains $Y_t$, and $Y_t\notin K$ by freeness.

We also impose the density requirements. For any finite set of places away from $v$ and prescribed nonempty open target sets in their groups, first choose a local matrix at $v$ with the required pairing property by taking a large diagonal dilation in a basis of two suitable lines in $D$. This condition holds in an open neighborhood by compactness of the complement of the inverse domain. We can meet that neighborhood and all the other targets by a rational matrix. Indeed on the dense chart $a\ne0$ of determinant-one matrices one can approximate the three entries $a,b,c$ independently by weak approximation, using $(1+bc)/a$ as the last entry. The chart is dense since a small row addition removes a zero top-left entry. The new rational matrix is added as a free generator.

There are countably many basic open targets. Enumerate them, and enumerate the rationals. In round $n$ meet the next open target, then address all nonempty reduced words of length at most $n$ in the first $n$ available generators and all of the first $n$ rationals. There are finitely many tasks in that round, using the initial list for the round. Every word and target value is therefore addressed at arbitrarily late rounds. The witnesses are distinct because they are new at their respective stages. This proves the first three assertions and freeness. Its natural complex representation is irreducible, since otherwise this nonabelian free group would be conjugate into the solvable group of upper triangular matrices. Mapping one free generator to $-1$ and the others to $1$ gives a nontrivial character.

## 4. What the full hypothesis adds

Here is the finite restriction checked by `Springer.Rigidity.finite_rigidity`. Let $\rho$ be the irreducible two-dimensional representation of a group satisfying the original hypothesis. For **every** finite $T\subset G$ there is a finite set of pairs $E\subset G\times G$ such that any function $F:M_2(\mathbb C)\to M_2(\mathbb C)$ satisfying
$$
F(I)=I,\qquad F(\rho(gk))=F(\rho(g))F(\rho(k))\quad ((g,k)\in E)
$$
has one of two trace patterns on all of $T$. Either all the traces are $2$, or all agree with those of $\rho$. The function need not be multiplicative elsewhere.

To see this, fix $x,y\in G$. Impose the identity and multiplication equations for all pairs, with four unknowns per matrix in the image. Adjoin an unknown $z$ with
$$
z\big(\operatorname{tr}F(\rho(x))-2\big)
\big(\operatorname{tr}F(\rho(y))-\operatorname{tr}\rho(y)\big)=1.
$$
This is inconsistent. An irreducible representation has the prescribed character, and a reducible one has a common invariant line with trivial character, hence trace two by determinant one. The prescribed trace is rational. If the ideal generated by the equations in a complex polynomial ring were proper, a maximal quotient field would have cardinality exactly the continuum, since there are at most continuum many variables and the constants embed. Its algebraic closure is isomorphic as a field to $\mathbb C$ by the classification of uncountable algebraically closed fields. That isomorphism fixes rationals, which is all the equations need. This would give a forbidden solution. Thus one lies in the ideal, witnessed by finitely many equations. Take the union for $(x,y)\in T^2$ to get the simultaneous assertion.

For the free group constructed above the assertion fails already on one free generator. Assign it $\operatorname{diag}(m,1/m)$ for an integer $m>1$ with $m+1/m$ different from its given trace. Assign every other generator the identity. This defines a homomorphism on the whole subgroup and hence a function on the image, extendible arbitrarily to all other matrices.

The distinction matters for the open problem. Even realizing every rational difference infinitely often does not by itself force a nonidentity trace-two matrix. The simultaneous finite-relations restriction rules out the examples here. Whether the original representation hypothesis forces such a matrix in general remains unresolved in this argument.

## 5. A transfer theorem with no second trace equation

Let $T\subset G$ be finite, and let $W_F(w)$ denote the ordered product of the matrices $F(\rho(x))$ for the successive letters $x$ of a word $w$ over $T$. Write $\bar w$ for the product in $G$. One can include inverse letters in $T$. A trial $F$ passes $E$ if it satisfies the finite multiplication conditions of Section 4, including the identity condition.

**Theorem.** There is a finite $E\subset G^2$ such that for every trial passing $E$, and every word over $T$ of arbitrary length,
$$
 W_F(w)\ne I,\quad \operatorname{tr}W_F(w)=2
 \quad\Longrightarrow\quad
 \rho(\bar w)\ne I,\quad \operatorname{tr}\rho(\bar w)=2.
$$
The same $E$ works regardless of the trial or word. This is `Springer.Rigidity.unipotent_transfer` in the [Lean file](../Springer/Rigidity.lean).

**Proof.** Three points are needed.

1. Given a finite alphabet $A$, the alternatives of Section 4 can be made simultaneous on *all words*. Include all products of up to nine letters in the finite set used there, and the multiplication tests needed to evaluate these words exactly. Take $\theta$ to be the trivial two-dimensional representation or $\rho$, according to the branch obtained. In $M_2(\mathbb C)^2$ let $V_j$ be the span of pairs $(W_F(w),\theta(\bar w))$ for $|w|\le j$. These nested spaces have dimension at most eight. Once $V_j=V_{j+1}$, left multiplication by each letter pair preserves $V_j$. Thus the difference of the traces vanishes on the span for every length.

2. Perfectness allows one to force the constant-trace branch to be trivial on a prescribed finite alphabet. Express each prescribed letter as a product of commutators. Enlarge the alphabet to include their factors and inverse letters and include finite multiplication tests evaluating the expressions and inverses. For matrices $X,Y$ with the five traces of $X,Y,X^2,Y^2,XY$ equal to two, $X$ and $Y$ commute. Indeed the square traces force both determinants to be one. If $X\ne I$, put it into upper unitriangular form with nonzero upper-right entry. The product trace forces the lower-left entry of $Y$ to vanish, so $Y$ is upper unitriangular too. Hence the commutator products are identities. Applying step 1 to the enlarged alphabet proves that either the marked generators are all sent to $I$ or every word in them has the true trace. The Lean proof uses eventual multiplication on finite sets to handle the same argument without choosing expressions.

3. There exist $x,y,z$ with $\chi(\rho(xyz))\ne\chi(\rho(yxz))$. Otherwise the subgroup
$$
 N=\{g:\chi(\rho(ga))=\chi(\rho(a))\ \text{for all }a\}
$$
contains every commutator by exchanging the first two letters. Perfectness gives $N=G$, forcing the irreducible character to be constantly two, a contradiction. Apply steps 1 and 2 using $T$ enlarged by $x,y,z$. The trivial branch cannot give the asserted input. In the other branch let $X,Y,Z$ be the three trial matrices. The difference $\operatorname{tr}(XYZ)-\operatorname{tr}(YXZ)$ is the determinant of the three rows
$$
 (B_{11}-B_{22},B_{12},B_{21}),\qquad B=X,Y,Z.
$$
It is nonzero, so $I,X,Y,Z$ span the matrix algebra. If $\rho(\bar w)=I$, the traces for $w,wx,wy,wz$ give $\operatorname{tr}((W_F(w)-I)B)=0$ on this basis. The trace pairing is nondegenerate, so $W_F(w)=I$. This proves the implication.

**Exact quantifiers.** The theorem gives the following equivalence, checked as `unipotent_iff_finite_tests`.
$$
\begin{aligned}
 &\exists g\in G:\quad\rho(g)\ne I,\quad\chi(\rho(g))=2\\
 {}\iff{}&
 \exists T\text{ finite}\quad\forall E\text{ finite}\quad
 \exists F\text{ passing }E,\ \exists w\in T^*:
 W_F(w)\ne I,\quad\chi(W_F(w))=2.
\end{aligned}
$$
The forward implication uses the identity trial and a one-letter word. The reverse implication uses the particular $E$ in the theorem. This argument supplies the finite test but does not supply its witness.

Two other results in the same file are `quotient_iff_word_tests`, which uses two words and trace difference one, and `quotient_iff_near_tests`, which allows arbitrarily small errors for a *fixed* pair of elements. In the latter assertion the finite trace alternatives for the pair and their product suffice. Error less than one in the difference equation rules out the constant branch. The two true discrepancies are then bounded by every positive real number.

## 6. Simultaneous approximation and the denominator obstruction

This section is a proof on paper. It addresses the existence side of Section 5. Write $\mathcal V$ for the places of $\mathbb Q$ including the real place. Assume $H\le S$ is dense at each individual place. Write $G_v=\mathrm{SL}_2(\mathbb Q_v)$, $K_p=\mathrm{SL}_2(\mathbb Z_p)$ at finite places and $K_\infty=G_\infty$. For $P\subseteq\mathcal V$, closure in $G_P=\prod_{v\in P}G_v$ uses the ordinary product topology.

**Theorem.** For every integer $m\ge1$ and fixed finite set $A$ of places there is one finite symmetric $T\subset H$ such that
$$
 \overline{\langle T\rangle}^{\,G_P}\ \supseteq\ \prod_{v\in P}K_v
$$
simultaneously for every nonempty finite $P$ with $|P\setminus A|\le m$ for which the projection of $H$ to $G_P$ is nondiscrete.

In particular **the same alphabet** approximates $U(1)$ at each individual place. For larger sets one must check joint nondiscreteness. Individual density alone is insufficient justification for joint density.

**Step 1. A finite set for a prescribed nondiscrete projection.** Fix such a $P$. For the real place, take two elements of $H$ generating a real-dense subgroup. One can take an elliptic element of trace in $(0,1)$ and its conjugate by an element moving its fixed point in the upper half-plane. The first has infinite order since rational traces of finite-order elements are integers. Its powers are dense in a rotation group, and the two rotation groups about distinct points generate a dense subgroup. Indeed their infinitesimal generators and bracket span $\mathfrak{sl}_2(\mathbb R)$, as one sees by moving the two points to $i$ and $ri$ with $r>1$. Include these two elements even if $\infty\notin P$, so that the resulting group is Zariski dense.

Put
$$
 N=H\cap\bigcap_{p\in P,\ p<\infty}\{g\in K_p:g\equiv I\bmod p^2\}.
$$
This subgroup is commensurated by $H$ since the local conditions are compact open. When $\infty\in P$, its real projection is nondiscrete by the assumption on $P$. Its real closure is all of $G_\infty$. Indeed its nonzero Lie algebra is invariant under conjugation by $H$, since passing to finite index does not change the Lie algebra of a closure. Real density and simplicity of $\mathfrak{sl}_2(\mathbb R)$ give the assertion. Choose $e\in N$ elliptic with trace in $(0,1)$ in this case. If $\infty\notin P$, nondiscreteness gives $e\ne I$ in $N$ and the principal congruence subgroups used here are torsion free. Include $e$ among the generators.

For each finite $p\in P$, include an element $d_p\in H$ hyperbolic over $\mathbb Q_p$ with neither eigenline preserved by $e$. Such choices form a nonempty open set, by choosing two lines away from the at most two eigenlines of $e$ and distinct reciprocal eigenvalues of unequal norm. Use density of $H$ at $p$.

In the joint closure the powers of $e$ give an element supported on just $p$, with component $e$ there. Choose exponents tending to $1$ in $\mathbb Z_p$ and to zero in the other indicated $\mathbb Z_q$. Powers extend continuously in the exponent on these congruence groups. If a real coordinate is present, at each level choose the exponent in the required arithmetic progression with real power as close to $I$ as desired, by irrational rotation. The same reasoning, taking exponents tending to zero at every finite place in $P$, gives the full real rotation group supported on the real factor. Its conjugates by the real-dense pair give the full real factor.

For clarity, at $p$ write $d_p=\mathrm{diag}(\lambda,\lambda^{-1})$ in an eigenbasis, $\lambda=p^{-a}u$ with $a>0$ and $u$ a unit. Put $B=\log e$ in the same basis. The logarithm converges in the original integral coordinates since $e\equiv I\bmod p^2$. Both off-diagonal entries of $B$ are nonzero since $\exp B=e$ preserves neither eigenline. Conjugate $e^{p^{2an}}$ by $d_p^n$ and take a subsequence along which $u^{2n}$ converges. The expansion
$$
 e^{p^{2an}}=I+p^{2an}B+O_p(p^{-4an})
$$
uses the $p$-adic norm for the error. Conjugation amplifies the error by at most $p^{2an}$ and leaves a nontrivial upper shear in the limit. Conjugating by $d_p^{-n}$ gives a lower shear. Integral powers and further diagonal conjugations give the closed full upper and lower root groups, so the projection contains the whole $p$ factor supported there. This proves density on $P$ of a finitely generated group $\Gamma_P\le H$.

**Step 2. One subgroup works outside a finite exceptional set.** By [Matthews–Vaserstein–Weisfeiler strong approximation, Theorem 3.1(2) in Rapinchuk's survey](https://archive.birs.ca/files/2013/13w5019/files/Rapinchuk-StrongApproximation.pdf#page=18), there is a finite set $B_P$ of primes, disjoint from $P$, such that $\Gamma_P$ is integral outside $P\cup B_P$ and dense jointly in the product $C$ of all $K_q$ for primes $q\notin P\cup B_P$. We may also put the real place in the exceptional set if it is outside $P$.

The joint closure $L\le G_P\times C$ contains $G_P\times\{1\}$. Its projection onto $G_P$ is closed by compactness of $C$, hence surjective. For each open normal subgroup $D$ of $C$, the image of $L\cap(G_P\times D)$ is a normal subgroup of finite index in $G_P$. There are no nontrivial finite quotients of $G_P$ since it is generated by divisible additive root groups. Thus every element of $G_P$ has a lift into $L$ with second coordinate in $D$ for every $D$. Compactness gives a lift with second coordinate $1$. Density in $C$ now gives $L=G_P\times C$. For $P=\varnothing$ start with the real-dense pair and use strong approximation alone.

**Step 3. Choose a single alphabet.** Start with every subset $P$ of $A$ having nondiscrete projection, and also the empty subset. At a node $P$, retain the finite generators from step 2. If $|P\setminus A|<m$, make a child $P\cup\{v\}$ for each $v\in B_P\setminus A$ with nondiscrete projection on that union. The trees are finite. Take all retained generators and inverses for $T$.

To verify the assertion for a target $R$, start at $P=R\cap A$. A nonempty subset of a nondiscrete projection is nondiscrete, by injectivity of each rational projection. If $R$ avoids $B_P$, step 2 suffices. Otherwise add a place in $R\cap B_P$. It is outside $A$ and the corresponding child exists. At most $m$ additions suffice.

**Where exactness is lost.** Let $S(T)$ consist of the finite primes at which some letter is nonintegral. For any word $w$ on $T$, the rational number $c=\chi(\bar w)-2$ is integral outside $S(T)$. Consequently
$$
 \lvert c\rvert_\infty\prod_{p\in S(T)}\lvert c\rvert_p<1
 \quad\Longrightarrow\quad c=0
$$
by the product formula. If the real upper-right entry of $\bar w$ is near $1$, this gives a nonidentity unipotent. Entrywise approximation to $U(1)$ at the real place and every prime of $S(T)$ by the same words would in fact force $U(1)$ itself by applying the formula to entries of $\bar w-U(1)$.

Thus if $H$ has no nonidentity unipotent, for every $T$ supplied by the theorem, $P=\{\infty\}\cup S(T)$ must have discrete $H$-projection or satisfy $|P\setminus A|>m$. In particular, when every finite projection is nondiscrete, taking $A$ to contain the real place forces more than $m$ new denominator primes outside $A$. Raising $m$ and choosing another alphabet does not resolve this dependence. The all-dimensional hypothesis gives the exact transfer in Section 5. Here we have produced arbitrarily good local approximations with a single finite alphabet for each given bound, but no simultaneous product-formula inequality for that alphabet. This is the unresolved implication.

## 7. Two generators per omitted set when all finite projections are nondiscrete

Suppose, in addition, that $H$ has nondiscrete projection to every nonempty finite product. Step 1 above then gives joint density on every such product. In this case a stronger construction gives a quantitative version of Section 6.

**Claim.** For every finite set $A$ of places and $m\ge1$ there are $m+1$ pairs $x_i,y_i$ in $H$ and pairwise disjoint nonempty finite sets $B_i$ of primes outside $A$ such that
$$
 \overline{\langle x_i,y_i\rangle}^{\,G_{\mathcal V\setminus B_i}}
 =
 \mathrm{SL}_2(\mathbb R)\times\prod_{p\notin B_i}\mathrm{SL}_2(\mathbb Z_p).
$$
Here each pair is integral outside its own $B_i$. Consequently $2m+2$ generators, with inverses allowed, suffice for Section 6. In fact any set of places avoiding one $B_i$ works, whether finite or infinite.

**Proof.** At each step put all earlier $B_j$ and all finite places of $A$ in a finite set $P$. By joint density select $x,y$ as follows.

* In the real factor $x$ is elliptic of trace in $(0,1)$ and $y$ moves its fixed point. The subgroup is real dense by using $x$ and $yxy^{-1}$.
* At each $p\in P$ the two matrices are congruent modulo $p^3$ to the elementary upper and lower shears of parameter one, respectively.

The two shears generate $\mathrm{SL}_2(\mathbb Z/p^k)$ for every $k$. Integral powers supply every parameter, and elimination over the local ring uses only elementary matrices. In particular the chosen pair generates modulo $p^3$. For $k\ge2$, the $p$-th power of $I+p^k B$ is $I+p^{k+1}B$ modulo $p^{k+2}$, also for $p=2$. Thus the entire kernel layer at level $k$ gives the entire next layer. These layers identify with traceless matrices modulo $p$ by taking the coefficient of $p^k$; the upper, lower and diagonal directions lift by shears and $\mathrm{diag}(1+p^k,(1+p^k)^{-1})$. This proves local density in each $K_p$ for $p\in P$.

For joint density in $\prod_{p\in P}K_p$, the prescribed shear pair generates modulo the product of the $p^3$ by Chinese remaindering its powers. If the current simultaneous moduli are $p^{k_p}$ with $k_p\ge3$, choose a word equal at the chosen $p$ to a desired element of the layer $k_p-1$ modulo $p^{k_p}$ and equal to the identity at all other current moduli. Its $p$-th power supplies the desired correction at level $k_p$ while preserving the other moduli. Increase one exponent at a time. This proves joint density.

Choose a cofinite good product $D$ on which the projection is full by strong approximation, disjoint from $P$, discarding all primes $\le 5$ from $D$. Enlarge the finite omitted set outside $P$ so that every remaining $q$ is larger than all primes in $P$. The closure in $D\times\prod_{p\in P}K_p$ is a closed subdirect product. The two factors have no common nontrivial finite continuous quotient. Indeed every nontrivial finite quotient has a simple quotient, and a finite simple continuous quotient of a profinite product comes from a factor. For $q>5$, $K_q$ is perfect by the elementary shear generators and their commutators with $\mathrm{diag}(2,1/2)$. Its only nontrivial finite simple continuous quotient is $\mathrm{PSL}_2(\mathbb F_q)$ by the pro-$q$ kernel and simplicity of that projective group. No prime $p\in P$ contributes this quotient, by the pro-$p$ kernel and the orders of the finite reductions. A proper closed subdirect product of profinite groups would yield a common nontrivial finite continuous quotient by passing to a finite product quotient where the image is proper and applying Goursat's lemma. Hence the compact projection is full on the retained primes. The real factor is independent of the compact projection by step 2 of Section 6.

Take the omitted set for $B_i$, adding a fresh prime outside $P$ if necessary. It avoids $P$ as required. This completes the induction. Any target set with at most $m$ places outside $A$ misses at least one $B_i$.

**Limitation.** An arbitrary number of disjoint choices for the omitted primes does not produce a single word integral at all those primes. Even taking one sequence of words per pair converging to the same rational shear outside its own $B_i$ leaves the denominators at that $B_i$ uncontrolled. If the shear is absent, those denominators must escape every bound. Otherwise the words from that pair would lie in a fixed rational grid in a bounded real region, a finite set.

## 8. Transfer in all bounded dimensions and a restriction on discrete representations

This argument is on paper. It uses the representation hypothesis in dimensions above two. Keep the rational subgroup $H$ of the question with its given inclusion. Let $T$ be a finite symmetric subset, $\Gamma=\langle T\rangle$, and $d\ge 1$. For a field $k$ of characteristic zero, consider trials
$$
 F:H\longrightarrow\mathrm{GL}_r(k),\qquad 1\le r\le d,
 \qquad F(1)=I,\quad F(ab)=F(a)F(b)\quad((a,b)\in E).
$$
Here $E\subset H^2$ is finite. In this section the inclusion need not be applied to the inputs of $F$ since they already belong to the matrix group $H$.

**Theorem.** One $E$ works simultaneously for all such fields, dimensions and trials with the following conclusions.

1. The matrices on $T$ define an actual representation $\tau:\Gamma\to\mathrm{GL}_r(k)$.
2. Either $\tau$ is trivial or over an algebraic closure there is one basis in which $\tau$ is block upper triangular on all of $\Gamma$. Its diagonal blocks are the usual symmetric powers of the inclusion, with at least one positive power.
3. If a word on $T$ has nonscalar trial matrix with only one eigenvalue over an algebraic closure, its value $g$ in $H$ has trace $2$ or $-2$ and is noncentral. Hence $g$ or $g^2$ is a nonidentity unipotent in $H$.

**Proof.** For the first assertion fix $r$ and use generic matrices for the finitely many letters. The ideal over $\mathbb Q$ generated by all entries of $W(w)-I$ for words equal to $1$ in $\Gamma$ is generated by the entries for a finite sublist, by the Hilbert basis theorem. Impose evaluation of the words on that sublist by finitely many multiplication tests on successive prefixes. Every other true identity now holds over every characteristic-zero field. This includes the inverse relations since $T$ is symmetric.

For the second assertion suppose that no finite test suffices. For a fixed offending dimension $r$ take counterexamples on an exhaustion of the countable set $H^2$ by finite sets containing the first tests, replacing each field by its algebraic closure. Taking a nonprincipal ultraproduct of the fields gives an algebraically closed field $L$ of characteristic zero. The pointwise ultraproduct of the trials is a homomorphism $\sigma:H\to\mathrm{GL}_r(L)$. It is nontrivial on $T$, since $T$ is finite and each trial is nontrivial there.

The countable field generated by its matrix entries embeds in $\mathbb C$, by embedding a transcendence basis and extending over the algebraic extension. A composition series of this complex representation gives the claimed symmetric powers on the diagonal. If they were all trivial, the image would be upper unitriangular, hence solvable. Perfectness would make the image trivial. At least one positive power therefore occurs.

On $T$ alone the existence of the change of basis for this fixed list of powers is a finite system of polynomial equations over the countable field, using a variable for the inverse change of basis. It has a solution over $\mathbb C$, hence also over $L$ by the weak Nullstellensatz. Representatives for the two change-of-basis matrices in the ultraproduct then give the same block form for almost all the original trials in the ultrafilter sense. This contradicts their choice. Take finite unions of the tests for $1\le r\le d$.

For the last assertion let $\lambda,\lambda^{-1}$ be the eigenvalues of $g$. A block of positive degree $j$ contributes both $\lambda^j$ and $\lambda^{j-2}$. Equality forces $\lambda^2=1$. If $g=\pm I$ then $\tau(g)^2=I$, so $\tau(g)$ is diagonalizable in characteristic zero and cannot be nonscalar with just one eigenvalue. This is why the first assertion is needed even after obtaining the block form. Finally if $g=-I+N$ with $N^2=0$ and $N\ne0$, then $g^2=I-2N$. This proves all three assertions.

**Consequence for local discrete representations.** Choose $T$ as in Section 6 and enlarge it if desired. For the finite $E$ just obtained take $K\le H$ generated by $T$ and all participants in its multiplication tests. The following holds for every nonempty eligible $P$ of Section 6 and all representations
$$
 \sigma_v:K\longrightarrow \mathrm{GL}_{r_v}(k_v),\qquad
 1\le r_v\le d,\qquad v\in P,
$$
where $k_v$ is a finite extension of $\mathbb Q_v$ (allowing $\mathbb C$ at infinity). Their joint image of $\Gamma$ is either trivial or nondiscrete. In fact there is a sequence in $\Gamma$, depending on $P$ but independent of the representations, converging to the identity in every such image and never mapping to identity in a nontrivial restriction.

To see this, choose $x,y\in\Gamma$ sufficiently close to $I$ simultaneously at $P$, noncommuting, with $\operatorname{tr}x\ne\pm2$. This is possible since the closure contains the product of the $K_v$. Put $c_0=y$ and $c_{n+1}=[x,c_n]$ with $[a,b]=aba^{-1}b^{-1}$. In each local matrix norm one has, near $I$,
$$
 \|[X,Y]-I\|\le 2\|X-I\|\|Y-I\|\|X^{-1}\|\|Y^{-1}\|.
$$
This follows by expanding $XY-YX$. Choose the neighborhoods small enough for contraction and for every $c_n$ to have nonzero trace. No $c_n$ commutes with $x$. Indeed if $[x,c_n]$ commuted with $x$, then $c_n x^{-1} c_n^{-1}$ would commute with $x$, forcing $c_n$ to permute its two eigenlines. Interchanging them would give trace zero and fixing both would give commutation. Thus the assertion follows by induction.

Each $\sigma_v$ gives a trial by arbitrary extension off $K$. Its triangular basis may be taken over a finite extension of $k_v$ by the finite equations on $T$. For the finitely many degrees up to $d$, choose $x,y$ sufficiently close to $I$ at the outset that all symmetric power blocks lie strictly inside contraction neighborhoods. In the triangular basis conjugating by a diagonal matrix of block scalars $t^{s-1},t^{s-2},\ldots,1$ for $s$ blocks and $|t|_v$ small makes the strictly upper blocks of both images as small as needed. The same commutator estimate gives $\sigma_v(c_n)\to I$. A positive symmetric power has central kernel, so the noncentral $c_n$ never map to identity on a nontrivial restriction. This proves the consequence.

Nondiscreteness in this consequence does not imply that any member of the contracting sequence is unipotent. The theorem would give an affirmative answer if one could always find a fixed $T,d$ and, for every finite test, a trial with a nonscalar one-eigenvalue word on $T$. That existence assertion remains unproved.

## 9. A test allowing unbounded matrix dimension

Here is an application of the preceding argument in which the dimensions of the trials need not be fixed, even after the quantifiers are ordered. This section is on paper.

**Theorem.** Fix finite symmetric $T\subset H$ generating a Zariski-dense subgroup $\Gamma$ and fix an integer $b\ge1$. There is a finite set $E\subset H^2$ such that for any $r\ge1$ and any complex trial $F:H\to\mathrm{GL}_r(\mathbb C)$ passing $E$ with
$$
 \operatorname{rank}(F(a)-I)\le b
$$
on $T$ and on all labels occurring in $E$ (the two inputs and their product), the following holds. If a word $w$ on $T$ has nonscalar trial matrix with exactly one eigenvalue, its true value $g$ satisfies $g\ne\pm I$ and $\operatorname{tr}g=\pm2$.

**Proof.** We use a bounded-rank observation, a special instance of the invariant-subspace theorem of Wagner and [Kazhdan–Polishchuk, Theorem A](https://par.nsf.gov/servlets/purl/10521213#page=1). Here is a short argument sufficient for this application.

Suppose a group acts on a vector space $V$ by operators $\pi(a)$ with $\operatorname{rank}(\pi(a)-I)\le b$ for all $a$. In $V\oplus V$ consider the graphs
$$
 X_a=\{(\pi(a)v,v):v\in V\}.
$$
The group acts on the first coordinate, permuting the graphs. Their pairwise intersections have codimension at most $b$ in each. For a nonempty finite intersection $W$ of graphs, minimize
$$
 m(W)=\max_a\dim((W+X_a)/X_a).
$$
The possible values lie between zero and $b$. Let $W$ be a minimizer with minimum $m$, and $Y$ the sum of all its translates. For any finite collection of translates, their intersection still minimizes $m(W)$. Pick $X_a$ where the intersection has image dimension $m$ modulo $X_a$. Each translate in the collection then has the same image there, since its image contains that of the intersection and has dimension at most $m$. The finite sum therefore has image dimension at most $m+b$ modulo $X_1$, by comparing with $X_a\cap X_1$. The same bound holds for $Y$. In the opposite direction $Y\cap X_1$ has finite codimension in $X_1$ since it contains $W\cap X_1$.

Let $U=\{u:(u,0)\in Y\}$ and $V'=\operatorname{pr}_1(Y)$. Thus $U$ is finite dimensional, $V'$ has finite codimension and both are invariant. Applying the group to a graph pair in $Y$ and subtracting shows $(\pi(a)-I)V'\subset U$. We have an invariant flag $0\subset U\subset V'\subset V$ with trivial middle quotient and finite-dimensional outside quotients.

Now argue by contradiction, taking trials failing the conclusion along an increasing exhaustion of $H^2$. Each symbol $a\in H$ eventually occurs, so the ultraproduct $V$ of the trial spaces has an action $\pi$ of $H$ satisfying the uniform rank bound. Indeed any $b+1$ vectors in the image are linearly dependent in almost all components, and the coefficients of dependence can be chosen with one fixed coefficient equal to one on an ultrafilter-large set. The preceding flag applies to $V$ over the ultraproduct field. By countable field descent as in Section 8, its two outside quotients have filtrations by standard symmetric powers.

In each trial space $V_i$ take
$$
 R_i=\sum_{a\in T}\operatorname{im}(F_i(a)-I),
 \qquad L_i=\bigcap_{a\in T}\ker(F_i(a)-I).
$$
We have $\dim R_i,\operatorname{codim}L_i\le b|T|$. Choose a supplement of $L_i$ of dimension at most $b|T|$ and add it to $R_i$, getting $M_i$. This space is invariant under every marked operator, since their differences from identity have image in $R_i$. There is a complementary space inside $L_i$ on which the marked operators act trivially. In particular the offending nonscalar one-eigenvalue word must still be nonscalar with one eigenvalue on $M_i$.

The spaces $M_i$ have a common dimension at most $2b|T|$ on an ultrafilter-large set. Their ultraproduct $M$ is finite dimensional and $\Gamma$-invariant. Intersecting with the flag and the refinements on the outside quotients shows that $M$ has a filtration by standard symmetric powers on $\Gamma$. Indeed $\Gamma$ is Zariski dense, so each symmetric power remains irreducible on it, and subquotients of the trivial middle layer are trivial. At least one positive power occurs. Otherwise every marked word acts unipotently on $M$ and hence on $V$, by the trivial complement. A positive symmetric power among the outside quotients of $V$ would contradict this on an element of $\Gamma$ of infinite order and trace different from $\pm2$ (such elements exist by rationality and Zariski density). If there were no positive power on $V$, its filtration with finitely many steps and trivial action on successive layers would give a solvable image. Perfectness would make the image trivial, which is impossible since at least one of the finitely many letters acts nontrivially on an ultrafilter-large set.

The fixed filtration on $M$ transfers to the marked operators on $M_i$ for almost all $i$ by the finite basis equations. The Noetherian argument of Section 8 also forces all identities on $M_i$ for almost all $i$: impose the finite list for dimension $\dim M$ on $V_i$ through the prefix multiplication tests, then restrict to $M_i$. The eigenvalue argument of Section 8 now works for every word at once on those $M_i$, including the offending word, even though it varies with $i$. This is the contradiction.

**Scope.** The criterion now permits arbitrary ambient dimension at the cost of a single uniform bound on the ranks of the tested differences from the identity. Without such a bound the ultraproduct flag argument need not apply. The trial construction required to use this criterion has not been established.

## Sources and scope

* [Kourovka Notebook, 21st edition](https://kourovkanotebookorg.wordpress.com/wp-content/uploads/2026/12/21tkt-2.pdf#page=155), Problem 19.79, T. Springer, communicated by J.-P. Serre. Compare Problem 15.57, p. 94.
* [Weak approximation for finitely many places](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_28), used for the open targets.
* [Mathlib, classification of algebraically closed fields](https://leanprover-community.github.io/mathlib4_docs/Mathlib/FieldTheory/IsAlgClosed/Classification.html), used for specialization in the Lean proof.

The [Lean run](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52746714557) checked the theorem statements in Sections 4–5. This note makes no priority claim. The projective construction and the comparison with free groups are outside the Lean check.
