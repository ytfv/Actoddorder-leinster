# Uniform uniqueness of the rooted idempotent diagonal

**Status: proved structural reduction; not a proof of Conway's conjecture.**

This note derives a consequence of the full matrix system which is uniform in both even lobe lengths.

## Theorem 1 — the interlacement graph is connected

Let (p,q\ge 6) be even. Index the first lobe's edges
\[
e_0,e_1,\ldots,e_{p-1}
\]
and the second lobe's edges
\[
f_0,f_1,\ldots,f_{q-1}
\]
in the order traversed by the concatenated Euler circuit. A mixed crossing is labelled by a cell ((i,j)), meaning the crossing of (e_i) with (f_j). The four cells with (i\in\{0,p-1\}) and (j\in\{0,q-1\}) are absent because those edge pairs share the root.

Let (G(A)) be the graph on all ordinary crossing symbols, with an edge when the two symbols interlace in the Euler word.

Then (G(A)) is connected for every legal choice of crossing orders.

### Proof

First consider only mixed labels. Let
\[
S=([0,p-1]\times[0,q-1])\setminus
\{(0,0),(0,q-1),(p-1,0),(p-1,q-1)\}.
\]
If (i<k) and (j<l), the two mixed crossings ((i,j)) and ((k,l)) necessarily occur in the order
\[
(i,j)_A,\ (k,l)_A,\ (i,j)_B,\ (k,l)_B
\]
in the concatenated Euler word. Their endpoints alternate, so (A_{(i,j),(k,l)}=1). The same holds when both inequalities are reversed. Crucially, this is independent of every within-edge crossing order.

Thus (G(A)[S]) contains the strict product-order comparability graph: two cells are joined whenever both coordinates increase or both decrease.

That comparability graph is connected. For completeness, every cell connects to ((1,1)) by the following short paths (all displayed cells are in (S)):

- If (i>1,j>1), it is adjacent directly to ((1,1)).
- If (i=0) or (i=1), and (j\le q-2), use ((i,j)\to(2,j+1)\to(1,1)), except that for (i=1,j=1) the cell is already the anchor. The case ((1,q-1)) uses ((1,q-1)\to(0,q-2)\to(2,q-1)\to(1,1)).
- If (j=0) or (j=1), and (i\le p-2), use ((i,j)\to(i+1,2)\to(1,1)), except at the anchor. The remaining cell ((p-1,1)) uses ((p-1,1)\to(p-2,0)\to(p-1,2)\to(1,1)).

Cases in the second and third bullets that also satisfy the first bullet can of course use the direct edge. The four omitted corners are the only cells not covered.

Now attach every self-crossing symbol. If it is a first-lobe crossing between (e_i,e_k), write (i<k). Since the pair is nonadjacent, (k-i\ge2), and (i+1\in\{1,\ldots,p-2\}). The mixed crossing ((i+1,1)) exists. In the Euler word the four relevant appearances have order
\[
(e_i,e_k),\quad (i+1,1)_A,\quad (e_i,e_k),\quad (i+1,1)_B,
\]
more simply: the self-crossing's first appearance on (e_i), then the mixed crossing's first appearance on (e_{i+1}), then the self-crossing's second appearance on (e_k), then the mixed crossing's second appearance on (f_1). Hence these two symbols interlace.

Similarly, for a second-lobe self-crossing between (f_j,f_l), (j<l), use mixed crossing ((1,j+1)). It exists because (1\le j+1\le q-2). Its two appearances alternate with the self-crossing's appearances on (f_j,f_l).

Every self-crossing vertex of (G(A)) therefore has a neighbour in the connected mixed subgraph. Hence (G(A)) is connected. \(\square\)

## Theorem 2 — at most one diagonal survives the root condition

Let (A) be the symmetric zero-diagonal interlacement matrix and write (D=\operatorname{diag}(d_1,\ldots,d_c)). Over \(\mathbb F_2\),
\[
(A+D)^2=A+D
\]
has the following entrywise consequences.

On the diagonal,
\[
(A^2)_{ii}=\sum_j A_{ij}=0,
\]
so every vertex of (G(A)) has even degree (the Gauss-even condition).

For distinct (i,j),
\[
(A^2)_{ij}+A_{ij}(d_i+d_j)=A_{ij}.
\]
Consequently:
- if (A_{ij}=0), then (i,j) must have an even number of common neighbours;
- if (A_{ij}=1), then
  \[
  d_i+d_j=1+(A^2)_{ij}.
  \]

The second equation prescribes the XOR difference of (d_i,d_j) on every edge of (G(A)). Since Theorem 1 makes (G(A)) connected, any two diagonal solutions differ by a constant vector: there are at most two, (D) and (D+I).

Both are indeed idempotent together or neither is, because
\[
(B+I)^2=B+I
\]
whenever (B^2=B).

Finally (a\ne0), since there are (pq-4\ge32) mixed crossings. The two candidates have root-kernel vectors
\[
(B+I)a=Ba+a.
\]
They cannot both vanish. Thus:

**For every legal crossing-order assignment, there is at most one diagonal (D) satisfying both (B^2=B) and (Ba=0).** \(\square\)

## Consequence for the exact search

The diagonal bits should not be treated as (c) independent choices. For a fixed crossing order:

1. Reject immediately if some interlacement degree is odd.
2. Reject if a nonedge of (G(A)) has an odd number of common neighbours.
3. Propagate (d_i+d_j=1+(A^2)_{ij}) along a spanning tree of (G(A)).
4. Check all remaining edge consistency equations.
5. Of the two global flips, retain only the one satisfying (Ba=0).

The companion JavaScript implements this propagation, performs a direct matrix verification of (B^2=B) and (Ba=0), and checks the mixed-grid connectivity construction for sample lengths.

This is a reduction of the diagonal search, **not** a uniform contradiction: the hard remaining problem is still to rule out every legal crossing-order assignment whose uniquely derived diagonal passes the full test. No drawing or counterexample is claimed.

## Reproduction

```sh
node diagonal_completion_unique.js --self-test
node diagonal_completion_unique.js --connectivity 6 8
node diagonal_completion_unique.js --connectivity 12 12
```

To check a concrete double-occurrence word, supply JSON of the form
```json
{ "word": [0,1,0,2,1,2], "mixed": [0,1,0] }
```
where each crossing label occurs twice and `mixed[i]` indicates whether crossing (i) is between the two lobes:
```sh
node diagonal_completion_unique.js --check word.json
```
