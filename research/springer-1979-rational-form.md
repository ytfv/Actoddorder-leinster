# Rational descent before the unipotent step

[Springer/RationalForm.lean](../Springer/RationalForm.lean) proves `Springer.rational_form` from `SpringerProperty G` and irreducibility of the chosen two-dimensional representation $\rho$. The [Lean check](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52746644452) reports only `propext`, `Classical.choice` and `Quot.sound` for the descent and the resulting rational form.

The argument below avoids quaternion reciprocity. Its starting results from [Quotient.lean](../Springer/Quotient.lean) include $\det\rho(g)=1$, rationality of every trace, and for each prime $p$ the existence of $g$ with $|p\operatorname{tr}\rho(g)|_p>1$.

## A rational algebra

Write $T(X)=\operatorname{tr}(X)/2$. Let $L$ consist of complex matrices $Z$ for which every $T(Z\rho(g))$ is rational, and put $A=\{X:XL\subset L\}$. This is a rational algebra containing $I$ and $\rho(G)$ by cyclicity of trace. Since $I\in L$, all $X\in A$ have rational half-trace.

Suppose $A$ has no nonzero square-zero matrix. Choose noncommuting image matrices $M,N$ using irreducibility. The matrices $M-T(M)I$ and $MN-NM$ are nonzero traceless elements of $A$ whose product has trace zero. Thus they anticommute. Each square is a rational scalar matrix. Clearing denominators gives nonzero traceless $X,Y\in A$ with

$$
X^2=aI,\quad Y^2=bI,\quad XY=-YX,\qquad a,b\in\mathbb Z.
$$

Neither parameter is zero. Neither is one, since if $a=1$, then $(I+X)Y$ is nonzero with square zero. Among all such pairs minimize $|a|+|b|$ and arrange $|a|\le|b|$. In particular $|b|$ is squarefree, since $p^2\mid b$ would allow $Y/p$.

## The norm equation and the descent

The four matrices $I,X,Y,XY$ are orthogonal for $T(ZW)$, with nonzero diagonal entries $1,a,b,-ab$. The coefficients $x,y,z,w$ of an image element in this basis are rational by trace pairing. Its determinant gives

$$
x^2-ay^2-b(z^2-aw^2)=1,\qquad 2x=\operatorname{tr}\rho(g).
$$

For each prime $p$ take $g$ with $|2px|_p>1$ and clear the least positive common denominator $D$ of the coefficients. Then $p^2\mid D$. The four cleared coordinates are not all divisible by $p$ and the right hand side of the cleared equation is $D^2$.

If $p\mid b$ and $a$ has no square root modulo $p$, reduction forces the first two cleared coordinates to vanish modulo $p$. Divide by $p$ and reduce again. Since $p^2\nmid b$, the last two also vanish modulo $p$, a contradiction. The Chinese remainder theorem now gives $r^2\equiv a\pmod{|b|}$ with $|r|\le|b|/2$.

For $|b|\ge2$ replace $Y$ by $(rI+X)Y/b$. This is nonzero, traceless and still anticommutes with $X$. Its squared scalar is $(r^2-a)/b$, an integer of absolute value at most $|b|/4+1<|b|$, contradicting minimality. The only remaining pair is $a=b=-1$. For $p=2$ this would give four squares summing to $D^2\equiv0\pmod8$ with at least one odd coordinate. The square residues $0,1,4$ exclude that possibility.

## Recovering the rational matrices

We have proved that $A$ contains $Z\ne0$ with $Z^2=0$. Choose a nonzero column $v$ of $Z$ and an element $h$ such that $v,\rho(h)v$ are independent. In this basis $Z$ has only one nonzero entry $c$, in position $(1,2)$. If $R_g$ is the matrix of $\rho(g)$ in the new basis, the trace of $Z\rho(g)$ gives $c(R_g)_{21}\in\mathbb Q$. As $(R_h)_{21}=1$, we have $c\in\mathbb Q^\times$. Thus $(R_g)_{21}$ is rational for every $g$. The second column of $R_g$ equals the first of $R_{gh}$, and rationality of $\operatorname{tr}R_g$ supplies the remaining entry. This gives the required homomorphism to $\mathrm{SL}_2(\mathbb Q)$.

The square-zero matrix lies in the algebra $A$. Its construction does not show $I+Z\in\rho(G)$. That membership issue is precisely why this descent by itself leaves the subgroup question unresolved.
