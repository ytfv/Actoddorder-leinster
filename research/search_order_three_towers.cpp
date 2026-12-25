// Exact bounded search for order-three action tower corrections.
// Bounds: 2 <= m <= 1,000,000; 1 <= t <= 10; odd 3-coprime n <= 10,000,000.
// The kernel m is required to have all prime factors congruent to 1 mod 3.
// This is a finite arithmetic search, not an infinitude proof or a group proof.
#include <bits/stdc++.h>
using namespace std;

int main() {
    constexpr int M = 1'000'000;
    constexpr int N = 10'000'000;
    constexpr int T = 10;

    vector<int> spf(M + 1);
    iota(spf.begin(), spf.end(), 0);
    for (int p = 2; 1LL * p * p <= M; ++p) {
        if (spf[p] == p) {
            for (long long j = 1LL * p * p; j <= M; j += p) {
                if (spf[j] == j) spf[j] = p;
            }
        }
    }

    // sigma[k] = sum of the positive divisors of k.
    vector<long long> sigma(N + 1, 0);
    for (int d = 1; d <= N; ++d) {
        for (int j = d; j <= N; j += d) sigma[j] += d;
    }

    long long eligible_kernels = 0;
    vector<array<long long, 7>> hits;

    for (int m = 2; m <= M; ++m) {
        int x = m;
        long long sigma_m = 1;
        bool eligible = true;

        while (x > 1) {
            const int p = spf[x];
            if (p % 3 != 1) {
                eligible = false;
                break;
            }
            long long power = 1;
            long long geometric_sum = 1;
            while (x % p == 0) {
                x /= p;
                power *= p;
                geometric_sum += power;
            }
            sigma_m *= geometric_sum;
        }
        if (!eligible) continue;
        ++eligible_kernels;

        for (int t = 1; t <= T; ++t) {
            long long three_t = 1;
            for (int i = 0; i < t; ++i) three_t *= 3;

            // Required abundancy equation:
            // sigma(n)/n = 4*m*3^t / (2*m*3^t + sigma(m)*(3^t-1)).
            long long a = 4LL * m * three_t;
            long long b = 2LL * m * three_t + sigma_m * (three_t - 1);
            const long long g = gcd(a, b);
            a /= g;
            b /= g;

            // n is a multiple of the reduced denominator b.
            // Abundancy is monotone under divisibility, so sigma(b)/b
            // is a valid lower bound for sigma(n)/n.
            if (b > N || b % 2 == 0 || b % 3 == 0 || a <= b) continue;
            if (sigma[b] > a) continue;

            for (long long n = b; n <= N; n += b) {
                if (n % 2 == 1 && n % 3 != 0 && sigma[n] * b == a * n) {
                    hits.push_back({m, t, n, sigma_m, sigma[n], a, b});
                }
            }
        }
    }

    cerr << "eligible kernels: " << eligible_kernels << '\n';
    cout << "m t n sigma(m) sigma(n) reduced_numerator reduced_denominator\n";
    for (const auto& hit : hits) {
        for (long long value : hit) cout << value << ' ';
        cout << '\n';
    }
}
