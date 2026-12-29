# Conway thrackle: Woodall reduction, Gauss block equations, and simultaneous star-cut obstruction attempt

29 Dec 2026. **Status: not a proof of the conjecture.** This is an exact
necessary combinatorial reduction and a documented obstruction to several
tempting local arguments; arbitrary even touching figure-eights remain open.

## Literature and reduction audit

- Fulek–Pach, https://math.nyu.edu/~pach/publications/thrackle101909.pdf ,
  pp. 5–6 (PDF pp. 5–6): their Woodall reduction states that it suffices to
  exclude figure-eights consisting of two even cycles sharing one vertex.
  Here is the abstract reduction. A minimal connected counterexample has
  excess m-n=1 and minimum degree two; sum(deg-2)=2. Thus either one
  degree-four vertex (two cycles sharing it) or two degree-three vertices
  (theta or joined dumbbell). Path doubling converts theta/joined dumbbell
  to a figure-eight, preserving thrackleability and excess. If a lobe is
  odd, Conway doubling of an odd cycle produces a bipartite thrackle;
  then repeat path doubling if needed. The two even lobes have lengths
  at least six (simple graph, no 4-cycle).
- Filković, https://arxiv.org/html/2612.39642v1 , Lemmas 4.2–4.3
  supply a modern piecewise-linear path-doubling construction, and Lemma
  2.4 treats the shared rotation. For even lobes A,B of lengths p,q,
  total proper mixed crossings pq-4 is even. An alternating rotation
  at the shared vertex adds one crossing after local perturbation,
  contradicting mod-two intersection of closed plane curves. Therefore
  the rotation must be touching. Conversely touching is parity-consistent,
  so this does not prove exclusion. The new finite certified exclusion
  is only p+q<=22; the 6/5 face-bound argument is explicitly sharp within
  its face inequalities (subdivided hexagonal grid).
- Misereh–Nikolayevsky, https://dmtcs.episciences.org/articles/4534/download ,
  give outerplanar/annular/pants thrackle theorems. Their edge removal
  criterion: for a three-edge path with internal degree-two vertices,
  shortcutting at the first/third edge crossing preserves thrackleability
  iff the triangular domain bounded by its middle edge and two outer
  segments contains no graph vertex. This is a potential uniform descent,
  but existence of an empty eligible triangle in an arbitrary minimal
  even figure-eight has not been established. The pants theorem cannot
  be invoked without proving all vertices lie on boundaries of at most
  three complementary disks with pairwise disjoint closures.

## Gauss word approach

In touching rotation, smooth the shared vertex by switching the lobe
pairings to obtain a single immersed closed curve traversing A then B.
This introduces no crossing and preserves all old crossing points,
with two distinguished marker positions in a common local face. The
edge blocks have odd numbers of crossing occurrences: p+q-3 ordinary,
p+q-5 for the four spoke edges. Gauss evenness implies each crossing
has opposite position parity at its two occurrences. This allows
balanced orientations of the independent-edge crossing graph and
is not by itself incompatible with the four shorter blocks.

Let the interlacement matrix of the concatenated Gauss word be
partitioned by A-self, B-self and mixed crossings. The A-self/B-self
off-diagonal block is zero (their words occupy separate intervals).
Write the incidence matrices P,Q recording which mixed crossing
occurrences lie inside the two occurrences of each A-self/B-self
chord respectively. For planar realizability, self-subloop intersection
parities give P Q^T=0. The standard signed/diagonal Gauss
realizability criterion likewise gives this block condition.

The A-self block condition does not automatically yield a contradiction:
the parity of B-crossings before an A-self endpoint is the same at
both endpoints of that chord. For two interlaced A-self chords, the
mixed-count contribution to P P^T is exactly the difference of these
two endpoint parities; for noninterlaced chords it is zero. This matches
the change in the diagonal correction when checkerboard colors are
shifted by the other lobe's winding parity. Thus the actual new
condition is in the mixed permutation block and cross-block
orthogonality, not simply the single-lobe Gauss condition. Pure
mod-two graph parity cannot settle this problem because every planar
bipartite graph admits a generalized thrackle; it is the exact-one
condition on edge pairs that must be used.

## Simultaneous cut along the four-spoke tree

A new finite local abstraction, independent of the lobe lengths.
Let S be the four adjacent edges at the shared vertex v, with cyclic
order of spokes 0,1,2,3 and touching lobe leaf pairing (0,1),(2,3).
The complement of a thin regular neighborhood of S on the sphere is
a disk. Its boundary is four successive spoke blocks, each outward
bank, leaf corner, reversed inward bank. Every remaining edge crosses
each independent spoke once. A full edge (not incident to a spoke
leaf) crosses all four; each endpoint edge at a spoke leaf crosses the
other three. Split every nonstar edge at those crossings. Internal
pieces are simple arcs with endpoints on disk boundary. Join the two
legs incident to each nonleaf degree-two original vertex, forming a
vertex piece with exactly one marked interior point. All pieces are
boundary-to-boundary arcs.

**Exact local crossing lemma.** Two internal single-original-edge
pieces cross iff boundary endpoints alternate, because the total
original pair crosses at most once and Jordan parity fixes the
parity of crossings of those pieces. Thus their crossing count is
fully determined. For a full original edge, its three internal
pieces must be pairwise nonalternating. For adjacent full edges,
their six internal pieces and the common vertex piece must be
pairwise nonalternating. These are exact necessary constraints on
the type and relative spoke crossing orders.

A directed full-edge type consists of its permutation of the four
spokes and four entry-bank bits. There are 64 types (16 permutations
admit at least one type). Adjacent pair permits 480 of 4096 directed
type pairs under some choice of the 16 relative orders on spokes.
For independent edges, at most one crossing among their internal
pieces excludes 848 of the 4096 type pairs (under all relative
orders). In particular, opposite diagonal chord types (spokes 0↔2
and 1↔3) force their unique crossing and cannot be adjacent.

A directed endpoint edge has 8 possible types (three-spoke permutation,
entry bits, plus piece from leaf to first crossing or last crossing to
leaf). Since even lobes have length>=6, the four endpoint edges are
mutually independent. Each spoke is crossed by precisely three of the
four, giving 6^4 order choices. Exhaustive test of 8^4 type tuples and
6^4 order choices under internal-piece crossing budget <=1 leaves
13,916 coarse orders across 512 tuples. Adding a neighboring full
edge individually at each of the four endpoint edges, enforcing
adjacency and internal/connector crossing lower budgets against all
other endpoint edges, still leaves all 13,916 coarse orders.
Thus this level of the star-cut abstraction is not enough.

Important caution: a pair of vertex pieces can cross four times
without violating the per-original-edge-pair budget. Example crossing
permutation along second arc relative to first has form [0,3,2,1]
(with four occurrences along first numbered 0..3), and mark each
arc between its second and third occurrence. The permutation is
realizable by simple arcs in disk (alternate half-disk pieces,
noninterlacing, endpoint tails not trapped), and each of the four
quadrants of the marked split has one crossing. So straightening
all pieces to straight chords can delete several distinct required
original-edge crossings, and cannot be used as a complete encoding.

### Reproducible core enumeration

```javascript
const perms=a=>!a.length?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(z=>[x,...z]));
const alt=(a,b,c,d,N)=>((c-a+N)%N<(b-a+N)%N)!==((d-a+N)%N<(b-a+N)%N);
let T=[];
for(let s of perms([0,1,2,3])) for(let bits=0;bits<16;bits++){
 let ent=s.map((v,i)=>2*v+(bits>>i&1)),ex=ent.map(x=>x^1),
 ch=Array.from({length:3},(_,i)=>[ex[i],ent[i+1]]);
 if(ch.every((a,i)=>ch.slice(i+1).every(b=>!alt(...a,...b,8))))
 T.push({s,bits,ent,ex,ch,tail:ent[0],head:ex[3]});
}
function pos(mask){
 let p=[Array(8),Array(8)];
 for(let j=0;j<4;j++){let b=mask>>j&1;
  for(let t=0;t<2;t++){p[t][2*j]=4*j+(t^b);p[t][2*j+1]=4*j+2+((t^b)^1);}
 }
 return p;
}
function test(A,B,mask,adj=false){
 let p=pos(mask),a=A.ch.map(c=>c.map(x=>p[0][x])),
 b=B.ch.map(c=>c.map(x=>p[1][x])),k=0;
 for(let x of a)for(let y of b)if(alt(...x,...y,16))k++;
 if(!adj)return k<=1;
 let c=[p[0][A.head],p[1][B.tail]];
 return k===0&&[...a,...b].every(x=>!alt(...x,...c,16));
}
let A=0,C=0;
for(let t of T)for(let u of T){
 if(Array.from({length:16},(_,m)=>m).some(m=>test(t,u,m,true)))A++;
 if(!Array.from({length:16},(_,m)=>m).some(m=>test(t,u,m,false)))C++;
}
console.log(T.length,A,C); // 64,480,848
function endTypes(leaf,dir){
 let T=[];
 for(let s of perms([0,1,2,3].filter(x=>x!==leaf)))for(let bits=0;bits<8;bits++){
  let ent=s.map((v,i)=>3*v+2*((bits>>i)&1)),
  ex=ent.map(x=>x%3===0?x+2:x-2),
  ch=Array.from({length:2},(_,i)=>[ex[i],ent[i+1]]);
  if(dir===0)ch.unshift([3*leaf+1,ent[0]]);
  else ch.push([ex[2],3*leaf+1]);
  if(ch.every((a,i)=>ch.slice(i+1).every(b=>!alt(...a,...b,12))))
   T.push({s,bits,ent,ex,ch,leaf,dir,tail:dir===0?null:ent[0],
   head:dir===0?ex[2]:null});
 }
 return T;
}
```

For endpoint enumeration, choose types for leaves0,1,2,3 with orientations
out,in,out,in. For each spoke s choose a permutation of the other 3
endpoint-edge labels, put their outward-bank endpoints in this order,
then the leaf-s endpoint, then reverse order on inward bank.
Count alternations for each endpoint pair's 3 internal/leaf pieces;
require count<=1. This reproduces 13,916 orders,512 tuples without SAT.

## Precise remaining combinatorial problem

For any proposed spoke orders and directed types, internal-internal
crossings are fixed. Each remaining independent original edge pair
must allocate its one crossing to a pair of pieces involving at least
one vertex piece; adjacency pairs allocate none. Any piece pair has
intersection parity given by alternation of its boundary endpoints.
Its capacity is the number of remaining independent original edge
pairs it contains. Thus a necessary crossing-allocation system is:
one crossing per original pair, parity per piece pair, and capacity.
In particular alternating piece pairs must have a Hall matching to
distinct available original pairs. If capacity1, crossing is forced
by alternation. Capacity2/4 admits nontrivial even choices and
meander-order constraints. Then all allocated crossings need compatible
orders on each piece and planar Gauss realization.

A full proof would have to show this system is impossible for all
even p,q>=6 (or prove an actual uniform edge-removal/other descent).
The local 64-type transition graph has self-loops, so cannot simply
bound path lengths by number of types. Relative spoke-order
permutations, simultaneous vertex pieces and exact crossing budgets
must be retained. No full proof or improved face bound is asserted.
