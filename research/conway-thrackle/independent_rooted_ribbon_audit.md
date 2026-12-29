# Independent rooted ribbon-system audit

Date: 29 Dec 2026.

## Purpose

This is an independent finite audit of the branch's rooted interlacement criterion. It does **not** solve the even-figure-eight obstruction. It checks the algebra/topology bridge on all rooted double-occurrence words with at most five ordinary crossing symbols.

The Python program is self-contained. It does not import the repository's JavaScript model or its diagonal-solving routine. For each canonical rooted word it:

1. constructs the interlacement matrix directly from endpoint alternation;
2. enumerates every crossing-rotation bit vector;
3. obtains the diagonal completion from the first-visit flag;
4. checks (B^2=B), (Ba=0), and (a^Ta=0) by direct GF(2) multiplication;
5. independently constructs the orientable ribbon rotation system as dart permutations and counts face cycles.

For (c) ordinary crossings the planar criterion is (F=c+3), since the planarization has (c+1) vertices and (2(c+1)) edges.

## Results

| ordinary crossings (c) | rooted words | words with a planar rotation | planar word/rotation pairs | matrix-certified pairs | mismatches |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 | 0 |
| 1 | 3 | 2 | 4 | 4 | 0 |
| 2 | 15 | 6 | 21 | 21 | 0 |
| 3 | 105 | 24 | 130 | 130 | 0 |
| 4 | 945 | 113 | 898 | 898 | 0 |
| 5 | 10,395 | 592 | 6,698 | 6,698 | 0 |

The exact output is reproducible with:

```sh
python3 research/conway-thrackle/independent_rooted_ribbon_audit.py
```

Every one of the (sum_{c=0}^5 2^c(2c+1)!!=348{,}667 ) word/rotation pairs was compared individually by the two tests; the table reports the per-(c) counts. (The per-row counts, rather than the aggregate, are the canonical result.)

## Root scalar guard

The audit deliberately checks (a^Ta=0) in addition to (B^2=B) and (Ba=0). This scalar is automatic for the target figure-eight because its number of mixed crossings is (pq-4), which is even. It is **not** automatic for an arbitrary rooted word.

The built-in guard uses the word ((R,x,R,x)). Here (A=[0]), (a=[1]), and (D=[0]), so (B^2=B) and (Ba=0) hold, but (a^Ta=1). The corresponding ribbon rotation has only (F=2) faces, whereas a sphere would require (F=4). Thus omitting the scalar from a general rooted-word statement creates a false positive. This does not affect even (p,q), but it is an important hypothesis audit.

## What this establishes—and what it does not

This independently supports the finite root-augmented circuit-nullity criterion and its rotation reconstruction through (c=5), including the extra root scalar. It does not prove the all-(c) sufficiency argument; that still rests on the written flag/rotation construction and circuit-nullity theorem in `exact_rooted_interlacement_criterion.md`.

It also does not attack the remaining constrained block system for arbitrary even (p,q). In particular, none of the 592 positive rooted words at (c=5) is claimed to have the two-lobe crossing-order structure required by a figure-eight, and no positive assignment here is a counterexample to Conway's conjecture.
