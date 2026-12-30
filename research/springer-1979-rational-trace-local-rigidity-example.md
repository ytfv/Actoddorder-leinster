# Finite rational trace coincidences can locally rigidify a cusp-free free character
30 December 2026, 05:08 GMT. Obstruction to a general deformation argument in the dense-adelic branch. This does NOT establish rigidity for an actual H-commensurated free subgroup and does not solve 19.79.

Let A=[[4,-1],[1,0]] and B=[[-7,5],[-17,12]] in SL₂(Z). Write a,b for free letters, uppercase A,B in words for the inverse letters, and F=<A,B>.

## 1. F is free and cusp-free

On the real projective line set I_a^-=[1/5,7/20], I_a^+=(-∞,-9/10]∪[1,+∞) including infinity, I_b^-=[63/100,78/100], I_b^+=[36/100,47/100]. These four closed projective intervals are pairwise disjoint.

The map a(x)=4−1/x sends the complement of the interior of I_a^- strictly into the interior of I_a^+, and a^(-1)(x)=1/(4−x) sends the complement of the interior of I_a^+ strictly into the interior of I_a^-. This follows by endpoint evaluation (a(1/5)=−1, a(7/20)=8/7, inverse endpoints 10/49 and 1/3). Likewise b(x)=7/17 + 1/(17(−17x+12)); evaluating b at 63/100 and 78/100 gives values strictly between 36/100 and 47/100. Its inverse sends the complement of the interior of I_b^+ strictly inside I_b^- by evaluating its inverse at 36/100,47/100 (the inverse is (12−1/[17(y−7/17)])/17). These are strict Schottky ping-pong domains. Every nonempty cyclically reduced word sends its attracting interval strictly into itself, and its inverse does likewise on a disjoint repelling interval. It follows that the representation is faithful and every nonidentity element has two distinct real projective fixed points (and is hyperbolic). F is free rank two, contains no nonidentity unipotent, and has infinite index in SL₂(Z), since a finite-index subgroup would contain a nonidentity power of U(1).

## 2. Three exact rational conjugacies

The following table lists words w,v, sign s, integer matrix P and denominator d. Direct integer multiplication gives P v(A,B)=s w(A,B) P and det P=d². Thus P/d∈SL₂(Q) conjugates v² to w².

| w | v | s | P (row-major) | d |
|---|---|---:|---|---:|
| ababbbb | aabaabb | +1 | [-312,1270,-516,1877] | 264 |
| abaBBBBB | aaabaBBab | −1 | [-656704,463936,-411143,261326] | 138312 |
| abbAbbaB | aabbbaBAB | −1 | [-8400,-99169,55744,-266820] | 88144 |

Their trace pairs (tr w,tr v) are (4606,4606), (−95294,95294), (−125614,125614). Therefore the three functions f_i=tr(w_i)^2−tr(v_i)^2 vanish at the standard character, and they are precisely the trace-equality conditions tr(w_i²)=tr(v_i²).

## 3. Local rigidity certificate in trace coordinates

For free rank two, write x=tr a,y=tr b,z=tr ab. The standard point here is (4,5,−6); it is irreducible by the disjoint ping-pong domains. Trace polynomials are integer polynomials in x,y,z via the rank-two trace algebra. Their Jacobian at the standard point has full rank over Q, as certified by reduction modulo 97:

    J mod 97 = [[13,88,4], [15,46,61], [33,51,37]],
    det J ≡81 (mod 97).

For transparent reproduction, work over F_97 with first-order formal variables dx,dy,dz (all quadratic products zero). Use the trace-coordinate matrices

    a = [[4+dx,−1],[1,0]],
    b = [[0,25+68dz],[31+67dz,5+dy]].

Their determinants are 1 to first order: 25*31≡−1 mod97 and 31*68+25*67≡0 mod97. Their traces and product trace are x=4+dx,y=5+dy,z=−6+dz. Multiply along the table words (uppercase denotes adjugate/inverse), subtract squared traces and read off the three coefficients. This yields the displayed Jacobian. The implicit function theorem isolates the standard point among solutions of these three equalities in a complex neighborhood. In particular, merely asserting independent free generators and finitely many equal-trace constraints does not guarantee local deformation freedom.

## 4. Exact limitation

The rational matrices P/d above conjugate the individual squared words, but I have not established that they commensurate F. In the actual 19.79 reduction the allowed pairs are conjugated by an element of H that *commensurates* the whole integral free subgroup. That additional requirement may change the argument dramatically. This example only refutes a blanket claim about arbitrary finite rational word-conjugacy equalities; it does not exhibit a proper H with the required full uniqueness, nor even prove global uniqueness for this finite equation system. To use the virtual-character route, one must genuinely exploit global commensuration, or find a nonlocal character construction, rather than only a local dimension count.
