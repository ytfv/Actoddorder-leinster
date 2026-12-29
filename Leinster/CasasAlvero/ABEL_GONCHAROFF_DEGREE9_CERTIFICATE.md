# Degree-8 and degree-9 Abel–Goncharoff Jacobian certificates

Date: 2026-12-29

## Statement tested

For each normalized word j=(1,j_2,...,j_n) with j_i in {1,...,n}, let

- alpha_1=1, alpha_2=0, and alpha_k=k-1 for 3<=k<=n;
- gamma_0=0 and gamma_i=alpha_{j_i};
- F_{n+1}(X)=(n+1)!, F_i(X)=integral from gamma_i to X of F_{i+1}(t)dt;
- P(X)=X*product_{k=1}^n(X-alpha_k), and r(X)=F_0(X)/X-P(X)/X.

Let Delta_j be the determinant whose columns are the coefficient vector of r and its n-1 partial derivatives with respect to alpha_2,...,alpha_n.

The finite-degree lower bound tested is

    |Delta_j| >= C_n,   C_n=(n-1)! * product_{k=1}^{n-3} k!.

The constant word j=(1,...,1) has |Delta_j|=C_n by the Lagrange evaluation calculation in GHOSH_V2_JACOBIAN_DUAL_BASIS.md.

## Exact results

| n | Number of normalized words | Method | Minimum | Equality words |
|---:|---:|---|---:|---|
| 3 | 9 | exact integer Bareiss | 2 | (1,1,1), (1,1,2) |
| 4 | 64 | exact integer Bareiss | 6 | (1,1,1,1) |
| 5 | 625 | exact integer Bareiss | 48 | (1,1,1,1,1) |
| 6 | 7,776 | exact integer Bareiss | 1,440 | (1,1,1,1,1,1) |
| 7 | 117,649 | exact integer Bareiss | 207,360 | (1,1,1,1,1,1,1) |
| 8 | 2,097,152 | two-prime CRT certificate | 174,182,400 | (1,1,1,1,1,1,1,1) |
| 9 | 43,046,721 | two-prime CRT plus 42 exact checks | 1,003,290,624,000 | (1,1,1,1,1,1,1,1,1) |

For n=8, every word was directly certified by the centered CRT residue; there were no ambiguous cases.

For n=9, 43,046,679 words were directly certified by the centered CRT residue. The remaining 42 words had centered residue of absolute value below C_9 and were checked exactly with arbitrary-precision integer Bareiss elimination. Every one of those 42 exact determinants has absolute value at least

    22,643,600,978,432,559,894,174,720,000,

which is attained as the minimum among the 42 ambiguous cases at code 6576406, word 182244442. This is much larger than C_9.

Only code 0, the all-ones word, has centered CRT residue of absolute value exactly C_n in degrees 8 and 9. Since an actual determinant of absolute value C_n would have that same centered residue (the CRT modulus exceeds 2C_n), equality is unique.

## Modular certificate logic

The C++ checker uses the two primes

    p_1 = 2,147,483,647,   p_2 = 1,000,000,007,
    M = p_1*p_2 = 2,147,483,662,032,385,529.

For n=8 and n=9, M>2C_n. It computes Delta_j modulo both primes, combines the residues by the Chinese remainder theorem, and takes the unique centered representative r_j in (-M/2,M/2]. If |r_j|>=C_n, then |Delta_j|>=C_n: otherwise |Delta_j|<C_n<M/2 would force Delta_j=r_j as integers, a contradiction.

If |r_j|<C_n, the modular information alone is inconclusive. There are no such cases in degree 8. There are exactly 42 in degree 9; their exact values are listed below and can be independently recomputed with the --codes mode of abel_goncharoff_dominance.py.

The modular recurrence is the same integer iterated-integral/Jacobian recurrence as the Python checker, reduced modulo p. Every division by k+1 is replaced by multiplication by its inverse modulo p; both primes exceed n+1. The determinant is computed by Gaussian elimination. The C++ implementation batches pivot inversions across 4096 matrices to make the exhaustive enumeration practical.

## Reproduction

Compile the modular checker:

    g++ -O3 -std=c++20 abel_goncharoff_modular.cpp -o abel_goncharoff_modular

Degree 8 is a single run:

    ./abel_goncharoff_modular 8

Degree 9 was processed in consecutive chunks of 1,000,000 codes, with the final chunk starting at 42,000,000 and containing 1,046,721 codes:

    ./abel_goncharoff_modular 9 START COUNT

The code index is the base-9 encoding of j_2,...,j_9, with each digit plus one giving the corresponding label. Code 0 is the all-ones word.

Recompute all 42 ambiguous exact determinants using arbitrary-precision Python integers:

    python abel_goncharoff_dominance.py 9 --codes \
      559320 1925158 2807938 4300142 5504104 5753054 6077292 6576406 6648892 \
      9540031 10523191 10573217 11913969 11973187 12041336 13399424 14994074 \
      17403751 19346155 25226243 25732633 26125955 26617696 27128502 27686953 \
      31338639 32247943 32607958 33823084 34884830 34906443 35087623 36100937 \
      37170139 38189784 38694643 38954735 39221093 40001914 40401800 40572201 42922289

## Degree-9 ambiguous exact checks

Each row gives the base-9 code, normalized word, and exact arbitrary-precision determinant Delta. These are exactly the 42 words whose centered CRT representative has absolute value below C_9:

| Code | Word | Exact determinant Delta |
|---:|:---:|---:|
| 559320 | 172335121 | 173405139912933337268011008000 |
| 1925158 | 154846641 | -971543859438924572217102191149056000 |
| 2807938 | 129795361 | 393890058704198953864278588958418260131840000 |
| 4300142 | 162748191 | -7799849437638228481916260948599856285605387264000 |
| 5504104 | 129292422 | 1590963937118360039825336368290816000 |
| 5753054 | 134784822 | 3259320553508016812344945481050866584064000 |
| 6077292 | 173539432 | 374932482876770621883156420105980095488000 |
| 6576406 | 182244442 | -22643600978432559894174720000 |
| 6648892 | 181646542 | -202039149277586464446258814464000 |
| 9540031 | 152516992 | -4983701923046070133311004109529136128000 |
| 10523191 | 159192823 | -86797575686160062228824325549867953152000 |
| 10573217 | 195751923 | -12742840336558510464249599261101707264000 |
| 11913969 | 141987453 | 172124103126382282513006072510464000 |
| 11973187 | 122297553 | 3928930510879721538065387520000 |
| 12041336 | 135639653 | -22437577118046793928697889868021760000 |
| 13399424 | 199539283 | -103239959511577849309014773900951408431104000 |
| 14994074 | 131149224 | -2446077000831166759568428800000 |
| 17403751 | 122567764 | 236934945058949585867537620992000 |
| 19346155 | 184966415 | 1818213180121954193821821828303869952000 |
| 25226243 | 191982536 | 29903181836643755349701363700701184000 |
| 25732633 | 158518446 | -1031807280483155325263576846598144000 |
| 26125955 | 196115256 | 2211262059312155177689184098108416000 |
| 26617696 | 185697166 | -5041630492025979485132303331613851648000 |
| 27128502 | 118384176 | 12080258743484109413005415544324096000 |
| 27686953 | 123498186 | -333183915868662812803791502080294912000 |
| 31338639 | 118557957 | -8175668805405456052995924480000 |
| 32247943 | 187812777 | -258868949054875891460192359305216000 |
| 32607958 | 154792487 | -15107781139902784012862525162383535846400000 |
| 33823084 | 159528618 | -443174424680175779388407782152974717952000 |
| 34884830 | 139997638 | 4489816340019678516349957156985542656000 |
| 34906443 | 177632738 | 1945316669931390603428252807519766528000 |
| 35087623 | 185292148 | 58358528938936215216476643179035533312000 |
| 36100937 | 136244958 | 3911094060962647434238186981331917824000 |
| 37170139 | 156835978 | 35191858628819203286064320136706560000 |
| 38189784 | 148577898 | 25244844744319265007438907392000 |
| 38694643 | 186173819 | 374719300721921272797802115674523087496192000 |
| 38954735 | 196837329 | 81890867137585023088120698901174695126251520000 |
| 39221093 | 131392829 | 4697930271930331152231529704926208000 |
| 40001914 | 128394349 | -3629518306831119660505254791594237952000 |
| 40401800 | 196882159 | 960922643338711128576795292345378590720000 |
| 40572201 | 144681459 | 425797692727630300837131556154880000 |
| 42922289 | 138319799 | 32191543304610034791048342664135680000 |

The values can be independently recomputed with the `--codes` mode of `abel_goncharoff_dominance.py` using the 42 code integers in the first column.

## Scope

This proves the stated Jacobian lower bound at the specified universal test point for every normalized word in degrees 3 through 9. It does not prove the bound for arbitrary n. Even an all-degree proof would address only the projective-dominance step investigated in the Ghosh v2 argument; it would not by itself prove the Casas–Alvero conjecture. The v3 conditional argument and its Hypothesis L audit remain separate.

No unconditional Casas–Alvero solution is claimed.