# Cofactor-residue-three deficiency bound up to 5Q (05:52 UTC)
Independently verified symbolic calculations by specialist and local SymPy. Uses Lemma3.1 and equations (3),(4) in https://hexagonmath.org/pdf/2612.04894v1. No literature novelty guarantee.

Let n=mQ, Q=p^a exact, p≥5, m≡3 modp,m>3. Then δ≥5Q provided p∉{5,7,11,13,17,31,43,107,109}. (Equivalently prime p≥7 outside the eight remaining exceptions.) Assume δ<5Q; floor(δ/Q)≤4<p (when p=5 still 4<p). Reduction H(X)=X³+3B X²+3C X+D satisfies D≠0 because otherwise the reduction has degree-at-most-two nonzero part excluded by existing G3 witness classification at r=3 (exception coefficient (r+1)(r²−2r−1)=8, nonzero). Normalize top3Q witness to1, H(1)=0. Set E=A4 (zero padding if L3), W=degree4Q witness residue (0 if padded); W either0 or H root.
D=−1−3B−3C, E=−(W^4+4BW³+6CW²+4DW). By first-digit congruence, L=12B+30C+22D+3E=0.
If B nonzero then H(−B)=0. If C nonzero then H and X²+2BX+C have common root. Factoring H(−B) and resultant:
H(−B)=(B+1)(2B²−2B−3C−1), Res_X(H,H'/3)=−(2B+C+1)²(3B²−2B−4C−1).
Hence enumerate exactly (B,C)=(0,0),(0,−1),(0,−1/4),(−1,0),(−1,1), or C=0 with F(B)=2B²−2B−1=0. Indeed if B,C nonzero, B≠−1 gives C=(2B²−2B−1)/3 and both resultant factors multiples of (B+1)^2 with nonzero scalars, impossible. If B=−1 and C≠0, C=1. If B=0,C≠0, C=−1 or−1/4.

Independent SymPy results, list W=0 L-value and resultants against irreducible or split H factors:
B,C=0,0: L(0)=−22; W−1:−13; W²+W+1:763=7*109.
0,−1: L(0)=14; W−1:5; W+2:86.
0,−1/4: L(0)=−13; W−1:−17/2; 2W+1:−217.
−1,0: L(0)=32; W−1:17; W²−2W−2:1936.
−1,1: L(0)=−4; W−1:−1.
C=0,F(B)=0: H=(W−1)(W+B)(W+2B+1) mod F. W=0,1,−B,−2B−1 gives L remainders −54B−22,−30B−13,−84B−133/4,−30B−13, resultants with F 428,218,5929/8,218. All nonzero over Q; denominators only2,3. Prime union exactly {5,7,11,13,17,31,43,107,109} among p≥5. These primes admit residual patterns; no characteristic-zero example implied.
Thus all permitted residue witnesses and extra-digit constraints contradict δ<5Q except this finite exceptional prime set. This is stronger than published 3Q row for most p and is not full CA.
