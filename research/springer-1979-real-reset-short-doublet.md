# Real reset-cone exclusion for all isolated short doublets

Use the explicit rational candidate K of the odd order-three relation, with a=6^3/(6^6-1), b=1+a² and r=36. In slope x=second/first coordinate, A acts as a+1/(a−x), D_n as r^n x and B as −1/x. A factor A D_n B^ε acts by x↦a+1/(a−r^n B^ε(x)).

Let I=[a/2,2b/a], J={x:|x|∈I}, and narrow positive reset set
[
 E=[a/2,3a/2]\cup[b/(2a),3b/(2a)]\subset I.
]
Call any factor with |n|≥4 long, irrespective of ε. Call a factor with ε=0 and |n|=1 or2 short unflipped. (Minimal nonidentity unipotent expressions already exclude ε=0,n=0,±3 by shortening.)

**Theorem.** Suppose a cyclic word has at least one long factor and every maximal consecutive block of short unflipped factors has length one or two and is bounded on both ends by long factors. All remaining factors are flipped (ε=1), with arbitrary exponents. Then the word is real hyperbolic, hence not a projective unipotent, regardless of total A-count.

### 1. Long reset maps

We have a>0, b=1+a²<4/3, r⁴a²>8b. For x∈J, whether ε=0 or1,
[
 a/(2b)\le |B^\epsilon x|\le 2b/a.
]
For n≥4, |z|=|r^n B^ε x|≥r⁴a/(2b)>a+2/a. Consequently |1/(a−z)|<a/2, and A(z) belongs to the interior of the low component of E, independent of sign. For n≤−4, |z|≤2b/(ar⁴)<a/4, so
[
 a+4/(5a)< A(z)< a+4/(3a).
]
This lies in the interior of the high component of E. Thus every long factor maps all J into one fixed narrow component of E, with no pole.

### 2. Short unflipped behavior on E

For s∈{1,2}, put y=r^s x or r^{-s}x as appropriate. The elementary numerical bounds below are exact rational inequalities using a=216/46655.

* Low input and positive short exponent: 18a≤y≤1944a, and 1943a²<2/3. Thus A(y)<0 and a/2≤|A(y)|≤1/(17a)<2b/a.
* High input and positive short exponent: y≥18b/a>a+2/a, so a/2<A(y)<a. The image is in the low component of E.
* Low input and negative short exponent: 0<y≤a/24, so b/a<A(y)≤a+24/(23a)<3b/(2a). The image is in the high component of E.
* High input and negative short exponent: b/(2ar²)≤y≤3b/(2ar), whence 2a<y<b/(2a) (use b>4r²a² and r=36). Therefore A(y)<0 and |A(y)|≥2a/b−a>a/2, while |A(y)|<1/a<2b/a.

Every short unflipped factor sends E into J, and its positive outputs remain in E. Every short unflipped factor on a negative input produces a positive value strictly between a and b/a, since r^n preserves sign. Therefore a block of TWO consecutive short factors sends E into J: after the first, either the positive input remains in E or the negative input is routed into I by the second. This argument does not assert safety for three consecutive short factors, because the second positive output from a negative branch need not lie in E.

### 3. Compose and close

Every flipped factor maps positive I into (a,b/a)⊂I, for all exponents, since B makes the input negative. The cyclic hypothesis ensures that a block of one or two short unflipped factors is fed by a long reset (in action order) and followed immediately by another reset, so its potentially negative output is safely processed. Rotate the cyclic word to finish the action by a long factor and start with I; if the next factor starts a short block, instead rotate at the beginning of its preceding long factor. Equivalently, cut between long and short only if the input set is already that long's output component; one may always cut immediately before a long factor and take the fixed output component of the preceding last long factor if the cut is in a short block pairing. More directly, partition the cyclic action order into tiles: one long factor, or a flipped short factor, or a short block together with its immediately preceding and following long factors. If adjacent short blocks share a long boundary, process them sequentially starting at that long and finish at the last reset. Start immediately after a chosen long in its fixed narrow component E_low or E_high (depending on that long's sign). Following the cyclic sequence preserves I except during short blocks, whose output in J is immediately reset. The final chosen long sends J into the strict interior of the starting single component. Thus the conjugated word is continuous on one closed positive interval and sends it strictly into its interior. Both endpoints of f(x)−x have opposite signs. For a real determinant-one Möbius map this forces a simple real fixed point and hence two distinct fixed lines: a nonidentity parabolic has a double fixed point and cannot change sign away from its pole; the identity cannot map the interval strictly inside. The element is real hyperbolic.

### Consequence

The previous broad-cone argument forced a short unflipped ±1/2 gap in any minimal U. The new proof forces more: a maximal unflipped-short block of length at least 3, OR a short unflipped block adjacent to a flipped factor of |n|≤3. Otherwise the theorem applies (a minimal witness has a long unflipped 3-multiple by the 31/43-adic argument). This is an all-count theorem for a new sector where short gaps and long 3-multiple interactions coexist, not a proof of unrestricted NIU. Long short-blocks and small flipped neighbors remain genuinely uncontrolled.
