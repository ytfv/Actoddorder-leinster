# Local cancellation in bounded normal words

This is an obstruction to deriving a contradiction from large residual systole; not a solution of the unipotent-existence gap.

Let H≤SL₂(Q) have dense projection in SL₂(Q_p) for a prime p. Let B≤H be any Zariski-dense subgroup (in particular any finite-index subgroup of the discrete minimal-support residual core). Choose b,c∈B which do not commute and are noncentral. There are such elements because otherwise B lies in a proper algebraic centralizer. The centralizers of b and c in sl₂ over Q_p have zero common intersection: the centralizer of a nonscalar 2×2 matrix in M₂ is the two-dimensional span of I and that matrix, and a nonzero common traceless centralizer would imply that both matrices belong to the same commutative algebra. This holds in characteristic zero.

For any open identity neighborhood V in SL₂(Q_p), the set
```
  {[x,b][y,c] : x,y∈H∩V}
```
is dense in some open identity neighborhood (meaning its closure contains such a neighborhood).

Proof. The analytic map F(x,y)=[x,b][y,c] of two local group variables has differential at (I,I)
```
  dF(X,Y)=(1−Ad(b))X+(1−Ad(c))Y .
```
The trace pairing on sl₂(Q_p) is nondegenerate. The annihilator of the image of 1−Ad(b) is the centralizer of b (since Ad(b) preserves the trace pairing), and likewise for c. Thus the annihilator of the indicated sum is zero and the differential is surjective. In analytic local coordinates, choose an invertible three-column derivative minor and fix the unused coordinates at zero. The p-adic inverse function theorem then gives an open identity neighborhood contained in F(V×V), shrinking to a smaller open chart within V as necessary. Density of H and continuity of F show the same open neighborhood lies in the closure of F((H∩V)²).

Each displayed product is a product of four H-conjugates of elements of B: x b x⁻¹, b⁻¹, y c y⁻¹, c⁻¹. The assertion works even when all noncentral elements of B have arbitrarily large tree translation lengths, as can happen for deep finite-index subgroups of a discrete residual core. Thus **there is no positive residual local displacement or systole lower bound for nontrivial products of four such conjugates**, even with the conjugating variables x,y arbitrarily close to identity at p. The statement also holds for any finite product of characteristic-zero local groups where the diagonal H-image is dense: choose the same rational b,c in every factor and apply the corresponding local inverse function theorems, then density in the product.

This does not imply that products attain prescribed rational matrices (e.g. a nonidentity unipotent); only local approximation. The new bounded normal generation by finite-index residual subgroups (quotient ad74be69) and transience of the residual tree quotient (f2c21081) are compatible with this cancellation. A successful approach must control simultaneous arithmetic height/denominators of conjugators or exploit exact trace constraints, not merely large p-local translation lengths of the individual deep-core factors.
