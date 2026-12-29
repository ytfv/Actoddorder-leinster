# Multiplicity five r6 centroid-y5 specials (checkpoint at pause)

All 167 free-y5 r6 cases are excluded in degree20_m5_r6_p19_nonspecial_proof.md, and local special mask 467 is now fully excluded by degree20_m5_r6_mask467_full_exclusion_E2_E5_20261229.md. Four centroid-y5 specials remain OPEN: 1043,1555,10375,10907. Latest exact reduction:

At outer minimum q, normalized residual P=z+c0, H=z+c0−(1+c0)z14, with c0=Σ K_i α_i and E1=Σ L_i α_i=0. Normalize any nonzero active phase to1; α_i=0 is allowed because actual root0 exists. For masks whose active variables are all zero phase, c0=0 and H=z(1−z13), with one deeper nonzero root possible, not automatically exact0. These deeper branches are not solved.

Exact linear L,K (asc index coefficient pairs) and binary b6:
[
  {
    "mask": 467,
    "F": [
      7,
      8,
      10,
      14,
      15,
      16,
      17,
      18
    ],
    "L": [
      [
        8,
        2
      ],
      [
        10,
        4
      ],
      [
        18,
        13
      ]
    ],
    "K": [
      [
        8,
        16
      ],
      [
        10,
        15
      ],
      [
        18,
        1
      ]
    ],
    "b6": 15
  },
  {
    "mask": 1043,
    "F": [
      7,
      8,
      10,
      11,
      12,
      13,
      14,
      16,
      17,
      18
    ],
    "L": [
      [
        8,
        8
      ],
      [
        14,
        15
      ],
      [
        18,
        15
      ]
    ],
    "K": [
      [
        8,
        6
      ],
      [
        14,
        18
      ],
      [
        18,
        8
      ]
    ],
    "b6": 8
  },
  {
    "mask": 1555,
    "F": [
      7,
      8,
      10,
      11,
      12,
      13,
      16,
      17,
      18
    ],
    "L": [
      [
        8,
        8
      ],
      [
        18,
        11
      ]
    ],
    "K": [
      [
        8,
        6
      ],
      [
        18,
        7
      ]
    ],
    "b6": 8
  },
  {
    "mask": 10375,
    "F": [
      8,
      9,
      10,
      11,
      13,
      14,
      15,
      17
    ],
    "L": [
      [
        11,
        10
      ],
      [
        15,
        8
      ],
      [
        17,
        1
      ]
    ],
    "K": [
      [
        11,
        15
      ],
      [
        15,
        14
      ],
      [
        17,
        3
      ]
    ],
    "b6": 15
  },
  {
    "mask": 10907,
    "F": [
      7,
      10,
      11,
      13,
      15,
      17
    ],
    "L": [
      [
        7,
        6
      ],
      [
        11,
        9
      ],
      [
        13,
        9
      ],
      [
        15,
        4
      ],
      [
        17,
        10
      ]
    ],
    "K": [
      [
        7,
        1
      ],
      [
        11,
        6
      ],
      [
        13,
        7
      ],
      [
        15,
        4
      ],
      [
        17,
        14
      ]
    ],
    "b6": 5
  }
]

For at most three active variables, solve E1, normalize first nonzero active phase to1, impose α_i H(α_i)=0 and exact univariate gcd. Nonzero-active projected possibilities:
 467: α8=α10=α18=1, c0=13.
 1043: α8=1, (α14,α18)=(1,1) c0=13, or (0,2) c0=3.
 1555: α8=α18=1, c0=13.
 10375: α11=α15=α17=1, c0=13.
 10907 has five active variables; not yet classified.

c0=13 is the same squarefree H=z−6+5z14 used in the nonspecial theorem; all active phases equal and E1 group balances. c0=3 gives squarefree H=z+3−4z14 with factors [17,1],[18,1],[5,1],[8,8,5,6,6,8,1,1,6,17,17,1] ascending monic (degrees 1,1,1,11). Its E1 shifts are not group-balanced. For further lifting special P, c0 first correction γ=Σ K_i a_i+B(α), where B=(A5 b5^(2)−c0 A6 b6^(1))/(A6 b6^(0)). With c7=q λ, H1(z)=γ(1−z14)+λ(z²−z14)+(1+c0)z14(z−1). Each simple nonzero phase correction a_i=−H1(α_i)/H0'(α_i), active phase zero exact0 for c0≠0. This gives a coupled linear equation for γ. **Update 29 December 2026:** the nonzero-active (c_0=13) branch of mask (J=1555) is now excluded by [degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.md](degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.md), with an exact standard-library verifier [degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.py](degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.py). The all-zero-active (c_0=0) deeper-root branch remains open; no complete special mask has yet been excluded. User switched priority before additional lifts.


## Update 29 December 2026: exact nonzero-active E2 exclusions

The entire nonzero-active (c0=13) branch of the formerly special mask J=467 is now excluded by [degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md](degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md). Unlike the first restricted E/F certificates, this new proof retains every leading phase of the five inactive free indices. It derives E2 exactly and applies a degree-30 resultant plus an explicit F19 Bezout identity. The all-zero-active (c0=0) branch of J=467 remains open.

The nonzero-active (c0=13) branch of J=1555 was independently excluded by [degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.md](degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.md); its c0=0 branch remains open. These are branch exclusions only for the remaining four masks 1043,1555,10375,10907. The local mask 467 is fully excluded by the E2-resultant plus E2-E5/deeper-root proof linked above.


**Further update 29 December 2026 — mask 1555, zero-outer-phase subbranch:** the subbranch in which every free witness has zero outer phase is now excluded by [degree20_m5_r6_mask1555_deeper_branch_bezout_20261229.md](degree20_m5_r6_mask1555_deeper_branch_bezout_20261229.md). Its 511 nonempty assignments \(y_i\in\{0,t\}\) have modular Bézout certificates, and the empty assignment has \(E=17\,665\,471\,255\ne0\). The mixed \(c_0=0\) branches with at least one free witness in a nonzero thirteenth-root phase remain open. Thus mask 1555 is still not wholly excluded.


**Further update 29 December 2026 — local mask 467 fully excluded:** the (c_0=13) branch is covered by the exact E2/resultant proof. For (c_0=0), the recurrence's successive homogeneous forms give (E_2=7\alpha_7^2+18\alpha_{17}^2), then (E_3=18\alpha_{16}^3), (E_4=5\alpha_{15}^4), and (E_5=18\alpha_{15}^5+17\alpha_{14}\alpha_{15}^4+8\alpha_{14}^5) after the prior forced-zero phases. Thus all eight free outer phases are zero. The Newton polygon leaves only the exact root 0 and one distinct deeper nonzero root (t), and the 256-assignment modular Bezout verifier excludes all actual witness identities. See [full exclusion proof](degree20_m5_r6_mask467_full_exclusion_E2_E5_20261229.md) and [exact E2--E5 verifier](degree20_m5_r6_mask467_mixed_phase_E2_E5_20261229.py). The remaining centroid-y5 special masks are 1043, 1555, 10375, and 10907.
