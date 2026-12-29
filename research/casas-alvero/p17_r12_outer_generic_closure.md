# Final generic paired p17 r12 outer exclusion (09:57 UTC)

This is the last generic repeated nonzero phase branch of masks 6592 / 6400, after all other outer branches in p17_r12_outer_algebra_checkpoint_0945.md and independent inner exclusions.

Normalize b=x11=x15=1. Let a=x10,c=x9 be distinct nonzero phases, neither1. Repeated H root at1 gives C=(z−1)^2(z−a)(z−c) | H. Let c10=13a+2a²,c9=−10c10 c+14c²+c³, Qhigh=c10 z⁴+5z⁵+z⁶, R=z11 mod C,N=Qhigh mod C,D=R3,A=N3+c9. Then K D=A. Exceptional D=A=0 independently excluded by arithmetic (all actual phase cases). For D≠0, scaled H=D(Qhigh−N)+A(R−z11). Outer requires K≠0, so also A≠0.

Define Q_i as Hasse derivative i of z6 times low-degree P (coefficients z0..6 of scaled H), with Q_i represented after removing the irrelevant power z^(6−i) if needed. F6=Res_z(Q6,H),F7=Res_z(Q7,zH),F8=Res_z(Q8,zH). These are necessary for y6 nonzero and y7/y8 shared root or zero.

Verifier source p17_r12_outer_generic_fft_verifier.js reconstructs scaled H and F_i via exact GF17⁴ interpolation. First Sylvester support maxima in a/c: F6,F7=156/163 and F8=146/152, independently audited. Grid160×174 exact, all coefficients in F17. Strip a*c from F6 (a,c nonzero). Exact arrays checkpoint p17_r12_outer_generic_Fi_checkpoint.json; independent agent directly matched all90 resultant evaluations at30 extension-field points.

Second resultants R67=Res_c(F6,F7),R68=Res_c(F6,F8). Hungarian max assignment degree bounds27736,25770 in a (p17_r12_outer_generic_bounds.js). Exact GF17⁴ multiplicative grid length27840 sufficient; four coset files p17_r12_outer_generic_coset{0,1,2,3}.json contain all values, coset3 independently direct-evaluated rather than FFT. Fixed nominal resultant degrees handle leading coefficient specialization. Combine inverse DFT gives R67 degree27493,R68 degree25584, coefficients all in F17. Joint gcd degree6541, saved p17_r12_outer_generic_joint_gcd.json. Independent arithmetic agent reproduced degree/gcd.

Exact factorization of joint gcd, ascending base17 coefficient strings (digits 0..9,a..g):
- g1 exponent1
- 31 exponent2
- 91 exponent276
- 1e1 exponent1
- b01 exponent1
- 211 exponent1
- gg5d511 exponent272
- 5f7a33a1 exponent272
- e60550a4b71 exponent272

These factors are irreducible, radical degree32. For each quotient field GF17[a]/factor, evaluate all three original bivariate F_i (after allowed a*c removal in F6) in c and compute monic gcd_c(F6,F7,F8). For factors g1,31,1e1,b01,211 the gcd is1; for factors91,gg5d511,5f7a33a1,e60550a4b71 it has degree16 and is entirely removed by repeatedly dividing gcd with D. Thus no common root with D≠0. This is stronger than needed (no need to strip A or c-collision factors). Candidate verification code p17_r12_outer_generic_candidate_verifier.js; optional DDF/EDF helper p17_r12_outer_generic_factor_verifier.js.

Consequently the generic repeated nonzero b outer branch contains no witness. All paired outer cases are excluded. Combined with independently established paired all-marked-inner exclusions (arithmetic, r3audit, geometry), masks 6592 and 6400 are closed provisionally pending final coordinator audit of the complete chain.

This is a finite degree20 branch result, not a proof of unrestricted Casas–Alvero.
