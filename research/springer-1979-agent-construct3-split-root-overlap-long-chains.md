# Partial-direction primitive valuation criterion; contrasting long split NIU chains

## Weaker local hypotheses suffice for a primitive sign quadrant

For a rational free pair X,Y, a primitive cyclic word, up to conjugation, uses only X^ε and Y^η for signs ε,η∈{±1}, with letter counts the absolute values of its relatively prime homology coordinates. Thus at a place p, the rank-one trace proof in springer-1979-agent-construct3-split-root-primitive-valuation.md needs noncancellation only for the chosen two letters, not all four.

Precisely, suppose after scaling X^ε,Y^η by p^a,p^b (a,b>0), their residue matrices are rank one with image directions I_X,I_Y and kernel directions K_X,K_Y. Assume I_X≠K_X,I_Y≠K_Y and I_X≠K_Y,I_Y≠K_X. The remaining directions may overlap (e.g. I_X=I_Y). For every cyclic word using just these letters the scaled trace is nonzero modulo p, by the cyclic product of rank-one pairing coefficients. Consequently -v_p tr(w)=aN_X+bN_Y.

For each of the two sign types (equal signs or opposite signs, since global inversion reverses both), if there exist possibly different sets of such places whose weight rows generate Z², the primitive trace valuations have gcd one. To see this, every integer combination of the row-vector pairings is divisible by their gcd, and spanning Z² makes both homology counts such combinations. Hence no rational proper root exists. This extends the previous four-direction hypothesis to partial overlaps and sign-dependent places.

A weight-zero variant: if X^ε has the indicated nonnilpotent rank-one residue after p^a scaling, and Y is integral invertible, write the mixed cyclic word as X-blocks separated by Y-powers. It suffices that for every k≥1, the reduction of Y^{ηk} sends the image of X^ε outside its kernel. The intervening pairing coefficients are then nonzero and -v_p tr(w)=aN_X whenever N_X>0. In particular scalar reduction of the integral generator suffices. The symmetric variant gives row (0,b). For a primitive word using just one generator, its own nonintegral trace rows handle the valuation test; zero weights need not give equality for purely integral words. These are exact local sufficient conditions, not claims that arbitrary overlap patterns obey the formula.

## Arbitrarily long chains: new unbounded prime at every strict root step

This is a contrasting explicit family satisfying split inversion and all-word NIU throughout. For any prescribed N≥1:

* Choose p_j dividing 2^{2^j}+1, j=1,...,N. They are distinct odd primes at least five (Fermat numbers are pairwise coprime), and 2 has order exactly 2^{j+1} modulo p_j.
* Set D=∏p_j and r=32=2^5, which has the same orders modulo p_j. For positive k write a_k=(r^k+r^-k)/2, b_k=(r^k-r^-k)/2.
* Set W=[[a_1,b_1/D],[D b_1,a_1]]. Then W^k=[[a_k,b_k/D],[D b_k,a_k]], det W=1, and J=diag(1,-1) inverts W.
* Set Z₀=[[2,1],[3,2]], and Z=Z₀^M for a sufficiently large positive integer M≡1 modulo every |SL₂(F_{p_j})|. Thus Z is integral, J-inverted, and has lower-left entry 3 modulo every p_j.

Let K_i=<W^{2^i},Z>, with i running N,N-1,...,0. Every inclusion K_i≤K_{i-1} is a square-root enlargement of the first generator.

At p_j, a_{2^i},b_{2^i} are integral, and b_{2^i}≡0 iff r^{2^{i+1}}≡1, iff i≥j. Thus W^{2^i} is integral exactly when i≥j (D has valuation one there). For i<j its upper-right entry has valuation -1 and all other entries are integral. Because Z is integral and its lower-left entry is a unit, tr(W^{2^i}Z) has valuation -1 when i<j, by a unique negative-valuation term.

Consequently K_N is integral at all p_j; the step K_j≤K_{j-1} introduces genuine unboundedness at p_j and is strict. It follows that no uniform bound on the length of split root chains, and no fixed initial denominator-support obstruction, holds without further assumptions.

### All-word NIU certificate

Use real projective slope coordinate y=x/D (x is second/first coordinate). W has attracting and repelling fixed slopes +1,-1. Z has corresponding slopes +ε,-ε with ε=√3/D. Since D≥5, the four closed intervals of radius one-quarter of the absolute fixed slope around these points are disjoint.

For a hyperbolic transformation with fixed attracting slope s and repelling slope -s, the cross ratio (y-s)/(y+s) is contracted by its dominant eigenvalue squared inverse. Outside the interval of radius |s|/4 about -s its absolute value is at most 9 (also at infinity). For W the contraction factor is r^-2=1/1024; for Z it is (2+√3)^(-2M), which can be made at most 1/1024 while retaining the congruence conditions on M. Therefore after applying the letter the cross ratio has absolute value at most 9/1024, so the resulting slope differs from s by at most 2|s|(9/1024)/(1-9/1024)<|s|/4. The same argument applies to inverse letters, interchanging s and -s.

Hence strict ping-pong holds for W^±1,Z^±1 on these four intervals. Any nontrivial cyclically reduced word maps its first letter's attracting interval strictly into itself, and the inverse word does likewise on a disjoint interval. It has two distinct real fixed lines and is nonidentity, hence is hyperbolic. Thus <W,Z> is free and NIU, and so are all K_i.

Each stage is rank two and J-inverted with nonzero split inversion squareclass (the eigenline pairs differ). Since a proper primitive root exists at every intermediate stage, no universal saturated primitive weight-row hypothesis can be forced at those stages. This is a rigorous arbitrarily-long family, not a single infinite tower: W and its initial power depend on N. It does not produce a no-finite-quotient group or solve the general split case.
