# Six-copy amalgam: disjoint axis bands and all-word high-complexity syllable exclusion

Dec 30 2026. This concerns the subsidiary candidate K only. It does NOT imply real discreteness of K, because single-A syllables are not covered.

Use c=1/216, a=c/(1-c²), b=1+a², r=36; t=D_3 scales slope by r³. Define
  P_i^σ = { x: sign(x)=σ, |x|∈∪_{j∈Z}[c r^(i+3j)/3,3c r^(i+3j)] },
 i=0,1,2, σ=±.
The six sets are pairwise disjoint (r>9), avoid 0,∞, and are t-invariant. B(x)=−1/x sends P_i^σ to P_{−i mod3}^{−σ}, because c^-2=r³. Let E_i^+=D_i E D_i^-1, E_i^−=D_i B E B^-1 D_i^-1, where E=<A,t>≅C2*C3. Their common edge is <t>. For E use shortest A-count expression after stripping exterior t-powers:
  A D_{3n1} A ... D_{3nk} A.
Every internal gap has |3n_j|≥6 by A²=1 and (At)^3=1, its inverse version. This applies to every nonedge element. A sends both axes to a,b/a. Both of these, and both narrow reset components [a/2,3a/2], [b/(2a),3b/(2a)], belong to P_0^+ (divide high component by r³; use b/a²=r³−1+r^-3). Since every internal gap is long, previous exact reset proof sends J={a/2≤|x|≤2b/a} to the narrow components. Reinsert the exterior powers of t. Thus EVERY nonedge element of E_i^σ sends BOTH coordinate axes into its own P_i^σ.

## Exact pairwise intersection
If g belongs to two distinct E_i^σ copies, and is not in <t>, its coordinate axis image belongs to both corresponding bands, contradiction. Hence any pair of distinct copies intersects exactly in the common edge group. This is stronger than faithfulness of the opposite two-copy amalgams in the sense that it supplies the actual edge intersections even between the previously uncontrolled same-orientation copies. It excludes all extra relations of two nonedge syllables, but does not alone give amalgam faithfulness.

## High-complexity syllables act as relative ping-pong maps
For any x in one of the five bands other than P_0^+, and any integer j, the initial rightmost A D_{3j} maps x into J.

Proof: negative x is sent by A to (a,b/a). For positive x in P_i^+, i=1,2, the argument y=D_{3j}x lies in [c r^n/3,3c r^n] for n≡i mod3. If n≤−1, then 0<y≤3c/r<a/4, so A(y) is in the high reset component. For n=1 or2, 12c≤y≤3cr²=18, and 12c>2a, 18<b/(2a). Hence A(y)=a−1/(y−a) is negative with |A(y)|≥2a/b−a>a/2 and |A(y)|≤1/a<2b/a. If n≥4, y≥c r⁴/3=2592>a+2/a, and A(y) lies in the low reset component. These cases exhaust n prime to3.

Now if a nonedge syllable of E has at least two A factors in its shortest expression, its next internal long gap acts on J and resets into P_0^+; all further internal gaps remain long. Exterior t-powers preserve the band. Conjugating by D_i or D_i B gives: every nonedge syllable of any E_i^σ whose shortest A-count≥2 sends the other five bands into its own band. The same also holds for each syllable of shortest A-count≥1 when applied directly to either coordinate axis (as above).

Consequently every nonempty reduced normal form in the six-copy amalgam in which all syllables except possibly the rightmost have shortest A-count≥2 represents a nonedge element of K. Indeed start at an axis, rightmost syllable enters its band, successive syllables belong to different copies and therefore send into their own disjoint bands, and the surviving leftmost band cannot contain an axis. The possible edge power at far right fixes the axis. This is an exact all-word theorem, independent of total syllable count, including arbitrarily long interactions of different i copies. In particular any extra reduced relation must contain a single-A syllable other than the rightmost. For a cyclically reduced relation it actually needs at least TWO single-A syllables (otherwise cyclically rotate the sole such syllable to the rightmost).

Single-A syllables may leave their own band when acting on a different band: a short positive input produces a negative output, and on negative input the image may be in the wide intermediate positive interval. No claim of unrestricted faithfulness follows. In particular this partial ping-pong statement cannot imply real discreteness, since K is already real dense. No original Springer U witness.
