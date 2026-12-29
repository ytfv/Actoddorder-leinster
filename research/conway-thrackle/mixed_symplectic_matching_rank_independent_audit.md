# Independent replay of the symplectic matching-rank identity

29 December 2026. This uses `mixed_symplectic_matching_rank_independent_audit.js`, a second implementation with ordinary integer bit entries and Gaussian elimination over GF(2). It does not import or call the primary BigInt checker.

## Identity checked

For two total orders on (M) mixed symbols, construct their order matrices (K_A,K_B), restrict each to (1^\perp/\langle1\rangle), and calculate the rank of the commutator (P Q+Q P) directly. Independently, construct the four matching-union multigraphs and count their connected components (kappa_{00},kappa_{01},kappa_{10},kappa_{11}). For every tested pair the direct rank equals
[
M+2-(\kappa_{00}+\kappa_{01}+\kappa_{10}+\kappa_{11}).
]

## Independently reproduced counts

Running:

```sh
node mixed_symplectic_matching_rank_independent_audit.js
```

gives:

- All 576 pairs of total orders at (M=4): pass.
- All 518,400 pairs of total orders at (M=6): pass.
- 1,500 deterministic random total-order pairs for (M=8,10,12,16,32): pass.
- The same deterministic pseudo-random generator and legal block-order construction reproduce the rejection counts:
  - (p,q=(6,6)): 499/500 rejected by rank (>18); one order pair passes with rank (17) and (kappa=(4,4,4,5)).
  - ((6,8)): 200/200 rejected by rank (>29).
  - ((6,10)): 193/200 rejected by rank (>44).
  - ((8,8)): 200/200 rejected by rank (>40).

The (6,6) rank-passing pair is explicitly printed by the script. It only passes this rank bound; no self-crossing interval matrices (U,V) satisfying the full equations have been constructed, and there is no planar realization or thrackle counterexample.

This is an independent finite consistency check of the formula and of the sample counts. The all-order-pair proof is the linear-algebra argument in `mixed_symplectic_matching_rank.md`; finite checks do not replace that proof, nor do the sample rejections imply a universal rank bound.
