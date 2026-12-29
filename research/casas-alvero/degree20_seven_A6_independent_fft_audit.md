# A6 final FFT independent audit (05:39 UTC)

All 68 seven-support masks are now independently verified excluded (in addition to ≤6 support frontier). A degree-20 counterexample must have at least eight nonleading coefficients, i.e. at least nine terms. This does NOT prove degree20 or unrestricted Casas–Alvero.

Independent reconstruction used a separate vectorized NumPy GF19^6 implementation (primitive generator22, exact log/exp tables, mixed radix DFT, batched Euclidean fixed-degree resultants) on the read-only cloud computer. Runtime about 10 seconds. It did not reuse specialist implementation.

Stage1 shapes Rv/Ra=(351 z-coeffs,61 w-coeffs), C=(20,21); content divisions yield Rv330×61, Ra329×61, C18×19. Stage2 grid7560, leading drops 33 Rv / 6 Ra (all accounted including zero-difference drops), C none. Inverse transform degrees 5956 and 5938. Exact monic gcd degree976 equals coefficient-for-coefficient
(z−12) H3 H4 H8 Φ17factor1^60 Φ17factor2^60,
H3=[3,18,3,1], H4=[17,5,4,18,1], H8=[7,8,12,16,16,15,12,1,1] ascending coefficients over GF19. All fibers were independently audited and excluded, including a=0 branch. See degree20_seven_A6_final_certificate.md for formulas, stage bounds and fiber lifts and research_handoff_0534.md for smaller label-count branches.

Conclusion: A6 fully excluded; seven-support frontier closed. No result for ≥8 supports in general. Continue all-degree proof attack rather than overinterpreting finite progress.
