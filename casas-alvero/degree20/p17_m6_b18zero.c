/* Exact p=17 companion-equation enumeration for the m=6, b_18=0 branch.

   Work in F_17[s]/(s^2-3).  The four possible residue roots are
   0, 1, 1+s, 1-s.  We set y_17=1, y_18=0, y_19=1, hence
   b_19=-1, b_18=0, b_17=2.  The code enumerates y_6,...,y_16,
   imposes (f(1)-N_17(1))/17 = 0 mod 17, and outputs the masks
   of indices whose witness residue is 1.

   This is a necessary-condition sieve, not a proof of the conjecture.
*/
#include <stdio.h>
#include <stdint.h>

typedef struct { int a, b; } F;
static int choose[21][21];

static inline F add(F x, F y) {
    F z = {(x.a + y.a) % 17, (x.b + y.b) % 17};
    return z;
}
static inline F neg(F x) {
    F z = {(17 - x.a) % 17, (17 - x.b) % 17};
    return z;
}
static inline F mul(F x, F y) {
    F z = {(x.a * y.a + 3 * x.b * y.b) % 17,
           (x.a * y.b + x.b * y.a) % 17};
    return z;
}
static inline F scale(F x, int c) {
    F z = {(x.a * (c % 17)) % 17, (x.b * (c % 17)) % 17};
    return z;
}
static inline int is_zero(F x) {
    return x.a == 0 && x.b == 0;
}

/* Evaluate -sum_{j=1}^{20-k} choose(20-k,j)b_{k+j}y^j by Horner. */
static F next_coefficient(int k, F y, F *b) {
    int n = 20 - k;
    F acc = {0, 0};
    for (int j = n; j >= 1; --j) {
        acc = mul(acc, y);
        acc = add(acc, scale(b[k + j], choose[n][j]));
    }
    return neg(mul(acc, y));
}

int main(void) {
    for (int n = 0; n <= 20; ++n) {
        choose[n][0] = choose[n][n] = 1;
        for (int j = 1; j < n; ++j)
            choose[n][j] = choose[n - 1][j - 1] + choose[n - 1][j];
    }

    int companion[21];
    for (int i = 6; i <= 20; ++i) {
        int correction = (i >= 17 && i <= 20) ? choose[3][i - 17] : 0;
        int numerator = choose[20][i] - correction;
        if (numerator % 17 != 0) {
            fprintf(stderr, "nonintegral companion coefficient at i=%d\n", i);
            return 2;
        }
        companion[i] = (numerator / 17) % 17;
    }

    /* 1+s and 1-s, where s^2=3 in F_(17^2). */
    const F roots[4] = {{0, 0}, {1, 0}, {1, 1}, {1, 16}};
    unsigned char allowed[1 << 11] = {0};
    unsigned long long passing = 0;
    const uint32_t total = 1u << 22; /* 4^11 assignments */

    for (uint32_t code = 0; code < total; ++code) {
        uint32_t digits_code = code;
        int digits[11];
        unsigned mask = 0;
        for (int j = 0; j < 11; ++j) {
            digits[j] = digits_code & 3u;
            digits_code >>= 2;
            if (digits[j] == 1) mask |= 1u << j;
        }

        F b[21];
        for (int i = 0; i <= 20; ++i) b[i] = (F){0, 0};
        b[20] = (F){1, 0};
        b[19] = (F){16, 0};
        b[18] = (F){0, 0};
        b[17] = (F){2, 0};

        for (int k = 16; k >= 6; --k)
            b[k] = next_coefficient(k, roots[digits[k - 6]], b);

        F E = {0, 0};
        for (int i = 6; i <= 20; ++i)
            E = add(E, scale(b[i], companion[i]));

        if (is_zero(E)) {
            ++passing;
            allowed[mask] = 1;
        }
    }

    int distinct = 0;
    for (int mask = 0; mask < (1 << 11); ++mask)
        if (allowed[mask]) ++distinct;

    printf("passing_assignments=%llu\n", passing);
    printf("distinct_masks=%d\n", distinct);
    for (int mask = 0; mask < (1 << 11); ++mask)
        if (allowed[mask]) printf("%d\n", mask);
    return 0;
}
