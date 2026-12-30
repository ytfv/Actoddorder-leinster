# Arbitrary short-block reset criterion using good-prime endpoint survival

For the same odd-relator candidate (a=216/d,d=46655,b=1+a^2,r=36), define the rational centers (x_L=a,x_H=b/a). Write each cyclic word in factors (A D_n B^\epsilon), acting in slope by (A(x)=a+1/(a-x)), (D_n(x)=r^n x), (B(x)=-1/x).

Partition the cycle, in action order, into alternating long factors (|n|\ge4) and short blocks (S_i) of arbitrary length (m_i\ge0) with (|n|\le3). Require every unflipped factor in a short block to have (3\nmid n). Flipped factors in short blocks may have any exponent in the stated range. This requirement holds automatically for a minimal-A witness to a nonidentity unipotent, since unflipped gaps 0 and ±3 shorten by the known relations.

Set explicit integers
[
 H=d^2+216^2,\qquad C=4d^2r^3.
]
**Theorem.** If for each long factor separating a block of length m from a block of length k,
[
 r^{|n|}>32H^2C^{m+k}/a^2,
]
then the entire word is real hyperbolic (assuming at least one long factor). There is no bound on the number or lengths of short blocks. In particular no unipotent exists in this sector, including arbitrary sequences of short unflipped gaps interacting with long unflipped multiples of three.

## 1. No short block annihilates a rational center

Use p=31 and conjugating basis P=diag(1,a) as in the dual-place obstruction 23792fa9. Normalize each unflipped matrix by a, each flipped one by a² in that basis. They are integral at p, and their reductions are rank-one matrices with common image (v=(1,1)^T). On v their scalar is nonzero precisely for an unflipped exponent nondivisible by 3, or always for a flipped exponent. The center x_L has transformed slope 1 and x_H has transformed slope (1+a^{-2}), both reducing to 1. Hence every good short block sends either center's normalized integral vector to a nonzero multiple of v mod31. Its image has both coordinates nonzero over Q, so neither 0 nor ∞ can be its slope. This is an exact endpoint-survival statement for arbitrary short-block length, not a real estimate or genericity assumption.

## 2. Quantitative real neighborhoods via integer height

Use the integral projective lifts (A_0=d^2 A), (B), and (\operatorname{diag}(1,r^n)) if (n\ge0), (\operatorname{diag}(r^{-n},1)) if (n<0). Their product per short factor has induced infinity norm at most C (the maximum row sum for (A_0) is at most (4d^2)). Thus an m-factor block has integral invertible lift M of norm at most (C^m).

Each center has representation p/q with positive integers p,q≤H. At that center both integer coordinates of (M(q,p)^T) are nonzero by §1, hence have absolute value in ([1,HC^m]). For input (x=p/q+e) with (|e|\le\delta_m=1/(4HC^m)), the coordinate changes after multiplying the input vector ((1,x)^T) by q have absolute values at most (qC^m|e|\le1/4). Therefore each coordinate has magnitude between 3/4 and (HC^m+1/4). The output slope thus exists continuously throughout this real center neighborhood and satisfies
[
 1/(2HC^m)\le |S(x)|\le 2HC^m .
]
This also holds for the empty block m=0 (the identity).

## 3. Long reset into the next neighborhood

Let a long factor follow a block of length m and precede a block of length k. Its input y satisfies the preceding symmetric magnitude interval, invariant in magnitude bounds under B. Set z=(r^n B^\epsilon(y)). For positive n the hypothesis gives
[
 |z|\ge r^n/(2HC^m)>16HC^k/a^2> a+1/\delta_k.
]
Thus (A(z)=a+1/(a-z)) lies strictly within distance (delta_k) of center (x_L), irrespective of sign. For negative n the hypothesis gives
[
 |z|\le 2HC^m r^{-|n|}<a^2/(16HC^k)=a^2\delta_k/4<a/2.
]
Then (|A(z)-b/a|=|z|/(a|a-z|)\le2|z|/a^2<\delta_k), resetting strictly into the other neighborhood. No poles occur on these intervals.

Cyclically conjugate the word so its last acting factor is a long factor, and start in the closed center neighborhood of radius (delta_k) selected by the sign of that long factor for the following block. All short blocks and long resets are continuous on their prescribed neighborhoods. The cycle sends the initial interval strictly into its interior. The sign change of f(x)−x at the endpoints implies a simple fixed point, excluding both identity and nonidentity parabolic; a determinant-one real Möbius map with a simple real fixed point is hyperbolic. QED.

### Consequence and limitation

The numerical threshold is intentionally conservative and may be substantially improved. It grows exponentially in adjacent block lengths, or linearly in their sum in the absolute exponent |n|. It is genuine all-layer control of arbitrary short blocks, via exact cross-place survival and a real contraction argument. However a minimal hypothetical U need only violate the displayed inequality at ONE long factor; its mandatory long 3-multiple may be small relative to adjacent short blocks. This does not force unrestricted NIU or a counterexample, and no exact E(11) word is found.
