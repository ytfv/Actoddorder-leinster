/*
 * Independent exact-arithmetic audit of the degree-20 type <= 2 certificate.
 * Derived from the triangular recurrence in Giraudin, Lemma 2.2. This is not
 * a copy of the submitted t2f.c. Polynomial gcd uses fraction-free
 * Euclidean pseudo-remainders over F_q, q = 2^31 - 1.
 *
 * For each canonical assignment sigma:{1,...,n-2}->{0,1,2}, first nonzero
 * label 1 and both labels used, construct a_m(y) recursively. Form
 * E1(y)=sum_{m=0}^{n-1}a_m(y),
 * E2(y)=sum_{m=0}^{n-1}a_m(y)y^(n-m).
 * A common root forces a type <= 2 configuration. Flag a nonconstant gcd
 * or a zero leading coefficient of E2.
 *
 * Separately enumerate every nonempty type-one subset S and check that
 * c_n(S)=E1(1) is nonzero modulo q.
 *
 * Build: cc -O3 -std=c11 -Wall -Wextra -o audit degree20_type2_audit.c
 * Run:   ./audit 20
 */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define Q UINT64_C(2147483647)
#define MAXN 20

static int n;
static uint64_t binom[MAXN + 1][MAXN + 1];
static uint64_t coeff[MAXN + 1][MAXN + 1];
static uint64_t leaves = 0, flagged = 0, leading_zero = 0;
static uint64_t type1_count = 0, type1_zero = 0;

static inline uint64_t reduce_q(uint64_t x) {
    x = (x & Q) + (x >> 31);
    x = (x & Q) + (x >> 31);
    return x >= Q ? x - Q : x;
}
static inline uint64_t mul_q(uint64_t x, uint64_t y) {
    return reduce_q(x * y);
}
static inline uint64_t add_q(uint64_t x, uint64_t y) {
    uint64_t z = x + y;
    return z >= Q ? z - Q : z;
}
static inline uint64_t sub_q(uint64_t x, uint64_t y) {
    return x >= y ? x - y : x + Q - y;
}

static int degree(const uint64_t *f, int d) {
    while (d > 0 && f[d] == 0) --d;
    return (d == 0 && f[0] == 0) ? -1 : d;
}

static int gcd_degree(const uint64_t *aa, int da,
                      const uint64_t *bb, int db) {
    uint64_t A[MAXN + 1] = {0}, B[MAXN + 1] = {0};
    memcpy(A, aa, (size_t)(da + 1) * sizeof(uint64_t));
    memcpy(B, bb, (size_t)(db + 1) * sizeof(uint64_t));
    da = degree(A, da);
    db = degree(B, db);
    if (da < 0) return db;
    if (db < 0) return da;

    for (;;) {
        if (da < db) {
            uint64_t T[MAXN + 1] = {0};
            memcpy(T, A, (size_t)(da + 1) * sizeof(uint64_t));
            memcpy(A, B, (size_t)(db + 1) * sizeof(uint64_t));
            memcpy(B, T, (size_t)(da + 1) * sizeof(uint64_t));
            int t = da; da = db; db = t;
        }
        if (db == 0) return 0;

        const uint64_t lcB = B[db];
        while (da >= db) {
            const uint64_t lcA = A[da];
            const int shift = da - db;
            for (int k = 0; k < shift; ++k)
                A[k] = mul_q(A[k], lcB);
            for (int k = 0; k < db; ++k)
                A[shift + k] = sub_q(mul_q(A[shift + k], lcB),
                                     mul_q(lcA, B[k]));
            A[da] = 0;
            --da;
            while (da > 0 && A[da] == 0) --da;
            if (da == 0 && A[0] == 0) return db;
        }

        uint64_t T[MAXN + 1] = {0};
        memcpy(T, A, (size_t)(da + 1) * sizeof(uint64_t));
        memcpy(A, B, (size_t)(db + 1) * sizeof(uint64_t));
        memcpy(B, T, (size_t)(da + 1) * sizeof(uint64_t));
        int t = da; da = db; db = t;
    }
}

static void set_coefficient(int m, int label) {
    for (int k = 0; k <= n; ++k) coeff[m][k] = 0;
    if (label == 0) return;
    for (int j = 0; j < m; ++j) {
        const uint64_t c = binom[n - j][m - j];
        const int shift = (label == 2) ? m - j : 0;
        for (int k = 0; k <= j; ++k) {
            if (coeff[j][k] == 0) continue;
            const uint64_t term = mul_q(c, coeff[j][k]);
            coeff[m][k + shift] = sub_q(coeff[m][k + shift], term);
        }
    }
}

static void check_assignment(void) {
    uint64_t E1[MAXN + 1] = {0}, E2[MAXN + 1] = {0};
    ++leaves;
    for (int j = 0; j < n; ++j) {
        for (int k = 0; k <= j; ++k) {
            const uint64_t v = coeff[j][k];
            if (v == 0) continue;
            E1[k] = add_q(E1[k], v);
            E2[k + n - j] = add_q(E2[k + n - j], v);
        }
    }
    if (E2[n] == 0) {
        ++leading_zero;
        ++flagged;
        return;
    }
    if (gcd_degree(E1, n, E2, n) > 0) ++flagged;
}

static void enumerate_assignments(int m, int used1, int used2) {
    if (m == n - 1) {
        if (!(used1 && used2)) return;
        set_coefficient(n - 1, 0);
        set_coefficient(n, 0);
        check_assignment();
        return;
    }
    for (int label = 0; label <= 2; ++label) {
        if (label == 2 && !used1) continue;
        set_coefficient(m, label);
        enumerate_assignments(m + 1, used1 || label == 1,
                              used2 || label == 2);
    }
}

static void enumerate_type1(int m, int nonempty, uint64_t *a) {
    if (m == n - 1) {
        if (nonempty) {
            uint64_t value = 0;
            for (int j = 0; j < n; ++j) value = add_q(value, a[j]);
            ++type1_count;
            if (value == 0) ++type1_zero;
        }
        return;
    }
    a[m] = 0;
    enumerate_type1(m + 1, nonempty, a);
    uint64_t value = 0;
    for (int j = 0; j < m; ++j)
        value = add_q(value, mul_q(binom[n - j][m - j], a[j]));
    a[m] = value ? Q - value : 0;
    enumerate_type1(m + 1, 1, a);
}

int main(int argc, char **argv) {
    n = (argc > 1) ? atoi(argv[1]) : 20;
    if (n < 3 || n > MAXN) {
        fprintf(stderr, "degree must be between 3 and %d\n", MAXN);
        return 2;
    }
    for (int i = 0; i <= MAXN; ++i) {
        binom[i][0] = 1;
        for (int j = 1; j <= i; ++j)
            binom[i][j] = add_q(binom[i - 1][j - 1],
                                (j < i) ? binom[i - 1][j] : 0);
    }

    uint64_t type1_coeff[MAXN + 1] = {0};
    type1_coeff[0] = 1;
    enumerate_type1(1, 0, type1_coeff);

    memset(coeff, 0, sizeof(coeff));
    coeff[0][0] = 1;
    enumerate_assignments(1, 0, 0);

    uint64_t p3 = 1, p2 = 1;
    for (int i = 0; i < n - 2; ++i) p3 *= 3;
    for (int i = 0; i < n - 1; ++i) p2 *= 2;
    const uint64_t expected_assignments = (p3 - p2 + 1) / 2;
    const uint64_t expected_type1 = (UINT64_C(1) << (n - 2)) - 1;

    printf("degree=%d q=%" PRIu64 "\n", n, Q);
    printf("type1_subsets=%" PRIu64 " expected=%" PRIu64
           " zero_mod_q=%" PRIu64 "\n",
           type1_count, expected_type1, type1_zero);
    printf("canonical_assignments=%" PRIu64 " expected=%" PRIu64
           " flagged=%" PRIu64 " leading_coefficient_zero=%" PRIu64 "\n",
           leaves, expected_assignments, flagged, leading_zero);

    return (type1_count == expected_type1 && type1_zero == 0 &&
            leaves == expected_assignments && flagged == 0) ? 0 : 1;
}
