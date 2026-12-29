#!/usr/bin/env python3
"""Degree-20 six-root refinement from the p=17 centroid fibre.

Import the exact 13-profile p=2/p=5/p=19 census, then apply the necessary
p=17 condition proved in degree20_six_root_p17_centroid_sieve.md:
the five non-centroid multiplicities must have a nonempty subset summing to 2.

This is a finite exact profile filter. The p-adic integral-model transfer and
the characteristic-17 Hasse-CA argument are mathematical inputs described
in the accompanying note; this script checks only the resulting arithmetic.
"""

from degree20_six_root_profiles import EXPECTED as THREE_PRIME_PROFILES

EXPECTED_EXCLUDED = {
    (1, 1, 3, 4, 5, 6),
    (1, 1, 3, 5, 5, 5),
    (1, 1, 4, 4, 4, 6),
    (1, 1, 4, 4, 5, 5),
    (1, 3, 3, 3, 5, 5),
    (1, 3, 3, 4, 4, 5),
}

EXPECTED_SURVIVORS = {
    (1, 1, 2, 5, 5, 6),
    (1, 2, 2, 4, 5, 6),
    (1, 2, 2, 5, 5, 5),
    (1, 2, 3, 3, 5, 6),
    (1, 2, 3, 4, 4, 6),
    (1, 2, 3, 4, 5, 5),
    (1, 2, 4, 4, 4, 5),
}


def has_noncentroid_subset_sum_two(profile):
    """The first part is the simple centroid; inspect the other five roots."""
    noncentroid = profile[1:]
    return 2 in noncentroid or noncentroid.count(1) >= 2


def main():
    profiles = set(THREE_PRIME_PROFILES)
    assert len(profiles) == 13

    excluded = {
        profile for profile in profiles
        if not has_noncentroid_subset_sum_two(profile)
    }
    survivors = profiles - excluded

    assert excluded == EXPECTED_EXCLUDED, sorted(excluded)
    assert survivors == EXPECTED_SURVIVORS, sorted(survivors)
    assert len(survivors) == 7

    print("p=2,p=5,p=19 joint-fibre census: 13 six-root profiles")
    print("p=17 centroid-fibre condition excludes:")
    for profile in sorted(excluded):
        print(f"  {profile}")
    print("Seven profiles remain:")
    for profile in sorted(survivors):
        print(f"  {profile}")
    print("Exact profile arithmetic passed; survivors are necessary patterns only.")


if __name__ == "__main__":
    main()
