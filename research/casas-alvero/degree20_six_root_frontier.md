# Degree 20: exact setup for exactly six distinct roots

**Status:** the six-root equations and exhaustive indexing are formalised in Python and regression-tested. No six-root case has yet been eliminated.

## 1. Why six roots are the next target

The five-distinct-root attack in this research track leaves exactly six distinct roots as the next degree-20 stratum. This note does not use the proposed global multiplicity-six bound. If a degree-20 polynomial has exactly six distinct roots with positive multiplicities summing to 20, every multiplicity is at most 15.

Let the six distinct roots be alpha_0,...,alpha_5, with multiplicities m_0,...,m_5. The nineteenth Hasse derivative of a monic degree-20 polynomial is linear. Its unique root is the weighted centroid, and the order-19 Casas-Alvero condition makes that centroid a root. Translate it to zero. Among the five non-centroid roots, choose one of maximal multiplicity and scale it to one. Write the roots as

    (alpha_0,...,alpha_5) = (0,1,x,y,z,w).

The centroid identity becomes

    m_1 + m_2 x + m_3 y + m_4 z + m_5 w = 0,

so, in any characteristic not dividing m_5,

    w = -(m_1 + m_2 x + m_3 y + m_4 z) / m_5.

There are exactly three free variables.

## 2. Four uniform Hasse equations

For a root alpha_j define Delta_j to be the multiset containing m_l copies of alpha_j-alpha_l for each l != j. Expanding at that root gives

    f(alpha_j + T)
      = T^m_j * product_{l != j} (alpha_j - alpha_l + T)^m_l.

Because m_j <= 15, the Hasse derivatives of orders 15, 16, 17 and 18 are all at or above the multiplicity at every root. Their values are therefore

    H^[k] f(alpha_j) = e_(20-k)(Delta_j),  k in {15,16,17,18},

where e_r denotes the r-th elementary symmetric function of the displayed multiset. In particular, the four equations have elementary-symmetric degrees 5, 4, 3 and 2, respectively.

For each ordered witness choice

    (j_18, j_17, j_16, j_15) in {0,1,2,3,4,5}^4,

a hypothetical six-root CA polynomial must satisfy

    e_2(Delta_(j_18)) = 0,
    e_3(Delta_(j_17)) = 0,
    e_4(Delta_(j_16)) = 0,
    e_5(Delta_(j_15)) = 0,

after substituting the centroid equation for w. Thus every fixed multiplicity/witness pattern gives four explicit polynomials in F_p[x,y,z] for any prime p > 15.

## 3. Moment compression of the four equations

The elementary-symmetric equations admit a substantially smaller representation. Put

    mu_r = sum_j m_j * alpha_j^r,   mu_0 = 20,   mu_1 = 0.

For a proposed witness root t = alpha_j, the power sums of its root-difference multiset are

    p_r(t) = sum_l m_l * (t-alpha_l)^r
           = sum_{s=0}^r (-1)^s * binom(r,s) * t^(r-s) * mu_s.

Newton's identities recover the elementary symmetric functions:

    q * e_q = sum_{r=1}^q (-1)^(r-1) * e_(q-r) * p_r,
    e_0 = 1.

Consequently the four witness equations can be written using only the first five weighted moments. Explicitly, the equations for derivative orders 18, 17, 16 and 15 are respectively

    2 e_2 = 380 t^2 - mu_2 = 0,

    3 e_3 = 3420 t^3 - 27 mu_2 t - mu_3 = 0,

    24 e_4 = 3 mu_2^2 - 1836 mu_2 t^2 - 136 mu_3 t
             - 6 mu_4 + 116280 t^4 = 0,

    30 e_5 = 60 mu_2^2 t + 5 mu_2 mu_3 - 12240 mu_2 t^3
             - 1360 mu_3 t^2 - 120 mu_4 t - 6 mu_5
             + 465120 t^5 = 0.

The factors 2, 3, 24 and 30 are invertible in each proposed screening characteristic p > 15. The order-18 condition is especially simple: its witness root must satisfy 380 t^2 = mu_2. This may help classify witness assignments before any three-variable Gröbner computation.

The implementation now contains two equation builders: a repeated-factor elementary-symmetric recurrence and a weighted-moment / Newton-identity recurrence. The regression test compares both builders and a direct shifted-polynomial coefficient expansion for every one of the six possible witness roots and all four derivative orders in a sample six-root configuration. The moment form is an algebraic compression, not an exclusion by itself.

## 4. Exhaustive index counts

The script degree20_six_root_setup.py enumerates:

- 90 nonincreasing six-part multiplicity profiles of 20;
- 324 canonical coordinate charts: choose the centroid-root multiplicity, choose a root of maximal multiplicity among the other five as the root scaled to one, then sort the remaining four multiplicities;
- 419,904 raw witness systems in those charts, before symmetry reduction;
- 186,759 inequivalent witness systems after quotienting by permutations of the four remaining roots that preserve their multiplicities.

The chart reduction is exhaustive: every six-root polynomial has a centroid root, and at least one of its other five roots has maximal multiplicity, so that root can be scaled to one. Repeated occurrences of the centroid multiplicity produce the same chart and are counted only once.

For a fixed chart, a permutation of roots 2,...,5 preserving their multiplicities merely relabels the remaining roots. It induces an invertible affine change of the three free coordinates after the centroid equation eliminates w; invertibility follows because every multiplicity is nonzero modulo p for p>15. The equations for a witness assignment are carried to those for its relabelled assignment. The implementation retains the lexicographically least assignment in each orbit and tests that all 6^4 raw assignments are covered.

## 5. Characteristic-zero transfer route

A possible exact strategy is to show, for every one of the 186,759 inequivalent systems, that its four equations generate the unit ideal over the algebraic closure of some prime field of characteristic p > 15. Such a certificate would exclude the corresponding characteristic-zero system as well:

1. A nonempty fixed witness stratum is a locally closed set defined over Q. If it has a complex point, it has an algebraic point by the existence of closed points on nonempty finite-type Q-schemes.
2. Extend a p-adic valuation to the number field generated by the normalized root coordinates.
3. Among the five nonzero differences from the centroid, choose one of minimal valuation and scale it to one. All other normalized root differences are then integral.
4. Since p > 15, all multiplicities remain invertible in the residue field, so the centroid equation still eliminates w after reduction.
5. A common zero in characteristic zero would reduce to a common zero of the four equations over the algebraic closure of the residue field, contradicting a unit-ideal certificate.

This is a proof strategy, not a completed certificate. The unresolved technical task is to find an efficient exact three-variable elimination method and run it exhaustively. A finite-field point search is not enough: the certificate must exclude solutions over the algebraic closure, for example by a verified Gröbner basis equal to {1} or another exact elimination identity.

## 6. Reproducibility and scope

The module constructs each Hasse equation using the elementary-symmetric recurrence. The regression test independently computes the relevant coefficient in the shifted polynomial product and checks agreement for all six possible witness roots and all four derivative orders in a sample multiplicity configuration. It also checks the centroid identity the exhaustive chart and witness-orbit counts, and the symmetry-orbit coverage.

Run:

    python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_setup.py" -v

This work establishes the finite system to be attacked. It does not prove that the systems have no solutions, does not exclude six distinct roots, does not prove degree 20, and does not solve the unrestricted Casas-Alvero conjecture.
