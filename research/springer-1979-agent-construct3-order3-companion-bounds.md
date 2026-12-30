# Primitive order-three base: neighboring trace alphabet also finite

Assume H is a perfect NIU split-inverted rational two-generator group admitting two distinct primitive torsion classes, one of order two. By springer-1979-agent-construct3-split-two-primitive-torsion-denominators.md, in a basis with the primitive order-two element A first, the discriminant is

 tr([A,B])-2=d²=1/D²

for a positive integer D (the product of the coprime denominators of tr B and tr AB). This number is invariant under all Nielsen basis changes. Both companion traces in that basis are real elliptic and have denominators dividing D.

Now suppose C is any primitive projective order-three word, such that a primitive torsion word distinct from C^±1 also exists. Choose a Nielsen basis (C,F). Write x=tr C=±1, y=tr F, z=tr CF, w=tr C²F=xz-y. All three companion trace values correspond to the cyclic translates of F, up to scalar signs.

## At each finite prime

If all three are nonintegral and their valuations differ, choose the cyclic translate C^kF of shortest hyperbolic translation length. Some other translate has longer length; hence Fix(C) is disjoint from the new F-axis, since otherwise displacement at a common vertex bounds the product length. The tree bridge ping-pong argument (as in the order-two note) gives C₃*Z projectively: every nonidentity power of C moves the first edge of the bridge because the powers have the same fixed set. This contradicts perfectness.

If all three are nonintegral with equal negative valuation, either Fix(C) and F-axis are disjoint, again excluded, or choose a common vertex. There C is integral and scaled F^± have nonnilpotent rank-one residues. The traces of C^i F and C^i F^-1, for i=0,1,2, all have the same negative valuation: for opposite F sign use tr(C^i F^-1)=tr(C^-i F), up to signs because C³=±I. Thus each intervening power of C sends the image direction of a chosen sign of F outside its kernel. A primitive word has consistent sign of F occurrences; reducing C-blocks modulo its projective order 3 leaves those signs consistent. If this word is not conjugate to C^±1 in the abstract free group, it contains some F-letters. The cyclic rank-one pairing argument makes its trace nonintegral, impossible for a finite-order rational element.

Therefore at any unbounded prime, exactly two of y,z,w have negative valuation (the linear relation excludes just one), those two valuations are equal, and the third trace is integral. At bounded primes all three are integral by the trace criterion.

The Fricke identity is d²=y²+z²-xyz-3. If y is integral and z nonintegral, only z² has strictly lowest valuation; similarly if z is integral. If w is integral, rewrite the right-hand side as z²-yw-3, again with unique lowest valuation in z². Thus at every unbounded prime the common negative valuation of the two nonintegral traces equals the valuation of d. Since d²=1/D² in every Nielsen basis, every companion denominator divides D.

## Real bound

For x=±1,

 y²+z²-xyz = (z-xy/2)²+3y²/4 ≥ 3y²/4,

so d²≥3(y²-4)/4. If |y|>2 and its denominator is b≤D, then y²-4≥(4b+1)/b², giving d²>1/b²≥1/D², contradiction. The same argument applies to z; for w use the cyclic basis (C,CF) or (C,C²F), where d² is unchanged. Trace ±2 would imply a noncentral unipotent up to sign, or an elementary group if scalar. Therefore |y|,|z|,|w|<2.

Consequently every primitive order-three class in such a hypothetical group has its neighboring primitive traces in the finite alphabet {a/b : b|D, |a|<2b}. The order-two classes have the analogous property from the previous note. This does not yet imply finiteness of all primitive traces: a Farey path can leave torsion vertices, and traces at general primitive slopes need not obey this denominator bound.

## Audit of the first three-A slopes

For the primitive slope (3,4), word (AB)^2 AB² has trace y z(z²-2). If that trace is ±1, the order-two denominator lemma gives y=a/b,z=c/e,d=1/(be). Clearing denominators yields

 a c(c²-2e²)=± b e³.

Coprimality forces e³|a, and writing a=e³a0 then implies b=|a0 c(c²-2e²)|, so gcd(a,b)=1 gives |a0|=1. Put E=e² and F=c²-2e². The conic a²e²+c²b²-4b²e²=1 becomes F⁴-4E²F²+E⁴=1, i.e.

 (F²-2E²)²-3E⁴=1.

Ljunggren's two positive solutions of x²-3t⁴=1 force E=e²=1 or2, hence e=1. Since |z|<2 and z≠0 this gives c=±1, then b=1,a=±1, incompatible with perfectness (all initial traces integral at p=2). This is an independent arithmetic proof for slope (3,4).

However it does not enlarge the known class: replacing B by AB via Nielsen sends slopes (3,4),(3,5) to (-1,4),(-2,5), respectively, already covered by the one-/two-A order-three exclusions. Genuine new three-A slopes begin at B-count 7. Those remain unresolved.
